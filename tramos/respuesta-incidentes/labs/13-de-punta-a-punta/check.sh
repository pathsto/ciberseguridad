#!/usr/bin/env bash
# Corre las pruebas sobre trabajo/. Uso: bash check.sh [bitacora|linea|hash|agente|accesos|base]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
