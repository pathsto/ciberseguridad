#!/bin/sh
# Mantenimiento: arma las páginas publicadas en la clase y prueba check.sh y el navegador con ellas.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/probar.py" "$lab"
