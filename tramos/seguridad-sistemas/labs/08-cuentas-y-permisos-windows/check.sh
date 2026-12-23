#!/usr/bin/env bash
# Revisa tu trabajo. Uso: bash check.sh [mano | funcion | tabla]. Sin nada, mano y funcion.
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
if [[ ! -f $destino/respuestas.txt || ! -f $destino/acceso.py ]]; then
    echo "No encuentro $destino/. Empezá con: bash preparar.sh" >&2
    exit 1
fi
case "${1:-todo}" in
    mano | funcion | tabla) python3 -B revisar.py "$1" "$destino" ;;
    todo)
        salida=0
        python3 -B revisar.py mano "$destino" || salida=1
        python3 -B revisar.py funcion "$destino" || salida=1
        exit $salida
        ;;
    *) echo "Uso: bash check.sh [mano | funcion | tabla]" >&2; exit 1 ;;
esac
