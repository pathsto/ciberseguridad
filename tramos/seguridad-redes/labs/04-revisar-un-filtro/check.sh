#!/usr/bin/env bash
# Revisa trabajo/. Sin nada más, las dos cosas; con «revision» o «reglas», solo eso.
# Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-todo}" in
    revision | reglas) exec python3 -I revisar.py comprobar "$1" ;;
    todo) ;;
    *) echo 'Uso: bash check.sh [revision | reglas]' >&2; exit 2 ;;
esac
mal=0
echo '== revisión (parte 2)'
python3 -I revisar.py comprobar revision || mal=1
echo '== reglas (partes 3 y 4)'
python3 -I revisar.py comprobar reglas || mal=1
exit "$mal"
