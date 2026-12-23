#!/usr/bin/env bash
# Uso: bash check.sh [semilla]. Prueba los programas de trabajo/ con líneas armadas al azar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
[[ -d trabajo ]] || { echo 'No existe trabajo/. Corré bash preparar.sh' >&2; exit 2; }
exec python3 -I comprobar.py trabajo "$@"
