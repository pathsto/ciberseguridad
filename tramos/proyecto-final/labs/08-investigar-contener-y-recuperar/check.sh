#!/bin/sh
# Uso: sh check.sh CASO EVIDENCIA TU_ENTREGA    por ejemplo: sh check.sh caso evidencia etapa-8
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -B "$lab/comprobar.py" "${1:-caso}" "${2:-evidencia}" "${3:-etapa-8}"
