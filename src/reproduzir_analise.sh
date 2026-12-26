#!/bin/bash
# Reproduz todas as análises do relatório a partir dos resultados já guardados em
# outputs/ (não chama o servidor: não gera respostas nem corre o juiz RAGAS).
# Uso (no ambiente conda do projeto):  bash src/reproduzir_analise.sh
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== 1/5 CSV globais (tabelas por modelo e pipeline)"
python src/experiencia/evaluate.py --so-agregar

echo "== 2/5 Inferência emparelhada (RQ1, RQ2 e ruído entre execuções)"
python src/analise/inferencia.py

echo "== 3/5 Inferência sem respostas vazias ou truncadas (sensibilidade)"
python src/analise/inferencia.py --sem-truncadas > /dev/null

echo "== 4/5 Análise de erros"
python src/analise/analise_erros.py

echo "== 5/5 Validação do juiz com anotação humana"
python src/analise/validar_juiz.py analisar

echo "Concluído: resultados em outputs/ e outputs/inferencia/"
