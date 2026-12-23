#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [cruces|ronda|linea|sueltos|series]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
case $que in
    cruces | ronda | linea | sueltos | series | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con cruces, ronda, linea, sueltos o series" >&2
        exit 1
        ;;
esac
if [[ ! -f $destino/respuestas.txt ]]; then
    echo "No encuentro $destino/respuestas.txt. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "$que" "$destino"
