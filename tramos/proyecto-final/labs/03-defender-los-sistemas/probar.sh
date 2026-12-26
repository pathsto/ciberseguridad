#!/bin/sh
# Mantenimiento: arma copias, abre la web en 127.0.0.1, corre lo publicado en la clase
# (clases/03-defender-los-sistemas) y prueba el verificador. No instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
