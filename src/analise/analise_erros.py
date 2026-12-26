"""7) Análise de erros: quando o sistema erra, a culpa é da recuperação ou do gerador?

Cada resposta é classificada num desfecho:

Perguntas com resposta nas atas
  certa                     todos os valores esperados presentes (valores_corretos = 1)
  parcial / errada          faltam alguns / todos os valores esperados
  falsa recusa              recusou responder
  degenerada                resposta vazia ou truncada no teto de tokens
  sem medida                pergunta sem valores esperados (ex.: síntese)
Perguntas sem resposta
  recusa correta            recusou
  alucinação                respondeu

E, para as falhas das perguntas com resposta, a origem provável, pelo contexto recuperado:
  recuperação               nenhuma das atas certas nos excertos (retrieval_hit@k = 0)
  contexto incompleto       a ata certa veio, mas o juiz diz que falta informação
                            (context_recall < 1)
  gerador                   a ata certa veio e o contexto tinha a informação toda
                            (context_recall = 1): o erro é do modelo
O hit@k é determinístico; o context_recall vem do juiz RAGAS (sem validação humana),
por isso a separação entre "contexto incompleto" e "gerador" é indicativa.

Uso:  python src/analise/analise_erros.py      ->  outputs/inferencia/erros_*.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # src/: common e os pacotes

from common import load_config, read_jsonl
from experiencia.evaluate import absteve, respondivel

REPLICA = "baseline_replica"
ORDEM = ["certa", "parcial", "errada", "falsa recusa", "degenerada", "sem medida",
         "recusa correta", "alucinação"]


def carregar(out: Path) -> pd.DataFrame:
    partes = []
    for f in sorted(out.glob("*/*/avaliacao.csv")):
        if f.parts[-2] == REPLICA:
            continue
        d = pd.read_csv(f)
        d["modelo"], d["pipeline"] = f.parts[-3], f.parts[-2]
        import json
        meta = json.loads(f.with_name("meta.json").read_text(encoding="utf-8"))
        mt = meta["pipeline"]["generation"]["max_tokens"]
        extra = {r["id"]: r for r in read_jsonl(f.with_name("answers.jsonl"))}
        d["valores_esperados"] = d["id"].map(lambda i: extra[i].get("valores_esperados") or [])
        d["_degenerada"] = (d["resposta"].fillna("").str.strip() == "") | (d["tokens_out"].fillna(0) >= mt)
        partes.append(d)
    return pd.concat(partes, ignore_index=True)


def desfecho(r) -> str:
    resposta = r["resposta"] if isinstance(r["resposta"], str) else ""
    if not respondivel(r):
        if r["_degenerada"] and not absteve(resposta):
            return "degenerada"
        return "recusa correta" if absteve(resposta) else "alucinação"
    if r["_degenerada"]:
        return "degenerada"
    if absteve(resposta):
        return "falsa recusa"
    if not r["valores_esperados"] or pd.isna(r.get("valores_corretos")):
        return "sem medida"
    v = r["valores_corretos"]
    return "certa" if v == 1 else ("errada" if v == 0 else "parcial")


def origem(r) -> str:
    if r["desfecho"] not in ("parcial", "errada", "falsa recusa", "degenerada"):
        return ""
    if r.get("retrieval_hit@k") == 0:
        return "recuperação"
    cr = r.get("context_recall")
    if pd.isna(cr):
        return "sem context_recall"
    return "gerador" if cr == 1 else "contexto incompleto"


def tabela(df, por):
    t = pd.crosstab(df[por], df["desfecho"]).reindex(columns=[c for c in ORDEM if c in set(df["desfecho"])],
                                                    fill_value=0)
    return t


def main():
    cfg = load_config()
    out = Path(cfg["paths"]["outputs_dir"])
    destino = out / "inferencia"
    destino.mkdir(exist_ok=True)
    df = carregar(out)
    df["respondivel"] = df.apply(respondivel, axis=1)
    df["desfecho"] = df.apply(desfecho, axis=1)
    df["origem"] = df.apply(origem, axis=1)

    resp = df[df["respondivel"]]
    falhas = resp[resp["origem"] != ""]
    n_resp = len(resp)
    print(f"Respostas: {len(df)} (54 execuções x 28 perguntas); com resposta nas atas: {n_resp}\n")

    print("=== Desfecho por modelo (contagens; 9 pipelines x 28 perguntas = 252 por modelo)")
    t_mod = tabela(df, "modelo")
    print(t_mod.to_string(), "\n")

    print("=== Origem das falhas (perguntas com resposta: parcial, errada, falsa recusa, degenerada)")
    o = pd.crosstab(falhas["modelo"], falhas["origem"], margins=True, margins_name="total")
    print(o.to_string())
    tot = falhas["origem"].value_counts(normalize=True).round(3)
    print("\n   proporção global:", ", ".join(f"{k} {v:.0%}" for k, v in tot.items()), "\n")

    print("=== Origem das falhas por desfecho")
    print(pd.crosstab(falhas["desfecho"], falhas["origem"], margins=True, margins_name="total").to_string(), "\n")

    print("=== Origem das falhas por pipeline (proporção de falhas com origem na recuperação)")
    po = pd.crosstab(falhas["pipeline"], falhas["origem"], normalize="index").round(2)
    po["n_falhas"] = falhas["pipeline"].value_counts()
    print(po.to_string(), "\n")

    print("=== Desfecho por tipo de pergunta (todos os modelos e pipelines)")
    t_tipo = tabela(df, "tipo")
    print(t_tipo.to_string(), "\n")

    # perguntas em que (quase) todos falham: limite do conjunto ou da tarefa, não do modelo
    ok = df.assign(acerto=df["desfecho"].isin(["certa", "recusa correta"]))
    por_q = ok.groupby(["id", "tipo"])["acerto"].mean().sort_values()
    print("=== Perguntas mais difíceis (proporção de acerto nas 54 execuções)")
    print(por_q.head(8).round(2).to_string(), "\n")

    # estabilidade: a mesma pergunta e o mesmo modelo têm o mesmo desfecho nos 9 pipelines?
    est = df.groupby(["modelo", "id"])["desfecho"].nunique()
    print("=== Estabilidade: pares (modelo, pergunta) com o mesmo desfecho nos 9 pipelines")
    print((est == 1).groupby(level=0).mean().round(2).to_string())

    df["pergunta_curta"] = df["pergunta"].str.slice(0, 120)
    cols = ["modelo", "pipeline", "id", "tipo", "desfecho", "origem", "valores_corretos",
            "retrieval_hit@k", "context_recall", "faithfulness", "pergunta_curta", "resposta"]
    df[df["desfecho"].isin(["parcial", "errada", "falsa recusa", "degenerada", "alucinação"])][cols] \
        .sort_values(["id", "modelo", "pipeline"]).to_csv(destino / "erros_casos.csv", index=False)
    t_mod.to_csv(destino / "erros_desfecho_por_modelo.csv")
    o.to_csv(destino / "erros_origem_por_modelo.csv")
    po.to_csv(destino / "erros_origem_por_pipeline.csv")
    t_tipo.to_csv(destino / "erros_desfecho_por_tipo.csv")
    por_q.round(3).to_csv(destino / "erros_acerto_por_pergunta.csv")
    print(f"\nCSV em {destino}/ (erros_casos.csv tem cada resposta errada, para revisão manual)")


if __name__ == "__main__":
    main()
