"""Recalculo das metricas proprias com marcacao de truncagens e respostas vazias.

Nao reavalia nem altera ficheiros: le os avaliacao.csv existentes (com as colunas
RAGAS ja presentes), marca cada resposta como vazia (texto vazio) ou truncada
(tokens_out >= max_tokens da execucao, lido do meta.json de cada celula) e imprime:

  1. medias por celula (modelo x pipeline), com todas as respostas e excluindo
     truncadas/vazias ("limpo");
  2. comparacao pareada entre duas execucoes, sobre as perguntas validas em ambas;
  3. sensibilidade dos efeitos "variante - referencia" em modo limpo, com duas
     referencias (baseline e ocr_deskew), contando os modelos com o mesmo sinal.

Uso:
  python src/recalc_sem_truncagens.py                 # medias e sensibilidade
  python src/recalc_sem_truncagens.py --pareado gervasio-8b-ptpt baseline prompt_sem_fontes
  python src/recalc_sem_truncagens.py --pareado gervasio-8b-ptpt ocr_deskew prompt_sem_fontes
"""

import argparse
import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent / "outputs"

MODELOS = [
    "qwen3-8b",
    "gervasio-8b-ptpt",
    "amalia-0626-sft-9b",
    "amalia-0626-dpo-9b",
    "phi4-14b",
    "ministral-3-14b",
]

PIPELINES = [
    "baseline",
    "prompt_sem_fontes",
    "top_k_10",
    "chunks_2500",
    "filtro_data",
    "ocr_deskew",
    "hybrid_baseline",
    "hybrid_weighted",
    "rerank",
]

METRICAS = [
    "abstencao_correta",
    "alucinacao",
    "falsa_recusa",
    "valores_corretos",
    "faithfulness",
    "answer_relevancy",
]

REF1 = "baseline"
REF2 = "ocr_deskew"


def le_celula(modelo: str, pipeline: str):
    """Le uma celula; devolve (linhas com marcas, max_tokens)."""
    d = RAIZ / modelo / pipeline
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    max_tokens = ((meta.get("pipeline") or {}).get("generation") or {}).get("max_tokens")
    with (d / "avaliacao.csv").open(encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    for r in linhas:
        r["_vazia"] = (r.get("resposta") or "").strip() == ""
        try:
            tokens_out = int(float(r.get("tokens_out") or 0))
        except (TypeError, ValueError):
            tokens_out = 0
        r["_truncada"] = (
            not r["_vazia"] and max_tokens is not None and tokens_out >= max_tokens
        )
    return linhas, max_tokens


def media(linhas, metrica):
    vals = []
    for r in linhas:
        try:
            v = float(r[metrica])
        except (TypeError, ValueError, KeyError):
            continue
        vals.append(v)
    return sum(vals) / len(vals) if vals else None


def fmt(v):
    return "  .  " if v is None else f"{v:5.3f}"


def medias_celula():
    print("=== Medias por celula (all = todas as respostas; limpo = sem truncadas/vazias) ===")
    print(f"{'modelo':<22}{'pipeline':<20}{'n all':>6}{'n limpo':>8}   " + " ".join(f"{m[:7]:>7}" for m in METRICAS))
    for modelo in MODELOS:
        for pipeline in PIPELINES:
            linhas, max_tokens = le_celula(modelo, pipeline)
            limpo = [r for r in linhas if not r["_vazia"] and not r["_truncada"]]
            all_m = [media(linhas, m) for m in METRICAS]
            lim_m = [media(limpo, m) for m in METRICAS]
            print(f"{modelo:<22}{pipeline:<20}{len(linhas):>6}{len(limpo):>8}   "
                  + " ".join(fmt(v) for v in all_m))
            print(f"{'':<56}" + " ".join(fmt(v) for v in lim_m) + "   <- limpo")
    print()


def pareado(modelo, p1, p2):
    """Medias pareadas nas perguntas validas (nao vazias, nao truncadas) em ambas."""
    l1, mt1 = le_celula(modelo, p1)
    l2, mt2 = le_celula(modelo, p2)
    v1 = {r["id"]: r for r in l1 if not r["_vazia"] and not r["_truncada"]}
    v2 = {r["id"]: r for r in l2 if not r["_vazia"] and not r["_truncada"]}
    comuns = sorted(set(v1) & set(v2), key=lambda x: int(x[1:]) if x[1:].isdigit() else 0)
    print(f"=== Pareado {modelo}: {p1} vs {p2} (teto {mt1}/{mt2}), n={len(comuns)} ===")
    print("perguntas comuns: " + ", ".join(comuns))
    for m in METRICAS:
        a = media([v1[i] for i in comuns], m)
        b = media([v2[i] for i in comuns], m)
        if a is None or b is None:
            continue
        print(f"  {m:<20} {a:5.3f} -> {b:5.3f}  ({b - a:+.3f})")
    print()


def sensibilidade():
    """Efeitos limpos das variantes face a duas referencias; conta modelos com mesmo sinal."""
    print("=== Sensibilidade: deltas limpos (variante - referencia), duas referencias ===")
    efeitos = {}
    for pipeline in PIPELINES:
        if pipeline in (REF1, REF2):
            continue
        deltas1, deltas2 = [], []
        for modelo in MODELOS:
            linhas_r1, _ = le_celula(modelo, REF1)
            linhas_r2, _ = le_celula(modelo, REF2)
            linhas_v, _ = le_celula(modelo, pipeline)
            limpo_r1 = [r for r in linhas_r1 if not r["_vazia"] and not r["_truncada"]]
            limpo_r2 = [r for r in linhas_r2 if not r["_vazia"] and not r["_truncada"]]
            limpo_v = [r for r in linhas_v if not r["_vazia"] and not r["_truncada"]]
            for m in METRICAS:
                v = media(limpo_v, m)
                b1 = media(limpo_r1, m)
                b2 = media(limpo_r2, m)
                if None in (v, b1, b2):
                    continue
                deltas1.append((modelo, m, v - b1))
                deltas2.append((modelo, m, v - b2))
        for m in METRICAS:
            d1 = [(mo, d) for mo, mm, d in deltas1 if mm == m]
            d2 = [(mo, d) for mo, mm, d in deltas2 if mm == m]
            if len(d1) < 6 or len(d2) < 6:
                continue
            mesmos = sum(1 for i in range(6) if d1[i][1] * d2[i][1] > 0)
            linha = f"  {pipeline:<18}{m:<20} vs {REF1:<10} " + " ".join(f"{d:+.3f}" for _, d in d1)
            linha += f" | vs {REF2:<10} " + " ".join(f"{d:+.3f}" for _, d in d2)
            linha += f" | mesmos sinais: {mesmos}/6"
            print(linha)
            efeitos[(pipeline, m)] = mesmos
    print()
    print("Efeitos com mesmo sinal nas duas referencias em >=5/6 modelos:")
    for (pipeline, m), n in sorted(efeitos.items()):
        if n >= 5:
            print(f"  {pipeline:<18}{m:<20} {n}/6")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pareado", nargs=3, metavar=("MODELO", "P1", "P2"))
    ap.add_argument("--raiz", default=None, help="pasta outputs alternativa")
    args = ap.parse_args()
    if args.raiz:
        global RAIZ
        RAIZ = Path(args.raiz).resolve()
    if args.pareado:
        pareado(*args.pareado)
        return
    medias_celula()
    pareado("gervasio-8b-ptpt", "baseline", "prompt_sem_fontes")
    sensibilidade()


if __name__ == "__main__":
    main()
