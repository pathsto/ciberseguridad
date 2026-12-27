#!/usr/bin/env bash
# Revisa lo que hay en trabajo/. Uso: bash check.sh [cambios|equipo|primera|copias|base]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
