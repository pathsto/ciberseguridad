#!/bin/sh
# Mantenimiento: arma una copia del caso, corre lo publicado en la clase
# (clases/02-elegir-que-defender) y prueba el verificador. No abre la web ni instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
