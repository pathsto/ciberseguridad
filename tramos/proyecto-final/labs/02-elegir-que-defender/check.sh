#!/bin/sh
# Uso: sh check.sh TU_COPIA ETAPA_1 ETAPA_2    por ejemplo: sh check.sh percha etapa-1 etapa-2
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -B "$lab/comprobar.py" "${1:-percha}" "${2:-etapa-1}" "${3:-etapa-2}"
