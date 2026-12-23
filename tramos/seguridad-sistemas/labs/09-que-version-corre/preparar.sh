#!/usr/bin/env bash
# Crea trabajo/ con una copia del índice firmado, ocho casos y tu hoja de respuestas.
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

# El índice que apt ya descargó en esta máquina. Se copia: el original no se toca.
indice=${INDICE:-}
if [[ -z $indice ]]; then
    for archivo in /var/lib/apt/lists/*_dists_trixie_InRelease; do
        if [[ -r $archivo ]]; then indice=$archivo; break; fi
    done
fi
if [[ -n $indice ]]; then
    cp "$indice" "$destino/indice/InRelease"
    chmod u+w "$destino/indice/InRelease"
    echo "Copié $indice en $destino/indice/InRelease"
else
    echo 'No encontré el índice firmado de Debian 13 en /var/lib/apt/lists.'
    echo 'Si esta máquina es Debian 13, corré «sudo apt update» y copialo a mano, como dice el README.'
fi
echo "Los casos están en $destino/casos.txt y tus respuestas van en $destino/respuestas.txt"
