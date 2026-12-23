#!/usr/bin/env bash
# Comprueba las cinco consultas de trabajo/.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 uniones.py comprobar
