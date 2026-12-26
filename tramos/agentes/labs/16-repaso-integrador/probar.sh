#!/bin/sh
# Mantenimiento: recorre la práctica con lo que publica la clase y prueba check.sh.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/probar.py" "$lab"
