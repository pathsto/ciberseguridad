#!/bin/sh
# Mantenimiento: prueba el script publicado en la clase con check.sh y con navegadores.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/probar.py" "$lab"
