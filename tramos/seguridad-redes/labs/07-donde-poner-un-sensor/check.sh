#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [lugares|reloj|eventos|guardar]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
if [[ ! $que =~ ^(lugares|reloj|eventos|guardar|todo)$ ]]; then
    echo "Uso: bash check.sh, o con una parte: lugares, reloj, eventos o guardar" >&2
    exit 1
fi
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "$que" "$destino"
