#!/usr/bin/env bash
# Comprueba las consultas de trabajo/.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 taller.py comprobar "$@"
