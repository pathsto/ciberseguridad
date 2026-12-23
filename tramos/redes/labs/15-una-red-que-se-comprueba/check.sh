#!/usr/bin/env bash
# Revisa trabajo/. Sin nada más, la tabla y las reglas; con «tabla» o «reglas», solo eso.
# Dice qué no se cumple, no cómo se arregla. Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-todo}" in
    tabla | reglas) exec python3 -I red.py comprobar "$1" ;;
    todo) ;;
    *) echo 'Uso: bash check.sh [tabla | reglas]' >&2; exit 2 ;;
esac
mal=0
echo '== tabla (parte 2)'
python3 -I red.py comprobar tabla || mal=1
echo '== reglas (parte 3)'
python3 -I red.py comprobar reglas || mal=1
exit "$mal"
