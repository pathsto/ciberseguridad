#!/usr/bin/env bash
# Revisa lo que hay en trabajo/. Uso: bash check.sh [dibujo|programa|llega|corte|parque]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
