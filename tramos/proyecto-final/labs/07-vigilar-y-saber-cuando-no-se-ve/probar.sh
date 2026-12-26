#!/bin/sh
# Mantenimiento: arma la entrega de referencia con el código de la solución
# (clases/07-vigilar-y-saber-cuando-no-se-ve), corre lo publicado, prueba una regla en una copia de
# labs/01-conocer-la-organizacion con la web en 127.0.0.1 y prueba el verificador. No instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
