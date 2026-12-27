#!/usr/bin/env sh
# Prueba tu programa y tu configuración. Uso: sh check.sh CARPETA [programa o sitio]
# En Windows, corré directamente: py comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
