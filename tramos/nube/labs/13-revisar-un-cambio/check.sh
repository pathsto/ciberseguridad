#!/usr/bin/env sh
# Prueba lo que hiciste. Uso: sh check.sh CARPETA [planes, reglas, pruebas o estado]
# En Windows, corré directamente: py comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
