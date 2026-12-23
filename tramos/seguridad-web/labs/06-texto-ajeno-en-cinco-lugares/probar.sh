#!/bin/sh
# Mantenimiento: instala Flask en un entorno temporal, corre lo publicado en la clase
# (clases/06-texto-ajeno-en-la-pagina), mira las páginas en Chrome y Firefox si están, y
# prueba check.sh con versiones buenas y malas.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/entorno"
PATH="$tmp/entorno/bin:$PATH"
export PATH
python3 -m pip install --quiet --disable-pip-version-check -r "$lab/inicial/requirements.txt"
PYTHONDONTWRITEBYTECODE=1 python3 "$lab/probar.py" "$lab" "$tmp"
