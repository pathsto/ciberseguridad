#!/usr/bin/env bash
# Compara tu inventario con los archivos de la red.
# Uso: bash check.sh          la red de la clase
#      bash check.sh ronda    la red nueva
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B red.py revisar "${1:-clase}"
