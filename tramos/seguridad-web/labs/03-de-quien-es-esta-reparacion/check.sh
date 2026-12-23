#!/usr/bin/env bash
# Prueba tu taller.py y tu pruebas.py. En Windows, corré directamente: python check.py
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B check.py
