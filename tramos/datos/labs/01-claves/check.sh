#!/usr/bin/env bash
# Compara trabajo/respuestas.txt con las filas de trabajo/ronda.sql.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 ronda.py revisar
