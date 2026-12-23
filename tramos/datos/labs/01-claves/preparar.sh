#!/usr/bin/env bash
# Crea trabajo/ con la planilla de la clase y una ronda nueva.
# Uso: bash preparar.sh [número de ronda]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ -e trabajo || -L trabajo ]]; then
    # Una carpeta vacía se puede usar; una con archivos, no.
    if [[ -L trabajo || ! -d trabajo ]] || ! contenido=$(ls -A trabajo) || [[ -n $contenido ]]; then
        echo 'Ya hay algo en trabajo. Guardalo en otro lugar antes de empezar de nuevo.' >&2
        exit 1
    fi
fi
command -v python3 > /dev/null || { echo 'No encuentro python3. Para la parte 3, copiá prestamos.sql a trabajo/; para la 4, usá la ronda impresa.' >&2; exit 1; }
python3 ronda.py armar "$@"
cp prestamos.sql trabajo/prestamos.sql
echo 'Listo: trabajo/prestamos.sql es la planilla de la clase; trabajo/ronda.sql, una ronda nueva.'
