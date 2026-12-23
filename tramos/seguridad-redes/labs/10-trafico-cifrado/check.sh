#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/respuestas.txt. Uso: bash check.sh [doce|ronda]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
if [[ $que != doce && $que != ronda && $que != todo ]]; then
    echo "Uso: bash check.sh, bash check.sh doce o bash check.sh ronda" >&2
    exit 1
fi
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "$que" "$destino"
