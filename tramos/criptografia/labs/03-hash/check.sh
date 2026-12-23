#!/usr/bin/env bash
# Compara trabajo/respuestas.txt con la ronda. No dice la respuesta: dice qué revisar.
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B situaciones.py verificar "$destino"
