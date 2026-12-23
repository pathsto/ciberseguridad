#!/usr/bin/env bash
# Crea trabajo/ con la base y los archivos para completar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B cobertura.py preparar
