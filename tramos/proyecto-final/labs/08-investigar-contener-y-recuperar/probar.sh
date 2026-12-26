#!/bin/sh
# Mantenimiento: arma casos con varios números, corre lo publicado en la clase
# (clases/08-investigar-contener-y-recuperar), abre la web en 127.0.0.1 y prueba el verificador.
# No instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
