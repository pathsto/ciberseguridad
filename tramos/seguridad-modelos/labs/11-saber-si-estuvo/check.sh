#!/usr/bin/env bash
# Revisa tu trabajo. Uso: bash check.sh [confiado|suavizado|categoria|ronda]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
if [[ ! $que =~ ^(confiado|suavizado|categoria|ronda|todo)$ ]]; then
    echo "Uso: bash check.sh, o con una parte: bash check.sh confiado, suavizado, categoria o ronda" >&2
    exit 2
fi
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 2
fi
TRABAJO=$destino python3 -B verificar.py "$que" "$destino"
