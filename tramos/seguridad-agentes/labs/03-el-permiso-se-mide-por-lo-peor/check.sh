#!/usr/bin/env sh
# Prueba tu explorador.py, peores.py, agente.py y decision.py. Uso: sh check.sh CARPETA
# En Windows, corré directamente: py comprobar.py CARPETA
exec "${PYTHON:-python3}" -B "$(dirname "$0")/comprobar.py" "$@"
