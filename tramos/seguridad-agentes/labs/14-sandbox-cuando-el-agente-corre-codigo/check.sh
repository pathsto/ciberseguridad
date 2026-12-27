#!/usr/bin/env sh
# Revisa tu encierro.txt sin ejecutarlo. Uso: sh check.sh CARPETA
# En Windows, corré directamente: py comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
