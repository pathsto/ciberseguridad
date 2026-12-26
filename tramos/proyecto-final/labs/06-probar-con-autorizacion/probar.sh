#!/bin/sh
# Mantenimiento: arma un proyecto con las soluciones publicadas, aplica lo que publica
# clases/06-probar-con-autorizacion, abre la web en 127.0.0.1, compara las salidas y prueba el
# verificador. No instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
