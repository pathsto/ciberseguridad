#!/usr/bin/env bash
# Revisa trabajo/. Sin nada, las dos cosas; con «ronda» o «red», solo una.
# Sale con 0 solo si está bien todo lo que se pidió.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-todo}" in
    ronda | red) exec python3 -I dhcp.py comprobar "$1" ;;
    todo) ;;
    *) echo 'Uso: bash check.sh [ronda | red]' >&2; exit 2 ;;
esac
estado=0
python3 -I dhcp.py comprobar ronda || estado=1
python3 -I dhcp.py comprobar red || estado=1
exit "$estado"
