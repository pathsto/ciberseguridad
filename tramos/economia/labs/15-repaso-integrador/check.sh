#!/bin/sh
# Revisa trabajo/respuestas.txt.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/pedido.py" revisar
