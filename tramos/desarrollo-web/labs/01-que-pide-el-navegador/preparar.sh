#!/usr/bin/env bash
# Arma trabajo/ con el sitio y tus dos tablas. Uso: bash preparar.sh [NUMERO] [es|en]
set -euo pipefail
cd "$(dirname "$0")"
python3 -B laboratorio.py preparar "$@"
