#!/usr/bin/env bash
# Crea trabajo/ con los archivos para completar. Uso: bash preparar.sh [en]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B traspaso.py preparar "$@"
