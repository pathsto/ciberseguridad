#!/usr/bin/env sh
# Prueba tus defensas, tu batería y tus decisiones. Uso: sh check.sh CARPETA
# En Windows, corré directamente: py comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
