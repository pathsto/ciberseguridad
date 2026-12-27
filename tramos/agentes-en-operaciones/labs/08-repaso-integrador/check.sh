#!/usr/bin/env bash
# Mira si tu turno está completo. En Windows, corré directamente: py revisar.py practica
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B revisar.py "$@"
