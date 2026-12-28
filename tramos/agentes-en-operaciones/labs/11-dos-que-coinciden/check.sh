#!/usr/bin/env bash
# Prueba tus cuentas. En Windows, corré directamente: py revisar.py
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B revisar.py "$@"
