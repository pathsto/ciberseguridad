#!/usr/bin/env bash
# Crea trabajo/ con la base y un archivo por consulta.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 taller.py preparar
