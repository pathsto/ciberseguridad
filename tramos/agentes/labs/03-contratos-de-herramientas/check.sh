#!/usr/bin/env bash
# Prueba tus contratos y tu validador. En Windows, corré directamente: py check.py
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B check.py "$@"
