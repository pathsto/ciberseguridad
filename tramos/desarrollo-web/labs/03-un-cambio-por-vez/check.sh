#!/usr/bin/env bash
# Revisa la práctica. Uso: check.sh [arreglos|ludoteca]. Sin nada más, revisa las dos partes.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
case "${1:-todo}" in
    arreglos | ludoteca) exec python3 -I cambios.py revisar "$1" ;;
    todo)
        estado=0
        python3 -I cambios.py revisar arreglos || estado=1
        python3 -I cambios.py revisar ludoteca || estado=1
        exit "$estado"
        ;;
    *) echo 'Uso: bash check.sh [arreglos|ludoteca]' >&2; exit 2 ;;
esac
