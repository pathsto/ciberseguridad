#!/bin/sh
# Revisa tu taller.py, tu matriz.py y tu pruebas.py.
# Uso, con el entorno activado: sh check.sh CARPETA. En Windows: python comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
