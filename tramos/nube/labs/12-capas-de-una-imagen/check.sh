#!/usr/bin/env bash
# Revisa lo que hay en trabajo/. Uso: bash check.sh [vista|programa|recetas|corregida|faro]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
