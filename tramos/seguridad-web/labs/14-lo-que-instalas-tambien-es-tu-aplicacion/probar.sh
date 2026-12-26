#!/bin/sh
# Mantenimiento: corre lo publicado en la clase (clases/14-lo-que-instalas-tambien-es-tu-aplicacion)
# y prueba check.sh con versiones buenas y malas. No necesita conexión.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -I "$lab/probar.py" "$lab" "$tmp"
