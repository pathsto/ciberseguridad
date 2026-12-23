#!/usr/bin/env bash
# Arma trabajo/ con las plantillas y una ronda al azar. En Windows: python capturas.py preparar
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B capturas.py preparar
