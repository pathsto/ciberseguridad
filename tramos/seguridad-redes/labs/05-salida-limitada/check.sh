#!/usr/bin/env bash
# Revisa tu lista y tu ronda, o una sola: bash check.sh lista. En Windows: python salida.py comprobar
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B salida.py comprobar "$@"
