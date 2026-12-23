#!/usr/bin/env bash
# Prueba los programas de esta carpeta, o los de la carpeta que se indique.
set -euo pipefail
lab=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
destino=$(cd "${1:-$lab}" && pwd)
[[ "$destino" == "$lab" ]] || cp "$lab/revisar.py" "$destino/revisar.py"
cd "$destino"
exec python3 revisar.py
