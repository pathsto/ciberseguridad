#!/usr/bin/env bash
# Revisa trabajo/respuestas.txt. Uso: bash check.sh [pruebas|informes|ronda]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
if [[ ! $que =~ ^(pruebas|informes|ronda|todo)$ ]]; then
    echo "Uso: bash check.sh, bash check.sh pruebas, bash check.sh informes o bash check.sh ronda" >&2
    exit 2
fi
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 2
fi
python3 -B revisar.py "$que" "$destino"
