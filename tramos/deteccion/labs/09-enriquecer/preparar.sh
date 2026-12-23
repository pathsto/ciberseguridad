#!/usr/bin/env bash
# Arma trabajo/, con la base cargada y los archivos para completar. Uso: bash preparar.sh
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
destino=${TRABAJO:-trabajo}
if [[ -e $destino ]]; then
    echo "Ya existe $destino. Para empezar de nuevo, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
python3 -B revisar.py preparar
