#!/usr/bin/env bash
# Prepara trabajo/. Uso: bash preparar.sh [en]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B redes.py preparar "$@"
