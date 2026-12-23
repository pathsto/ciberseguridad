#!/usr/bin/env bash
# Revisa trabajo/. Sin nada más, la ronda y las reglas; con «ronda» o «reglas», solo eso.
# Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-todo}" in
    ronda | reglas) exec python3 -I filtro.py comprobar "$1" ;;
    todo) ;;
    *) echo 'Uso: bash check.sh [ronda | reglas]' >&2; exit 2 ;;
esac
mal=0
echo '== ronda (parte 3)'
python3 -I filtro.py comprobar ronda || mal=1
echo '== reglas (parte 4)'
python3 -I filtro.py comprobar reglas || mal=1
exit "$mal"
