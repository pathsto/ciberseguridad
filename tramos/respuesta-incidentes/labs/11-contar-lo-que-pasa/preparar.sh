#!/usr/bin/env bash
# Crea trabajo/ con los canales. Uso: bash preparar.sh [en]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B radio.py preparar "$@"
