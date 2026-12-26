#!/usr/bin/env bash
# Uso: bash check.sh [archivo]. Compara un CSV de trabajo/ con la exportación, registro por registro.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
[[ -d trabajo ]] || { echo 'No existe trabajo/. Corré bash preparar.sh' >&2; exit 2; }
exec python3 -I -B comparar.py "trabajo/${1:-salida.csv}"
