#!/usr/bin/env bash
# Arma trabajo/ con una ronda al azar y la plantilla de tu plan. En Windows: python alcance.py preparar
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B alcance.py preparar
