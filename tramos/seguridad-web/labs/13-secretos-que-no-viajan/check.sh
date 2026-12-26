#!/bin/sh
# Uso: sh check.sh [tu carpeta]. Por defecto, la carpeta actual. Con el entorno virtual activado.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/comprobar.py" "${1:-.}"
