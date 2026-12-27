#!/usr/bin/env bash
# Crea trabajo/ con el disco y las tablas. Uso: bash preparar.sh [en]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B disco.py crear "$@"
