#!/usr/bin/env bash
# Revisa lo que hay en trabajo/. Uso: bash check.sh [entradas|prediccion|recuperados|informe|imagen]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
