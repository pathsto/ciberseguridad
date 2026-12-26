#!/bin/sh
# Mantenimiento: prueba el sorteo, el verificador y las cuentas publicadas en la clase.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/probar.py" "$lab"
