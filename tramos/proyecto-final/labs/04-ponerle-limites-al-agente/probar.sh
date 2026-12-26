#!/bin/sh
# Mantenimiento: arma la versión con límites con el código de la solución
# (clases/04-ponerle-limites-al-agente) sobre una copia de labs/01-conocer-la-organizacion, corre lo
# publicado, abre la web en 127.0.0.1 y prueba el verificador. No instala nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B "$lab/probar.py" "$tmp"
