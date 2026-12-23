#!/usr/bin/env bash
# Crea trabajo/ con las bases y los archivos para completar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B taller.py preparar
