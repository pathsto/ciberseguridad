#!/usr/bin/env bash
# Crea trabajo/ con las tablas y las filas para completar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ -e trabajo || -L trabajo ]]; then
    # Una carpeta vacía se puede usar; una con archivos, no.
    if [[ -L trabajo || ! -d trabajo ]] || ! contenido=$(ls -A trabajo) || [[ -n $contenido ]]; then
        echo 'Ya hay algo en trabajo. Guardalo en otro lugar antes de empezar de nuevo.' >&2
        exit 1
    fi
fi
mkdir -p trabajo
cp reglas-inicio.sql trabajo/reglas.sql
cp filas-inicio.sql trabajo/filas.sql
echo 'Listo: escribí tus restricciones en trabajo/reglas.sql y tus filas en trabajo/filas.sql.'
