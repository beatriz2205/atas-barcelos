"""Recalcula métricas determinísticas dos outputs sem alterar pontuações RAGAS.

Lê answers.jsonl e o max_tokens de cada meta.json, atualiza os campos próprios
em cada avaliacao.csv e refaz resumo_por_tipo.csv. As colunas RAGAS existentes
são preservadas. Depois, executar `python src/evaluate.py --so-agregar` para
reconstruir os CSV globais sem chamadas ao servidor.
"""

import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from evaluate import COLS_FORA, metricas_proprias, numericas  # noqa: E402


def main() -> None:
    out = ROOT / "outputs"
    count = 0
    # Uma pasta de modelo seguida da pasta de pipeline.
    for answers_path in sorted(out.glob("*/*/answers.jsonl")):
        if "reruns" in answers_path.parts:
            continue
        execution = answers_path.parent
        eval_path = execution / "avaliacao.csv"
        meta_path = execution / "meta.json"
        if not eval_path.exists() or not meta_path.exists():
            continue

        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        max_tokens = (meta.get("pipeline") or {}).get("generation", {}).get("max_tokens")
        rows = [json.loads(line) for line in answers_path.read_text(encoding="utf-8").splitlines()
                if line.strip()]
        df = pd.read_csv(eval_path, keep_default_na=True)
        deterministic = pd.DataFrame([metricas_proprias(row, max_tokens) for row in rows])
        changed = False
        for column in deterministic.columns:
            # Não acrescenta marcadores a artefactos antigos nem reescreve células
            # cujas métricas próprias já coincidem com o cálculo atual.
            if column not in df.columns:
                continue
            old = df[column]
            new = deterministic[column]
            same = old.eq(new) | (old.isna() & new.isna())
            if not bool(same.all()):
                df[column] = new.values
                changed = True

        if not changed:
            continue

        df.drop(columns=COLS_FORA, errors="ignore").to_csv(eval_path, index=False)
        df.groupby("tipo")[numericas(df)].mean().round(3).to_csv(
            execution / "resumo_por_tipo.csv")
        count += 1

    print(f"Métricas determinísticas recalculadas; métricas RAGAS preservadas; células={count}")


if __name__ == "__main__":
    main()
