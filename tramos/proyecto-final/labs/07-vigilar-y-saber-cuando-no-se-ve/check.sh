#!/bin/sh
# Uso: sh check.sh QUINCENA TU_ENTREGA    por ejemplo: sh check.sh quincena etapa-7
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -B "$lab/comprobar.py" "${1:-quincena}" "${2:-etapa-7}"
