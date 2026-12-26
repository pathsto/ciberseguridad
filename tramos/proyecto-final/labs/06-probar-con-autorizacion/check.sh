#!/bin/sh
# Uso, desde la carpeta de tu proyecto: sh check.sh percha etapa-6
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -B "$lab/comprobar.py" "${1:-percha}" "${2:-etapa-6}"
