#!/usr/bin/env bash
# Revisa la práctica. Uso: check.sh [pedidos|caso]. Sin nada más, revisa las dos partes.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
case "${1:-todo}" in
    pedidos | caso) exec python3 -I titeres.py revisar "$1" ;;
    todo)
        estado=0
        python3 -I titeres.py revisar pedidos || estado=1
        python3 -I titeres.py revisar caso || estado=1
        exit "$estado"
        ;;
    *) echo 'Uso: bash check.sh [pedidos|caso]' >&2; exit 2 ;;
esac
