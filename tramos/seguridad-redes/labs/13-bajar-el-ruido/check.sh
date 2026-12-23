#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [ronda|cambio]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
if [[ $que != ronda && $que != cambio && $que != todo ]]; then
    echo "Uso: bash check.sh, bash check.sh ronda o bash check.sh cambio" >&2
    exit 2
fi
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 2
fi
python3 -B revisar.py "$que" "$destino"
