#!/usr/bin/env bash
# Crea trabajo/, donde vas a escribir, con seis casos distintos cada vez. Uso: bash preparar.sh [NÚMERO DE RONDA]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
ronda=${1:-$((RANDOM % 900 + 100))}
[[ $ronda =~ ^[0-9]{1,6}$ ]] || { echo 'Uso: bash preparar.sh, o bash preparar.sh 5' >&2; exit 1; }
ronda=$((10#$ronda))
if [[ -e $destino/respuestas.txt ]]; then
    echo "Ya hay respuestas en $destino. Para empezar de nuevo, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
mkdir -p "$destino/arreglo"
cp calesitas/filtro.nft calesitas/sensor.txt calesitas/avisar.txt "$destino/arreglo"
echo "$ronda" > "$destino/numero.txt"
python3 -B ronda.py "$ronda" > "$destino/casos.txt"
cp plantillas/respuestas.txt "$destino/respuestas.txt"
echo "Listo: $destino/ tiene respuestas.txt, arreglo/ y casos.txt (ronda $ronda)"
