#!/usr/bin/env bash
# Revisa lo que hay en trabajo/. Uso: bash check.sh [linea|ocho|busquedas|casos|museo]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
