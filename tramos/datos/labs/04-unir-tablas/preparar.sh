#!/usr/bin/env bash
# Crea trabajo/ con las tres bases y un archivo por consulta.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 uniones.py preparar
