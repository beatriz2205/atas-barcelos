"""5) Inferência emparelhada por pergunta: que diferenças são maiores do que o acaso?

As médias por execução (uma por modelo x pipeline) deitam fora a informação por
pergunta. Aqui a unidade é a pergunta: cada pergunta é respondida por todos os
modelos em todos os pipelines, por isso as comparações são emparelhadas.

  * Efeito de um pipeline (RQ2): diferença variante - referência, pergunta a pergunta,
    em cada modelo; o efeito global é a média sobre todos os pares (modelo, pergunta).
  * Diferença entre modelos (RQ1): diferença modelo A - modelo B, pergunta a pergunta,
    no baseline e em média sobre os pipelines.
  * Teste global (RQ1 e RQ2): o fator (modelo ou pipeline) importa? Um único teste por
    métrica, sem comparações múltiplas: permutam-se os rótulos do fator dentro de cada
    pergunta e compara-se a variância das médias por nível com a observada.
  * Ruído (se existir a execução baseline_replica): a mesma estatística entre duas
    execuções com a mesma configuração. Um efeito menor do que este não se distingue
    da variabilidade entre execuções.

Incerteza:
  * IC95 por bootstrap por pergunta (reamostram-se perguntas, com todos os modelos de
    cada pergunta, porque as respostas à mesma pergunta não são independentes);
  * valor-p por permutação de sinais ao nível da pergunta (sob a hipótese nula, trocar
    variante e referência numa pergunta não muda nada), com correção de Holm sobre as
    variantes de cada métrica (RQ2) e sobre os três pares planeados de cada métrica (RQ1).

A alucinação só se calcula nas perguntas sem resposta e a falsa recusa nas perguntas
com resposta (taxas condicionais, sem a diluição pelas restantes perguntas).

Uso:
  python src/analise/inferencia.py                    # todas as respostas
  python src/analise/inferencia.py --sem-truncadas    # exclui pares com resposta vazia/truncada
  python src/analise/inferencia.py --ref ocr_deskew   # outra referência para o RQ2
Resultados em outputs/inferencia/ (CSV).
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # src/: common e os pacotes

from common import load_config, read_jsonl
from experiencia.evaluate import respondivel

METRICAS = {
    "faithfulness": "Faith.",
    "answer_relevancy": "Rel.",
    "factual_correctness(mode=f1)": "F1",
    "valores_corretos": "Val.",
    "abstencao_correta": "Abst.",
    "alucinacao": "Aluc.|sem resp.",
    "falsa_recusa": "F.Rec.|com resp.",
}
# sentido favorável de cada métrica (para contar modelos que melhoram)
MAIOR_E_MELHOR = {m: m not in ("alucinacao", "falsa_recusa") for m in METRICAS}
PARES_RQ1 = [("phi4-14b", "ministral-3-14b"), ("qwen3-8b", "gervasio-8b-ptpt"),
             ("amalia-0626-sft-9b", "amalia-0626-dpo-9b"), ("phi4-14b", "qwen3-8b")]
PARES_EXPLORATORIOS = {("phi4-14b", "qwen3-8b")}  # fora da família corrigida por Holm
B_GLOBAL = 5000
REPLICA = "baseline_replica"
B = 10000
RNG = np.random.default_rng(2025)


def carregar(out: Path, sem_truncadas: bool) -> pd.DataFrame:
    partes = []
    for f in sorted(out.glob("*/*/avaliacao.csv")):
        d = pd.read_csv(f)
        meta = f.with_name("meta.json")
        mt = None
        if meta.exists():
            m = json.loads(meta.read_text(encoding="utf-8"))
            mt = ((m.get("pipeline") or {}).get("generation") or {}).get("max_tokens")
        d["modelo"], d["pipeline"] = f.parts[-3], f.parts[-2]
        resp_path = f.with_name("answers.jsonl")
        if resp_path.exists():  # texto completo dos excertos, para comparar contextos
            ctx = {r["id"]: "\x1e".join(r.get("contextos") or []) for r in read_jsonl(resp_path)}
            d["contextos"] = d["id"].map(ctx)
        resp = d["resposta"].fillna("").astype(str)
        d["_invalida"] = (resp.str.strip() == "") | (
            (d["tokens_out"].fillna(0) >= mt) if mt else False)
        partes.append(d)
    df = pd.concat(partes, ignore_index=True)
    df["respondivel"] = df.apply(respondivel, axis=1)
    # taxas condicionais: cada erro só é possível num dos tipos de pergunta
    df.loc[df["respondivel"], "alucinacao"] = np.nan
    df.loc[~df["respondivel"], "falsa_recusa"] = np.nan
    if sem_truncadas:
        df.loc[df["_invalida"], list(METRICAS)] = np.nan
    return df


def tabela(df: pd.DataFrame, metrica: str) -> pd.DataFrame:
    """Matriz (modelo, pipeline) x pergunta de uma métrica."""
    return df.pivot_table(index=["modelo", "pipeline"], columns="id", values=metrica,
                          aggfunc="first")


def estatistica(dif: pd.DataFrame) -> dict:
    """dif: linhas = modelos, colunas = perguntas (NaN = par inválido).

    Média sobre os pares válidos; IC95 por bootstrap de perguntas; valor-p por
    permutação de sinais por pergunta."""
    dif = dif.dropna(axis=1, how="all")
    x = dif.to_numpy(dtype=float)
    if x.size == 0 or np.isnan(x).all():
        return {}
    valido = ~np.isnan(x)
    soma_q, n_q = np.where(valido, x, 0).sum(0), valido.sum(0)
    media = soma_q.sum() / n_q.sum()
    nq = x.shape[1]
    idx = RNG.integers(0, nq, size=(B, nq))
    boot = soma_q[idx].sum(1) / n_q[idx].sum(1)
    sinais = RNG.choice([-1.0, 1.0], size=(B, nq))
    perm = (sinais * soma_q).sum(1) / n_q.sum()
    p = (np.sum(np.abs(perm) >= abs(media) - 1e-12) + 1) / (B + 1)
    return {"efeito": media, "ic_inf": np.percentile(boot, 2.5),
            "ic_sup": np.percentile(boot, 97.5), "p": p,
            "n_perguntas": int((n_q > 0).sum()), "n_pares": int(n_q.sum())}


def holm(p: pd.Series) -> pd.Series:
    ordem = p.sort_values()
    m = len(ordem)
    aj = np.maximum.accumulate([(m - i) * v for i, v in enumerate(ordem)])
    return pd.Series(np.minimum(aj, 1), index=ordem.index).reindex(p.index)


def efeitos_pipelines(df, ref, modelos, pipelines):
    linhas, por_modelo = [], []
    for met in METRICAS:
        t = tabela(df, met)
        for p in pipelines:
            if p == ref:
                continue
            dif = pd.DataFrame({mo: t.loc[(mo, p)] - t.loc[(mo, ref)] for mo in modelos
                                if (mo, p) in t.index and (mo, ref) in t.index}).T
            if dif.empty:
                continue
            s = estatistica(dif)
            if not s:
                continue
            por_mod = dif.mean(axis=1)
            fav = (por_mod > 0) if MAIOR_E_MELHOR[met] else (por_mod < 0)
            linhas.append({"metrica": met, "pipeline": p, **s,
                           "modelos_favoraveis": f"{int(fav.sum())}/{len(por_mod)}"})
            for mo in dif.index:
                sm = estatistica(dif.loc[[mo]])
                if sm:
                    por_modelo.append({"metrica": met, "pipeline": p, "modelo": mo, **sm})
    res = pd.DataFrame(linhas)
    res["p_holm"] = res.groupby("metrica")["p"].transform(holm)
    return res, pd.DataFrame(por_modelo)


def comparar_modelos(df, pipelines):
    linhas = []
    for met in METRICAS:
        t = tabela(df, met)
        for a, b in PARES_RQ1:
            for nome, pips in (("baseline", ["baseline"]), ("media_pipelines", pipelines)):
                dif = pd.DataFrame({p: t.loc[(a, p)] - t.loc[(b, p)] for p in pips
                                    if (a, p) in t.index and (b, p) in t.index}).T
                if dif.empty:
                    continue
                # média por pergunta sobre os pipelines: os pipelines não são réplicas
                # independentes, por isso a unidade de reamostragem continua a ser a pergunta
                s = estatistica(dif.mean(axis=0).to_frame().T)
                if s:
                    linhas.append({"metrica": met, "comparacao": f"{a} - {b}",
                                   "pipelines": nome,
                                   "exploratoria": (a, b) in PARES_EXPLORATORIOS, **s})
    res = pd.DataFrame(linhas)
    # Holm sobre os pares planeados de cada métrica, como no RQ2 sobre as variantes
    plan = ~res["exploratoria"]
    res.loc[plan, "p_holm"] = res[plan].groupby(["metrica", "pipelines"])["p"].transform(holm)
    return res


def teste_global(df, modelos, pipelines):
    """O modelo (ou o pipeline) importa? Estatística: variância das médias por nível do
    fator, sobre as perguntas e o outro fator. Nula: dentro de cada pergunta, os rótulos
    do fator são permutáveis (a mesma permutação para todos os níveis do outro fator)."""
    linhas = []
    for met in METRICAS:
        t = tabela(df, met)
        perguntas = [q for q in t.columns if t[q].notna().any()]
        a = np.full((len(perguntas), len(modelos), len(pipelines)), np.nan)
        for i, m in enumerate(modelos):
            for j, p in enumerate(pipelines):
                if (m, p) in t.index:
                    a[:, i, j] = t.loc[(m, p), perguntas].to_numpy(dtype=float)
        nq = a.shape[0]
        for fator, eixo in (("modelo", 1), ("pipeline", 2)):
            outro = 3 - eixo
            obs = float(np.nanvar(np.nanmean(a, axis=(0, outro))))
            k = a.shape[eixo]
            perm = np.argsort(RNG.random((B_GLOBAL, nq, k)), axis=-1)
            if eixo == 1:
                x = np.take_along_axis(a[None], perm[..., None], axis=2)
            else:
                x = np.take_along_axis(a[None], perm[:, :, None, :], axis=3)
            nulos = np.nanvar(np.nanmean(x, axis=(1, outro + 1)), axis=-1)
            p = (np.sum(nulos >= obs - 1e-15) + 1) / (B_GLOBAL + 1)
            linhas.append({"metrica": met, "fator": fator, "niveis": k,
                           "n_perguntas": nq, "variancia_obs": obs, "p": p})
    return pd.DataFrame(linhas)


def variancia(resumo: pd.DataFrame) -> pd.DataFrame:
    """Decomposição da variância das configurações num modelo aditivo (modelo + pipeline
    + resíduo), em % da soma de quadrados total. Usa as médias por configuração
    (resumo_por_modelo.csv), uma linha por modelo e pipeline."""
    linhas = []
    for m in METRICAS:
        y = resumo[m]
        g = y.mean()
        total = ((y - g) ** 2).sum()
        sq_mod = ((resumo.groupby("modelo")[m].transform("mean") - g) ** 2).sum()
        sq_pip = ((resumo.groupby("pipeline")[m].transform("mean") - g) ** 2).sum()
        linhas.append({"metrica": m, "modelo_pct": 100 * sq_mod / total,
                       "pipeline_pct": 100 * sq_pip / total,
                       "residuo_pct": 100 * (total - sq_mod - sq_pip) / total})
    return pd.DataFrame(linhas)


def fmt(r):
    sig = "*" if r.get("p_holm", r["p"]) < 0.05 else " "
    return f"{r['efeito']:+.3f} [{r['ic_inf']:+.3f}, {r['ic_sup']:+.3f}] p={r['p']:.3f}{sig}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default="baseline")
    ap.add_argument("--sem-truncadas", action="store_true")
    args = ap.parse_args()

    cfg = load_config()
    out = Path(cfg["paths"]["outputs_dir"])
    df = carregar(out, args.sem_truncadas)
    modelos = [m["name"] for m in cfg["models"]]
    pipelines = [p for p in cfg["pipelines"] if p != REPLICA and p in set(df["pipeline"])]
    destino = out / "inferencia"
    destino.mkdir(exist_ok=True)
    suf = ("_" + args.ref if args.ref != "baseline" else "") + ("_sem_truncadas" if args.sem_truncadas else "")

    efeitos, por_modelo = efeitos_pipelines(df, args.ref, modelos, pipelines)
    efeitos.round(4).to_csv(destino / f"efeitos_pipeline{suf}.csv", index=False)
    por_modelo.round(4).to_csv(destino / f"efeitos_pipeline_por_modelo{suf}.csv", index=False)
    print(f"=== RQ2: efeito de cada variante face a '{args.ref}' (média dos pares modelo x pergunta)")
    print("    efeito [IC95 bootstrap por pergunta] p de permutação; * = p de Holm < 0,05\n")
    for met, g in efeitos.groupby("metrica", sort=False):
        print(f"-- {METRICAS[met]}")
        for _, r in g.iterrows():
            print(f"   {r['pipeline']:<18} {fmt(r)}  modelos favoráveis {r['modelos_favoraveis']}")

    # Ruído: duas execuções com o mesmo contexto. Sem réplica, usa-se o ocr_deskew, que
    # num corpus digital produz os mesmos chunks que o baseline (índice reconstruído).
    controlo = REPLICA if REPLICA in set(df["pipeline"]) else "ocr_deskew"
    if args.ref == "baseline" and controlo in set(df["pipeline"]):
        sub = df[df["pipeline"].isin(["baseline", controlo])]
        ruido, ruido_mod = efeitos_pipelines(sub, "baseline", modelos, [controlo])
        b = df[df["pipeline"] == "baseline"].set_index(["modelo", "id"])
        c = df[df["pipeline"] == controlo].set_index(["modelo", "id"])
        comuns = b.index.intersection(c.index)
        iguais = (b.loc[comuns, "resposta"].fillna("") == c.loc[comuns, "resposta"].fillna("")
                  ).groupby(level=0).agg(["sum", "count"])
        mesmo_ctx = (b.loc[comuns, "contextos"].astype(str)
                     == c.loc[comuns, "contextos"].astype(str))
        mesma_resp = (b.loc[comuns, "resposta"].fillna("").str.strip()
                      == c.loc[comuns, "resposta"].fillna("").str.strip())
        iguais["contextos_iguais"] = mesmo_ctx.groupby(level=0).sum()
        iguais["respostas_diferentes_mesmo_contexto"] = (mesmo_ctx & ~mesma_resp).groupby(level=0).sum()
        iguais = iguais.rename(columns={"sum": "respostas_iguais", "count": "n"})
        ruido.round(4).to_csv(destino / f"ruido_{controlo}{suf}.csv", index=False)
        ruido_mod.round(4).to_csv(destino / f"ruido_{controlo}_por_modelo{suf}.csv", index=False)
        iguais.to_csv(destino / f"respostas_iguais_{controlo}{suf}.csv")
        print(f"\n=== Ruído: {controlo} - baseline (mesmo contexto, outra execução)")
        for _, r in ruido.iterrows():
            print(f"   {METRICAS[r['metrica']]:<18} {fmt(r)}")
        print("   respostas iguais / 28 por modelo: "
              + ", ".join(f"{m} {int(v['respostas_iguais'])}" for m, v in iguais.iterrows()))
        print("   (contextos_iguais compara o texto completo dos excertos recuperados)")

    rq1 = comparar_modelos(df, pipelines)
    rq1.round(4).to_csv(destino / f"comparacao_modelos{suf}.csv", index=False)
    print("\n=== RQ1: diferença entre modelos, emparelhada por pergunta")
    print("    * = p de Holm < 0,05 sobre os três pares planeados (a 4.ª comparação é exploratória)")
    for (comp, nome), g in rq1.groupby(["comparacao", "pipelines"], sort=False):
        print(f"-- {comp} ({nome})")
        for _, r in g.iterrows():
            ph = "" if pd.isna(r.get("p_holm")) else f" p_holm={r['p_holm']:.3f}"
            print(f"   {METRICAS[r['metrica']]:<18} {fmt(r)}{ph}")

    glob_ = teste_global(df, modelos, pipelines)
    glob_.round(6).to_csv(destino / f"teste_global{suf}.csv", index=False)
    print("\n=== Teste global por permutação dentro de cada pergunta (o fator importa?)")
    for met, g in glob_.groupby("metrica", sort=False):
        v = {r["fator"]: r["p"] for _, r in g.iterrows()}
        print(f"   {METRICAS[met]:<18} modelo p={v['modelo']:.4f}   pipeline p={v['pipeline']:.4f}")
    resumo = out / "resumo_por_modelo.csv"
    if resumo.exists() and not args.sem_truncadas and args.ref == "baseline":
        r = pd.read_csv(resumo)
        var = variancia(r[r["pipeline"] != REPLICA])
        var.round(1).to_csv(destino / "variancia.csv", index=False)
        print("\n=== Decomposição da variância das configurações (% modelo / pipeline / resíduo)")
        for _, v in var.iterrows():
            print(f"   {METRICAS[v['metrica']]:<18} {v['modelo_pct']:4.0f} {v['pipeline_pct']:4.0f} {v['residuo_pct']:4.0f}")
    print(f"\nCSV em {destino}/")


if __name__ == "__main__":
    main()
