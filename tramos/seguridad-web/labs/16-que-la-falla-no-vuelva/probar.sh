#!/bin/sh
# Mantenimiento: instala Flask en un entorno temporal, corre lo publicado en la clase
# (clases/16-que-la-falla-no-vuelva) y prueba check.sh y fallas.py con versiones buenas y malas.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/entorno"
PATH="$tmp/entorno/bin:$PATH"
export PATH
python3 -m pip install --quiet --disable-pip-version-check -r "$lab/inicial/requirements.txt"
python3 -I "$lab/probar.py" "$lab" "$tmp"
