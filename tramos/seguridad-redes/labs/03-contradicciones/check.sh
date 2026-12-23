#!/usr/bin/env bash
# Revisa todo tu trabajo, o una parte: bash check.sh casos. En Windows: python capturas.py comprobar casos
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B capturas.py comprobar "$@"
