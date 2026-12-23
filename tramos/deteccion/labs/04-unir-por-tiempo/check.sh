#!/usr/bin/env bash
# Comprueba lo que escribiste en trabajo/. Uso: bash check.sh [a-mano|por-hora|regla|a-tal-hora]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B taller.py comprobar "$@"
