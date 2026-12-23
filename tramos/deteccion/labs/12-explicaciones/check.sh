#!/usr/bin/env bash
# Revisa tu investigación. Uso: bash check.sh [1|2|3]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
case $que in
    1 | 2 | 3 | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con el número de la alerta: 1, 2 o 3" >&2
        exit 1
        ;;
esac
if [[ ! -f $destino/semana.db ]]; then
    echo "No encuentro $destino/semana.db. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "$que" "$destino"
