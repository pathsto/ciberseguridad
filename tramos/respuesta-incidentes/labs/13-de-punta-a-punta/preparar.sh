#!/usr/bin/env bash
# Arma un incidente en trabajo/. Uso: bash preparar.sh [número] [en]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B incidente.py preparar "${@:-13}"
