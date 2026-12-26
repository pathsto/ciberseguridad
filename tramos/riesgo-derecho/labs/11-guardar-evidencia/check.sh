#!/usr/bin/env bash
# Recalcula los hashes y revisa las planillas de trabajo/. Uso: bash check.sh [carpetas|archivos|pases]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B comprobar.py "$@"
