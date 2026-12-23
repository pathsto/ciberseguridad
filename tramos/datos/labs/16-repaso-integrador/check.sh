#!/usr/bin/env bash
# Revisa el dictamen y la base de SQLite. Con «postgres», los permisos y la copia restaurada.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 sombreros.py revisar "$@"
