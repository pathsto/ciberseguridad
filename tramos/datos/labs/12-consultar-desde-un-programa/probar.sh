#!/bin/sh
# Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/probar.py" "$lab"
