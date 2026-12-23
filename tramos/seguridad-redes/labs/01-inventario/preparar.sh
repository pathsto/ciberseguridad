#!/usr/bin/env bash
# Crea trabajo/ con lo que hay que completar y una red nueva.
# Uso: bash preparar.sh [número de red]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B red.py armar "$@"
