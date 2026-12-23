#!/usr/bin/env bash
# Crea trabajo/ con ocho casos, tu hoja de respuestas y dos carpetas vacías.
# Uso: bash preparar.sh [NUMERO]. El mismo número arma siempre los mismos casos.
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ -e $destino/casos.txt ]]; then
    echo "Ya hay una ronda en $destino. Para empezar otra, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
command -v dpkg > /dev/null || { echo 'Falta dpkg: este laboratorio se hace en Debian.' >&2; exit 2; }
command -v python3 > /dev/null || { echo 'Falta python3: sudo apt install python3' >&2; exit 2; }
mkdir -p "$destino/indice" "$destino/programa"
python3 -B casos.py preparar "$numero" "$destino"

echo "Los casos están en $destino/casos.txt y tus respuestas van en $destino/respuestas.txt"
