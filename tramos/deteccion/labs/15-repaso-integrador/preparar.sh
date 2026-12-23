#!/usr/bin/env bash
# Arma trabajo/ con una semana de registros inventados. Uso: bash preparar.sh [número]
set -euo pipefail
cd "$(dirname "$0")"
python3 -B armar.py "$@"
