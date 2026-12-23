#!/bin/sh
# Uso: sh check.sh [carpeta con lenta.py y cuentas.py]. Por defecto, la carpeta actual.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec "${PYTHON:-python3}" -B "$lab/comprobar.py" "${1:-.}"
