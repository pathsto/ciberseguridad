#!/usr/bin/env sh
# Prueba tus políticas y tus tablas. Uso: sh check.sh CARPETA [copias o asistente]
# En Windows, corré directamente: py comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
