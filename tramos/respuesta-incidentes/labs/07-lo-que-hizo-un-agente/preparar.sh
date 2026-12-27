#!/usr/bin/env bash
# Crea trabajo/ con el agente en pausa y los archivos para completar. Uso: bash preparar.sh [en]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B agente.py preparar "$@"
