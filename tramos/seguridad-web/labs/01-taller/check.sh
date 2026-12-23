#!/usr/bin/env bash
# Revisa tu requisitos.txt. En Windows, corré directamente: python rutas.py requisitos.txt
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B rutas.py requisitos.txt
