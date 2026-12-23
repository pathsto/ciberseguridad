#!/usr/bin/env bash
# Crea trabajo/ con los dos archivos para tus correcciones. No enciende nada.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ -e trabajo/1-condicion.sql || -e trabajo/2-bloqueo.sql ]]; then
    echo 'Ya hay correcciones en trabajo/. Guardalas en otro lugar antes de empezar de nuevo.' >&2
    exit 2
fi
mkdir -p trabajo
echo '-- Un solo UPDATE: descuenta un equipo 1 si queda alguno.' > trabajo/1-condicion.sql
echo '-- Un solo SELECT: lee disponibles del equipo 1 y reserva la fila.' > trabajo/2-bloqueo.sql
echo 'Listo: trabajo/1-condicion.sql y trabajo/2-bloqueo.sql.'
