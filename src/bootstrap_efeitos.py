"""Intervalos de bootstrap por pergunta para os deltas variante - baseline.

Reamostra identificadores de pergunta com reposição, mantendo as diferenças
pareadas e agrupadas por pergunta entre modelos. Para cada modelo calcula-se a
média nas observações disponíveis; o efeito é a média das seis médias por
modelo. Os intervalos cobrem apenas a amostragem de perguntas nas execuções
existentes, não a variabilidade entre execuções.

Uso: python src/bootstrap_efeitos.py [--replicates 20000] [--seed 20261218]
Escreve outputs/bootstrap_efeitos.csv.
"""

import argparse
import csv
import json
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MODELS = (
    "qwen3-8b",
    "gervasio-8b-ptpt",
    "amalia-0626-sft-9b",
    "amalia-0626-dpo-9b",
    "phi4-14b",
    "ministral-3-14b",
)
PIPELINES = (
    "chunks_2500",
    "top_k_10",
    "hybrid_baseline",
    "hybrid_weighted",
    "rerank",
    "filtro_data",
    "prompt_sem_fontes",
)
METRICS = ("faithfulness", "answer_relevancy", "valores_corretos", "falsa_recusa")
QUESTION_IDS = tuple(f"Q{i:02}" for i in range(1, 29))


def read_metric(model: str, pipeline: str, metric: str) -> dict[str, float | None]:
    path = ROOT / "outputs" / model / pipeline / "avaliacao.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        rows = csv.DictReader(handle)
        result = {}
        for row in rows:
            raw = row.get(metric, "")
            result[row["id"]] = float(raw) if raw not in (None, "") else None
        return result


def percentile(sorted_values: list[float], probability: float) -> float:
    # Interpolação linear pelo método usual de quantis do tipo 7.
    position = (len(sorted_values) - 1) * probability
    low = int(position)
    high = min(low + 1, len(sorted_values) - 1)
    fraction = position - low
    return sorted_values[low] * (1 - fraction) + sorted_values[high] * fraction


def pergunta_respondivel(referencia: str) -> bool:
    # Replica os marcadores de recusa de src/evaluate.py para obter o denominador
    # condicional das taxas de alucinação/falsa recusa.
    import re
    import unicodedata

    normalized = unicodedata.normalize("NFD", referencia.lower())
    normalized = "".join(c for c in normalized if unicodedata.category(c) != "Mn")
    normalized = re.sub(r"\s+", " ", normalized).strip()
    markers = ("nao consta", "nao e possivel", "nao ha informacao", "nao encontr",
               "necessario indicar", "pode indicar", "indique", "especifique", "clarifica")
    return not any(marker in normalized for marker in markers)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replicates", type=int, default=20_000)
    parser.add_argument("--seed", type=int, default=20261218)
    args = parser.parse_args()
    rng = random.Random(args.seed)
    with (ROOT / "data" / "questions.jsonl").open(encoding="utf-8") as handle:
        questions = [json.loads(line) for line in handle if line.strip()]
    answerable_ids = tuple(q["id"] for q in questions
                           if pergunta_respondivel(q["resposta_referencia"]))
    records = []

    for pipeline in PIPELINES:
        for metric in METRICS:
            deltas = {}
            sample_ids = answerable_ids if metric == "falsa_recusa" else QUESTION_IDS
            for model in MODELS:
                baseline = read_metric(model, "baseline", metric)
                variant = read_metric(model, pipeline, metric)
                deltas[model] = {
                    qid: variant[qid] - baseline[qid]
                    for qid in sample_ids
                    if baseline.get(qid) is not None and variant.get(qid) is not None
                }

            model_means = [sum(v.values()) / len(v) for v in deltas.values() if v]
            point = sum(model_means) / len(model_means)
            bootstrap = []
            for _ in range(args.replicates):
                sample = rng.choices(sample_ids, k=len(sample_ids))
                means = []
                for values in deltas.values():
                    observed = [values[qid] for qid in sample if qid in values]
                    if observed:
                        means.append(sum(observed) / len(observed))
                bootstrap.append(sum(means) / len(means))
            bootstrap.sort()
            n_by_model = [len(deltas[m]) for m in MODELS]
            records.append({
                "pipeline": pipeline,
                "metrica": metric,
                "delta_medio": point,
                "ic95_inferior": percentile(bootstrap, 0.025),
                "ic95_superior": percentile(bootstrap, 0.975),
                "n_min_modelo": min(n_by_model),
                "n_max_modelo": max(n_by_model),
                "replicates": args.replicates,
                "seed": args.seed,
            })

    output = ROOT / "outputs" / "bootstrap_efeitos.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=records[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
