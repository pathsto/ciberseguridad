#!/bin/sh
# Uso: sh check.sh [carpeta con servidor_3.py y cliente_3.py]. Por omisión, trabajo/.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/comprobar.py" "${1:-$lab/trabajo}"
