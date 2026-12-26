#!/bin/sh
# Uso: sh check.sh TU_COPIA TU_ENTREGA    por ejemplo: sh check.sh percha etapa-4
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -B "$lab/comprobar.py" "${1:-percha}" "${2:-etapa-4}"
