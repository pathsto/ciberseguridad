#!/bin/sh
# Uso: sh check.sh [carpeta con contexto.py]. Por defecto, la carpeta actual.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/comprobar.py" "${1:-.}"
