#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [mano|consulta|decision]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
