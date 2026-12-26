"""8) Validação do juiz RAGAS com anotação humana (dois avaliadores).

  python src/analise/validar_juiz.py amostra     # escolhe os casos e cria os ficheiros de anotação
  python src/analise/validar_juiz.py analisar    # depois de anotar: concordância entre avaliadores e com o juiz

Desenho:
  * 42 casos, 7 por modelo, estratificados pela faithfulness do juiz (3 baixa, 2 média,
    2 máxima), para a validação cobrir toda a escala e não só as respostas que o juiz
    considera perfeitas. A estratificação aumenta a variância da amostra, pelo que as
    correlações são mais altas do que seriam numa amostra aleatória (reportar assim).
  * Só perguntas com resposta nas atas, respostas não vazias e não truncadas, e
    execuções que se pretende refazer ficam de fora (EXCLUIR).
  * Anotação cega e independente: os casos estão baralhados, sem modelo, pipeline nem
    notas do juiz, e cada avaliador anota todos os casos sem ver as notas do outro.

Ficheiros em data/anotacao/:
  casos.md                  os 42 casos (C01..C42), com as instruções
  folha_anotador_A.csv      notas do avaliador A
  folha_anotador_B.csv      notas do avaliador B
  _chave.csv                caso -> modelo, pipeline e notas do juiz (NÃO ABRIR; fica fora
                            do Git até ao fim da anotação e pode ser regenerado pelo script)
"""
import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # src/: common e os pacotes

from common import load_config, read_jsonl
from experiencia.evaluate import absteve, respondivel

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "data" / "anotacao"
QUOTAS = {"baixa": 3, "media": 2, "maxima": 2}
EXCLUIR = {("amalia-0626-dpo-9b", "baseline"), ("amalia-0626-sft-9b", "baseline"),
           ("phi4-14b", "baseline"), ("ministral-3-14b", "baseline")}
REPLICA = "baseline_replica"
SEMENTE = 2025
FAITH = "faithfulness"
F1 = "factual_correctness(mode=f1)"
# palavras com maiúscula demasiado comuns nas atas para servirem de pista
COMUNS = {"Câmara", "Municipal", "Município", "Barcelos", "Ata", "Acta", "Presidente",
          "Proposta", "Vereador", "Vereadora", "Reunião", "Assembleia", "Senhor", "Senhora",
          "Dr", "Dra", "Eng", "Lei", "Decreto", "Artigo", "Informação", "Não", "Sim", "Em",
          "Na", "No", "Da", "Do", "De", "As", "Os", "Foi", "Fonte", "Fontes"}

INSTRUCOES = """# Validação do juiz: anotação humana

Cada caso tem uma pergunta, a resposta de referência, os excertos das atas que o sistema
recuperou e a resposta de um modelo (não se diz qual). Nos excertos, aparecem **a negrito**
os números e nomes próprios que também surgem na resposta, para os encontrar mais depressa
(é só uma ajuda: confirmar sempre no texto).

Para cada caso, preencher na folha duas notas, com a escala 0 / 0.5 / 1:

- **suportada**: tudo o que a resposta afirma está nos excertos recuperados?
  - 1: todas as afirmações estão nos excertos (mesmo que a resposta esteja incompleta ou errada face à referência);
  - 0.5: há afirmações suportadas e outras que não estão nos excertos;
  - 0: a maior parte do que afirma não está nos excertos (inventado ou vindo de fora).
  - Uma recusa ("A informação não consta das atas fornecidas.") conta como 1: não afirma nada.
  - A citação da fonte (Ata n.º X, data) não conta como afirmação.
- **correta**: a resposta responde corretamente à pergunta, face à resposta de referência?
  - 1: tem a informação essencial da referência, sem erros;
  - 0.5: parcialmente certa (incompleta, ou com um erro menor);
  - 0: errada, ou recusa quando havia resposta.
- **notas** (opcional): o que estiver mal (número errado, ata trocada, inventou, recusou...).

Regras:
- Cada avaliador preenche a sua folha (`folha_anotador_A.csv` ou `folha_anotador_B.csv`).
- Anotar sozinho/a, sem falar dos casos com o outro avaliador até ambos terminarem.
- Avaliar só pelo que está nos excertos e na referência, não pelo que se sabe das atas.
- Não abrir `_chave.csv` (tem o modelo e as notas do juiz) antes de ambos terminarem.

---
"""


def pistas(resposta: str) -> set[str]:
    """Números e nomes próprios da resposta, para destacar nos excertos."""
    sem_citacoes = re.sub(r"\(?\b[Aa]ta n\.?\s*º?\s*\d+[^)\n]*\)?", " ", resposta)
    nums = {n.strip(".,") for n in re.findall(r"\d[\d.,]*\d|\d", sem_citacoes)}
    nums = {n for n in nums if len(n) >= 2}  # um só algarismo destaca demasiado ruído
    nomes = {w for w in re.findall(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]{3,}\b", sem_citacoes)
             if w not in COMUNS}
    return nums | nomes


def destacar(texto: str, termos: set[str]) -> str:
    for t in sorted(termos, key=len, reverse=True):
        texto = re.sub(rf"(?<![\w*]){re.escape(t)}(?![\w*])", f"**{t}**", texto)
    return texto


def bloco(caso: str, r) -> str:
    termos = pistas(r["resposta"])
    exc = "\n\n".join(f"**Excerto {k + 1}.** {destacar(c.strip(), termos)}"
                      for k, c in enumerate(r["contextos"]))
    return (f"## {caso}\n\n**Pergunta:** {r['pergunta']}\n\n"
            f"**Resposta de referência:** {r['resposta_referencia']}\n\n"
            f"**Resposta a avaliar:**\n\n> " + r["resposta"].strip().replace("\n", "\n> ")
            + f"\n\n<details><summary>Excertos recuperados ({len(r['contextos'])})</summary>\n\n"
            f"{exc}\n\n</details>\n\n---\n")


def amostra(cfg: dict) -> None:
    for f in ("folha_anotador_A.csv", "folha_anotador_B.csv"):
        if (DESTINO / f).exists():
            sys.exit(f"{DESTINO / f} já existe: não se sobrescreve uma folha que pode já estar anotada.")
    out = RAIZ / cfg["paths"]["outputs_dir"]
    linhas = []
    for f in sorted(out.glob("*/*/avaliacao.csv")):
        modelo, pipeline = f.parts[-3], f.parts[-2]
        if (modelo, pipeline) in EXCLUIR or pipeline == REPLICA:
            continue
        meta = json.loads(f.with_name("meta.json").read_text(encoding="utf-8"))
        max_tokens = meta["pipeline"]["generation"]["max_tokens"]
        resp = {r["id"]: r for r in read_jsonl(f.with_name("answers.jsonl"))}
        for _, r in pd.read_csv(f).iterrows():
            a = resp[r["id"]]
            if (not respondivel(a) or not (a["resposta"] or "").strip()
                    or (a.get("tokens_out") or 0) >= max_tokens or pd.isna(r.get(FAITH))):
                continue
            linhas.append({"modelo": modelo, "pipeline": pipeline, "id_pergunta": r["id"],
                           "tipo": r["tipo"], FAITH: r[FAITH], F1: r.get(F1),
                           "answer_relevancy": r.get("answer_relevancy"),
                           "valores_corretos": r.get("valores_corretos"),
                           "context_recall": r.get("context_recall"),
                           "recusou": absteve(a["resposta"]),
                           "pergunta": a["pergunta"], "resposta_referencia": a["resposta_referencia"],
                           "contextos": a["contextos"], "resposta": a["resposta"]})
    df = pd.DataFrame(linhas)
    df["estrato"] = pd.cut(df[FAITH], [-0.01, 0.5, 0.999, 1.0], labels=list(QUOTAS))
    rng = np.random.default_rng(SEMENTE)
    escolhidos = []
    for _, g in df.groupby("modelo"):
        usadas, sel = set(), []
        for estrato, q in QUOTAS.items():
            cand = g[g["estrato"] == estrato].sample(frac=1, random_state=int(rng.integers(1e9)))
            n = 0
            for i, r in cand.iterrows():
                if n == q:
                    break
                if r["id_pergunta"] in usadas:  # perguntas diferentes dentro de cada modelo
                    continue
                usadas.add(r["id_pergunta"])
                sel.append(i)
                n += 1
        # estrato com poucos casos: completa com outros do mesmo modelo
        falta = sum(QUOTAS.values()) - len(sel)
        if falta > 0:
            resto = g.drop(index=sel)
            resto = resto[~resto["id_pergunta"].isin(usadas)]
            sel += list(resto.sample(frac=1, random_state=int(rng.integers(1e9))).index[:falta])
        escolhidos += sel
    am = df.loc[escolhidos].sample(frac=1, random_state=SEMENTE).reset_index(drop=True)
    am.insert(0, "caso", [f"C{i + 1:02d}" for i in range(len(am))])

    DESTINO.mkdir(parents=True, exist_ok=True)
    (DESTINO / "casos.md").write_text(
        INSTRUCOES + "\n".join(bloco(r["caso"], r) for _, r in am.iterrows()), encoding="utf-8")
    for a in ("A", "B"):
        pd.DataFrame({"caso": am["caso"], "suportada": "", "correta": "", "notas": ""}).to_csv(
            DESTINO / f"folha_anotador_{a}.csv", index=False)
    am.drop(columns=["contextos", "pergunta", "resposta_referencia", "resposta"]).to_csv(
        DESTINO / "_chave.csv", index=False)
    print(f"{len(am)} casos em {DESTINO}/")
    print(am.groupby(["modelo", "estrato"], observed=True).size().unstack(fill_value=0))
    print("pipelines:", am["pipeline"].value_counts().to_dict())


def analisar() -> None:
    from scipy.stats import spearmanr
    from sklearn.metrics import cohen_kappa_score

    chave = pd.read_csv(DESTINO / "_chave.csv")
    fa = pd.read_csv(DESTINO / "folha_anotador_A.csv")
    fb = pd.read_csv(DESTINO / "folha_anotador_B.csv")
    df = chave.merge(fa, on="caso").merge(fb, on="caso", suffixes=("_A", "_B"))
    for c in ("suportada", "correta"):
        for x in ("A", "B"):
            df[f"{c}_{x}"] = pd.to_numeric(df[f"{c}_{x}"], errors="coerce")
        df[c] = df[[f"{c}_A", f"{c}_B"]].mean(axis=1)  # nota humana = média dos dois
    feitos = df.dropna(subset=["suportada_A", "suportada_B", "correta_A", "correta_B"])
    print(f"casos anotados pelos dois: {len(feitos)} de {len(df)}\n")

    print("== Concordância entre avaliadores (kappa de Cohen ponderado, escala 0/0.5/1)")
    for c in ("suportada", "correta"):
        x, y = (feitos[f"{c}_A"] * 2).astype(int), (feitos[f"{c}_B"] * 2).astype(int)
        k = cohen_kappa_score(x, y, weights="linear")
        print(f"   {c:<10} kappa = {k:.2f} | acordo exato {np.mean(x == y):.0%}")
    print()
    rng = np.random.default_rng(SEMENTE)

    def ic_rho(x, y, n=5000):
        x, y = np.asarray(x, float), np.asarray(y, float)
        rs = []
        for _ in range(n):
            i = rng.integers(0, len(x), len(x))
            if np.std(x[i]) > 0 and np.std(y[i]) > 0:
                rs.append(spearmanr(x[i], y[i])[0])
        return np.percentile(rs, [2.5, 97.5])

    print("== Humano (média dos dois) vs métricas automáticas: Spearman [IC95 bootstrap]")
    pares = [("suportada", FAITH), ("correta", F1), ("correta", "valores_corretos"),
             ("correta", "answer_relevancy"), ("suportada", "valores_corretos")]
    linhas = []
    for h, m in pares:
        d = feitos[[h, m]].dropna()
        rho, p = spearmanr(d[h], d[m])
        lo, hi = ic_rho(d[h], d[m])
        linhas.append({"humano": h, "metrica": m, "n": len(d), "spearman": rho,
                       "ic_inf": lo, "ic_sup": hi, "p": p})
        print(f"   {h:<10} vs {m:<30} rho = {rho:+.2f} [{lo:+.2f}, {hi:+.2f}] n={len(d)} p={p:.3f}")

    print("\n== Por estrato da faithfulness: média humana de 'suportada'")
    print(feitos.groupby("estrato")[["suportada", FAITH]].agg(["mean", "count"]).round(2))

    print("\n== Juiz como detetor de respostas não totalmente suportadas (humano < 1)")
    y = feitos["suportada"] < 1
    for corte in (1.0, 0.8, 0.5):
        pred = feitos[FAITH] < corte
        vp = int((pred & y).sum())
        print(f"   faithfulness < {corte}: deteta {vp} de {int(y.sum())} "
              f"| {vp} de {int(pred.sum())} assinaladas estão de facto não suportadas")

    # separação "contexto incompleto" vs "gerador" na análise de erros: o context_recall acerta?
    print("\n== Respostas incorretas (humano < 1): context_recall do juiz")
    inc = feitos[feitos["correta"] < 1]
    print(inc.groupby(inc["context_recall"] == 1).size().rename({True: "contexto completo",
                                                                 False: "contexto incompleto"}))

    print("\n== Por modelo: média humana vs juiz")
    print(feitos.groupby("modelo")[["suportada", FAITH, "correta", F1]].mean().round(2))

    out = RAIZ / "outputs" / "inferencia"
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(linhas).round(4).to_csv(out / "validacao_juiz.csv", index=False)
    print(f"\nCSV em {out}/validacao_juiz.csv")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("passo", choices=["amostra", "analisar"])
    args = ap.parse_args()
    amostra(load_config()) if args.passo == "amostra" else analisar()


if __name__ == "__main__":
    main()
