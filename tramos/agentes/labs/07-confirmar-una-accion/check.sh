#!/usr/bin/env bash
# Prueba tu pausa.py. En Windows, corré directamente: py check.py
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B check.py "$@"
