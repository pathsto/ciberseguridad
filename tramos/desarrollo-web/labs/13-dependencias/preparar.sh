#!/usr/bin/env bash
# Arma trabajo/ con la aplicación, su repositorio de Git y tu tabla. Uso: bash preparar.sh [es|en]
set -euo pipefail
cd "$(dirname "$0")"
python3 -B laboratorio.py preparar "$@"
