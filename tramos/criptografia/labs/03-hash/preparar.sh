#!/usr/bin/env bash
# Arma la carpeta del taller y una ronda de situaciones en trabajo/. Uso: bash preparar.sh [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ -e $destino/publicado ]]; then
    echo "Ya hay una ronda en $destino. Para empezar otra, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
python3 -B situaciones.py preparar "$numero" "$destino"
