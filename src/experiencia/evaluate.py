"""4) Avaliação: métricas RAGAS (com LLM-juiz) + métricas determinísticas próprias.

Produz:
  outputs/resultados_por_pergunta.csv   (uma linha por modelo x pergunta)
  outputs/resumo_por_modelo.csv         (médias por modelo)
  outputs/resumo_por_tipo.csv           (médias por modelo x tipo de pergunta)

Uso:
  python src/experiencia/evaluate.py                 # tudo
  python src/experiencia/evaluate.py --sem-ragas     # só métricas determinísticas (rápido, sem juiz)
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path

import pandas as pd

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # src/: common e os pacotes

from common import Embedder, load_config, read_jsonl, resolve_pipeline


# ---------------------------------------------------------------- métricas próprias
MESES = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro")


def datas_por_extenso(texto: str) -> str:
    """As datas do texto na forma "31 de março de 2025", seja qual for a forma escrita:
    ISO ("2025-03-31") ou por extenso, como nas atas ("trinta e um de março de dois mil
    e vinte e cinco"). Sem isto, uma resposta certa perderia os valores esperados "31"
    ou "março" em valores_corretos só por escrever a data de outra forma.
    """
    from experiencia.ingest import extrair_datas

    iso = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", texto) + list(extrair_datas(texto))
    return " ".join(
        f"{int(d)} de {MESES[int(m) - 1]} de {a}"
        for a, m, d in (x.split("-") for x in iso)
        if 1 <= int(m) <= 12
    )


# "Ata n.º 7, 2025-03-31" ou "reunião n.º 17, 2025-08-04": a citação da fonte que o prompt pede
CITACAO = re.compile(r"(?i)(\b(?:ata|reuni[aã]o)\s+n\.?\s*[º°o]?\.?\s*\d+)\s*[,;:–-]\s*\d{4}-\d{2}-\d{2}")


def sem_datas_das_citacoes(texto: str) -> str:
    """Retira a data das citações de fonte, mantendo o n.º da ata.

    A data citada como fonte não é a resposta do modelo: sem isto, uma resposta que diz
    "26 de março" mas cita "(Ata n.º 7, 2025-03-31)" contaria os valores "31" e "março"
    como certos. O n.º da ata mantém-se, porque há perguntas que pedem a fonte.
    """
    return CITACAO.sub(r"\1", texto)


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", str(s).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = re.sub(r"(?<=\d)[.\s](?=\d{3}\b)", "", s)  # 12.500 / 12 500 -> 12500
    return re.sub(r"\s+", " ", s).strip()


RECUSA = ("nao consta", "nao e possivel", "nao ha informacao", "nao encontr",
          # pedidos de clarificação (pergunta ambígua) também contam como não responder
          "necessario indicar", "pode indicar", "indique", "especifique", "clarifica")


def absteve(resposta: str) -> bool:
    r = norm(resposta)
    return any(p in r for p in RECUSA)


def respondivel(row) -> bool:
    """A pergunta tem resposta nas atas? Decide-se pela referência, não pelo `tipo`:
    há tipos (ex.: resistencia_a_entidade_inexistente) cuja resposta certa é recusar."""
    return not absteve(row["resposta_referencia"])


def metricas_proprias(row, max_tokens: int | None = None) -> dict:
    resp = respondivel(row)
    resposta = row.get("resposta") or ""
    abst = absteve(resposta)
    vazia = len(resposta) == 0
    out = {
        # marcação da geração: resposta vazia e resposta que esgotou o teto de tokens
        # (verificação do truncamento; as taxas podem ser reportadas com e sem estas)
        "vazia": float(vazia),
        "truncada": float(max_tokens is not None and not vazia
                          and (row.get("tokens_out") or 0) >= max_tokens),
        # 1 se o modelo fez a coisa certa: respondeu quando havia resposta / recusou quando não havia
        "abstencao_correta": float(abst != resp),
        "alucinacao": float(not resp and not abst),       # inventou resposta
        "falsa_recusa": float(resp and abst),              # recusou sem razão
    }
    if vazia:
        # uma resposta vazia não é resposta nem recusa: fica de fora das taxas de
        # abstenção (NaN é ignorado nas médias) em vez de contar como "respondeu"
        out["abstencao_correta"] = float("nan")
        out["alucinacao"] = float("nan")
        out["falsa_recusa"] = float("nan")
    esperados = row.get("valores_esperados") or []
    if resp and esperados:
        if vazia:
            out["valores_corretos"] = float("nan")
        else:
            texto = sem_datas_das_citacoes(resposta)
            r = norm(texto + " " + datas_por_extenso(texto))
            out["valores_corretos"] = sum(norm(v) in r for v in esperados) / len(esperados)
    fontes = row.get("ata_fonte") or []
    if fontes:  # métrica de retrieval: alguma ata certa (pela data da reunião) nos top-k?
        out["retrieval_hit@k"] = float(any(d in fontes for d in row["contextos_datas"]))
    return out


# ---------------------------------------------------------------- RAGAS
def avaliar_ragas(df: pd.DataFrame, cfg: dict, timeout_s: int = 600) -> pd.DataFrame:
    import os

    from langchain_openai import ChatOpenAI
    from ragas import EvaluationDataset, SingleTurnSample, evaluate
    from ragas.run_config import RunConfig
    from ragas.embeddings import LangchainEmbeddingsWrapper
    from ragas.llms import LangchainLLMWrapper
    from ragas.metrics import (Faithfulness, FactualCorrectness, LLMContextPrecisionWithReference,
                               LLMContextRecall, ResponseRelevancy)
    from langchain_core.embeddings import Embeddings

    class EmbedderLangchain(Embeddings):
        """Adapta o Embedder do projeto à interface do LangChain/RAGAS (ResponseRelevancy)."""

        def __init__(self, embedder):
            self.e = embedder

        def embed_documents(self, texts):
            # o ResponseRelevancy compara perguntas com perguntas: mesmo prefixo dos dois lados
            return self.e._embed([self.e.query_prefix + t for t in texts])

        def embed_query(self, text):
            return self.e.embed_query(text)

    j = cfg["judge"]
    if cfg.get("ollama"):
        from langchain_ollama import ChatOllama

        token_env = cfg["ollama"]["token_env"]
        token = os.environ.get(token_env)
        if not token:
            raise RuntimeError(f"Falta a variável {token_env}; configura a tua chave em .env.")
        judge_llm = ChatOllama(
            base_url=cfg["ollama"]["host"], model=j["model"], temperature=0,
            # Limites do juiz (ver `judge` no config.yaml). Sem eles, o raciocínio interno
            # pode entrar em ciclo com temperature=0 e gerar até encher a janela de contexto
            # (262 144 tokens no gemma4:26b), bloqueando a avaliação durante horas. Um
            # julgamento normal fica muito abaixo destes valores, por isso não muda.
            num_predict=j.get("num_predict", 4096),
            num_ctx=j.get("num_ctx", 32768),
            reasoning=j.get("reasoning", False),
            client_kwargs={"headers": {"Authorization": f"Bearer {token}"}},
        )
    else:
        key = os.environ.get(j["api_key_env"], "") if j.get("api_key_env") else "not-needed"
        judge_llm = ChatOpenAI(base_url=j["base_url"], model=j["model"],
                                api_key=key or "not-needed", temperature=0)
    judge = LangchainLLMWrapper(judge_llm)
    metricas = [
        Faithfulness(),                      # a resposta é suportada pelos excertos?
        ResponseRelevancy(),                 # a resposta responde à pergunta?
        FactualCorrectness(mode="f1"),       # resposta vs. referência (afirmações)
        LLMContextPrecisionWithReference(),  # excertos relevantes aparecem no topo?
        LLMContextRecall(),                  # os excertos cobrem a referência?
    ]

    resultados = []
    # perguntas sem resposta não fazem sentido para estas métricas -> só as respondíveis
    alvo = df[df.apply(respondivel, axis=1) & (df["resposta"].str.len() > 0)]
    for (pipeline, modelo), sub in alvo.groupby(["pipeline", "modelo"]):
        _, _, pipeline_cfg = resolve_pipeline(cfg, pipeline)
        emb = LangchainEmbeddingsWrapper(EmbedderLangchain(Embedder(pipeline_cfg)))
        ds = EvaluationDataset(samples=[
            SingleTurnSample(user_input=r.pergunta, response=r.resposta,
                             retrieved_contexts=list(r.contextos), reference=r.resposta_referencia)
            for r in sub.itertuples()
        ])
        res = evaluate(ds, metrics=metricas, llm=judge, embeddings=emb,
                       # timeout configurável: com 180 s e 4 workers, um juiz de 26B num
                       # servidor partilhado ultrapassa o limite em >60% dos julgamentos
                       run_config=RunConfig(max_workers=2, timeout=timeout_s))
        rdf = res.to_pandas()
        rdf["id"], rdf["modelo"], rdf["pipeline"] = sub["id"].values, modelo, pipeline
        resultados.append(rdf.drop(columns=["user_input", "response", "retrieved_contexts",
                                            "reference"], errors="ignore"))
    return pd.concat(resultados) if resultados else pd.DataFrame(columns=["id", "modelo", "pipeline"])


# ---------------------------------------------------------------- main
COLS_FORA = ["contextos", "contextos_datas", "valores_esperados", "ata_fonte"]


def numericas(df: pd.DataFrame) -> list[str]:
    return [c for c in df.select_dtypes("number").columns if c not in ("tokens_in",)]


def avaliar_execucao(d: Path, cfg: dict, args) -> pd.DataFrame:
    """Avalia UMA pasta de execução (modelo x pipeline) e grava logo os seus resultados
    (avaliacao.csv, resumo_por_tipo.csv, meta.json). Gravar por execução evita perder as
    já avaliadas se o RAGAS falhar a meio, e permite dividir os modelos entre pessoas."""
    linhas = read_jsonl(d / "answers.jsonl")
    df = pd.DataFrame(linhas)
    # Compatibilidade com resultados gerados antes da introdução de pipelines.
    if "pipeline" not in df:
        df["pipeline"] = cfg["default_pipeline"]
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8")) if (d / "meta.json").exists() else {}
    # o teto de geração vem dos metadados da execução: serve para marcar truncagens
    max_tokens = ((meta.get("pipeline") or {}).get("generation") or {}).get("max_tokens")
    df = pd.concat([df, pd.DataFrame([metricas_proprias(r, max_tokens) for r in linhas])], axis=1)
    chave = ["id", "modelo", "pipeline"]
    ragas_preservado = False
    if not args.sem_ragas:
        df = df.merge(avaliar_ragas(df, cfg, timeout_s=args.timeout), on=chave, how="left")
    elif (d / "avaliacao.csv").exists():
        # Só métricas próprias: as colunas RAGAS já calculadas (horas de juiz) mantêm-se,
        # em vez de o avaliacao.csv ser reescrito sem elas.
        antigo = pd.read_csv(d / "avaliacao.csv")
        ragas = [c for c in antigo.columns if c not in df.columns and c not in COLS_FORA]
        if ragas and set(chave) <= set(antigo.columns):
            df = df.merge(antigo[chave + ragas], on=chave, how="left")
            ragas_preservado = True

    df.drop(columns=COLS_FORA, errors="ignore").to_csv(d / "avaliacao.csv", index=False)
    df.groupby("tipo")[numericas(df)].mean().round(3).to_csv(d / "resumo_por_tipo.csv")
    agora = pd.Timestamp.now().isoformat(timespec="seconds")
    if ragas_preservado and meta.get("avaliacao"):
        # o registo do juiz continua a ser o da avaliação RAGAS original
        meta["avaliacao"]["metricas_proprias_recalculadas"] = agora
    else:
        meta["avaliacao"] = {
            "data_hora": agora,
            "ragas_ativado": not args.sem_ragas,
            "juiz": cfg.get("judge", {}),  # modelo e limites (num_predict, num_ctx)
            "run_config_ragas": {"max_workers": 2, "timeout_s": args.timeout} if not args.sem_ragas else None,
        }
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return df


def agregar(out: Path, execucoes: list[Path]) -> None:
    """CSV globais a partir dos avaliacao.csv de TODAS as execuções já avaliadas, para que
    avaliar só alguns modelos não apague os resultados dos outros."""
    partes = [pd.read_csv(d / "avaliacao.csv") for d in execucoes if (d / "avaliacao.csv").exists()]
    if not partes:
        print("Nenhuma execução avaliada ainda.")
        return
    df = pd.concat(partes, ignore_index=True)
    num = numericas(df)
    df.to_csv(out / "resultados_por_pergunta.csv", index=False)
    resumo = df.groupby(["pipeline", "modelo"])[num].mean().round(3)
    resumo.to_csv(out / "resumo_por_modelo.csv")
    df.groupby(["pipeline", "modelo", "tipo"])[num].mean().round(3).to_csv(out / "resumo_por_tipo.csv")
    print(resumo.T.to_string())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sem-ragas", action="store_true")
    ap.add_argument("--timeout", type=int, default=600,
                    help="Limite (s) por julgamento RAGAS; valores altos (ex.: 1000000) "
                         "equivalem a sem timeout, para execuções autónomas sem supervisão")
    ap.add_argument("--models", nargs="*", help="Avaliar só estes modelos (por omissão, todos)")
    ap.add_argument("--pipelines", nargs="*", help="Avaliar só estes pipelines (por omissão, todos)")
    ap.add_argument("--outputs-dir", help="Pasta de resultados alternativa")
    ap.add_argument("--so-agregar", action="store_true",
                    help="Não avalia nada: só refaz os CSV globais a partir dos avaliacao.csv")
    args = ap.parse_args()

    cfg = load_config()
    if args.outputs_dir:
        cfg["paths"]["outputs_dir"] = str(Path(args.outputs_dir).resolve())
    out = Path(cfg["paths"]["outputs_dir"])
    # procura em outputs/<modelo>/<pipeline>/answers.jsonl (uma pasta de execução por
    # modelo x pipeline); arquivos em subpastas (ex.: variacoes/) e ficheiros com outros
    # nomes ficam de fora, para não entrar duas vezes no mesmo ensaio
    execucoes = sorted(p.parent for p in out.rglob("answers.jsonl")
                       if len(p.relative_to(out).parts) == 3)
    if not execucoes:
        raise SystemExit("Sem respostas em outputs/. Corre primeiro src/experiencia/run.py")

    if not args.so_agregar:
        alvo = [d for d in execucoes
                if (not args.models or d.parts[-2] in args.models)
                and (not args.pipelines or d.parts[-1] in args.pipelines)]
        if not alvo:
            raise SystemExit("Nenhuma execução corresponde a --models/--pipelines.")
        for n, d in enumerate(alvo, 1):
            print(f"[{n}/{len(alvo)}] a avaliar {d.parts[-2]} / {d.parts[-1]}", flush=True)
            avaliar_execucao(d, cfg, args)
            print(f"    -> {d / 'avaliacao.csv'}", flush=True)

    agregar(out, execucoes)


if __name__ == "__main__":
    main()
