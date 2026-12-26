#!/usr/bin/env bash
# Crea trabajo/ con los registros y los archivos para completar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B taller.py preparar
