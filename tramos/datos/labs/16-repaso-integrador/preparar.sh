#!/usr/bin/env bash
# Crea trabajo/ con la base número 1, o con la del número que le pases.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 sombreros.py preparar "$@"
