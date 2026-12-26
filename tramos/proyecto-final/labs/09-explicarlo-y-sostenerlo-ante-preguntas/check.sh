#!/bin/sh
# Uso, desde la carpeta de tu proyecto: sh check.sh etapa-9 [informe]
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -B "$lab/comprobar.py" "${1:-etapa-9}" ${2:+"$2"}
