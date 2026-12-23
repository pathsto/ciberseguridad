#!/usr/bin/env bash
# Arma trabajo/ con tu lista por completar y diez pedidos al azar. En Windows: python salida.py preparar
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B salida.py preparar
