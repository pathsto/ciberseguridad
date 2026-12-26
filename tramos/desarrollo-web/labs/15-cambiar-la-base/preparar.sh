#!/usr/bin/env bash
# Arma trabajo/ con la versión inicial y tu tabla de cuentas. Uso: bash preparar.sh [es|en]
set -euo pipefail
cd "$(dirname "$0")"
python3 -B laboratorio.py preparar "$@"
