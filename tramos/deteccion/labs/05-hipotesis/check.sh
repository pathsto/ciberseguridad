#!/usr/bin/env bash
# Revisa tus fichas. Uso: bash check.sh [antes|1|2|3|otra]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
que=${1:-todo}
case $que in
    antes | 1 | 2 | 3 | otra | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con antes, 1, 2, 3 u otra" >&2
        exit 1
        ;;
esac
if [[ ! -f $destino/semana.db ]]; then
    echo "No encuentro $destino/semana.db. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "$que" "$destino"
