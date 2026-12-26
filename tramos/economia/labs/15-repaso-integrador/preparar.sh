#!/bin/sh
# Sortea los tres datos. Uso: sh preparar.sh [número del sorteo]
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
exec python3 -I "$lab/pedido.py" sortear "$@"
