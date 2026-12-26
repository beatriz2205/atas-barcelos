#!/bin/bash
# executa_tudo.sh — ciclo completo autónomo, para correr sem supervisão (ex.: durante a noite):
#   1) geração das respostas para os 6 modelos, repetindo cada modelo enquanto houver
#      respostas vazias (até MAX_TENTATIVAS);
#   2) avaliação com RAGAS e sem limite de tempo prático, repetida se falhar.
# Log em outputs/executa_tudo.log (a última linha indica FIM_OK ou FIM_ERRO).

set -u
cd "$(dirname "$0")/.." || exit 1
LOG="outputs/executa_tudo.log"
MAX_TENTATIVAS=3
MAX_AVALIACOES=5
INTERVALO=600

source /home/tiago/miniconda3/etc/profile.d/conda.sh
conda activate atas
# a LD_LIBRARY_PATH herdada do VS Code quebra o tesseract
unset LD_LIBRARY_PATH

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG"; }
tentativas_vazias() {  # nº de respostas vazias numa pasta de execução
  python - "$1" <<'PYEOF'
import json, sys
v = 0
try:
    for l in open(sys.argv[1]):
        r = json.loads(l)
        if not (r.get("resposta") or "").strip():
            v += 1
except FileNotFoundError:
    v = 999
print(v)
PYEOF
}

log "=== INICIO do ciclo autónomo ==="

# --- 1) geração, modelo a modelo, repetindo enquanto houver respostas vazias ---
for MODELO in qwen3-8b gervasio-8b-ptpt amalia-0626-sft-9b amalia-0626-dpo-9b phi4-14b ministral-3-14b; do
  for t in $(seq 1 $MAX_TENTATIVAS); do
    log "geração: $MODELO (tentativa $t)"
    python src/experiencia/run.py --models "$MODELO" >> "$LOG" 2>&1
    FICHEIRO="outputs/$MODELO/baseline/answers.jsonl"
    VAZIAS=$(tentativas_vazias "$FICHEIRO")
    log "geração: $MODELO -> $VAZIAS respostas vazias"
    [ "$VAZIAS" = "0" ] && break
    # a geração reescreve o ficheiro todo; repetir só compensa se não for erro do servidor
    sleep 60
  done
done
log "geração concluída para todos os modelos"

# --- 2) avaliação completa (RAGAS sem limite de tempo prático), repetida se falhar ---
for t in $(seq 1 $MAX_AVALIACOES); do
  log "avaliação: tentativa $t (RAGAS, timeout ~ilimitado)"
  if python src/experiencia/evaluate.py --timeout 1000000 >> "$LOG" 2>&1; then
    log "avaliação concluída com sucesso"
    log "=== FIM_OK ==="
    exit 0
  fi
  log "avaliação falhou (tentativa $t); nova tentativa em $INTERVALO s"
  sleep $INTERVALO
done
log "=== FIM_ERRO: avaliações esgotadas ==="
exit 1
