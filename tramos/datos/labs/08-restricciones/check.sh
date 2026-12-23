#!/usr/bin/env bash
# Comprueba trabajo/reglas.sql y trabajo/filas.sql.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 turnos.py completo
