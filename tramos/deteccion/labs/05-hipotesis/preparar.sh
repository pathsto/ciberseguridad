#!/usr/bin/env bash
# Arma trabajo/, con los registros y tus fichas. Uso: bash preparar.sh [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ ! $numero =~ ^[0-9]{1,9}$ ]]; then
    echo "El número de ronda va con cifras, por ejemplo: bash preparar.sh 3" >&2
    exit 1
fi
if [[ -e $destino ]]; then
    echo "Ya existe $destino. Para empezar de nuevo, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
mkdir "$destino"
python3 -B armar.py "$destino" "$((10#$numero))"
cp fichas/h1.sql fichas/h2.sql fichas/h3.sql fichas/otra.sql "$destino/"
echo "$((10#$numero))" > "$destino/numero.txt"
echo "Listo: $destino/ tiene dos semanas de registros y cuatro fichas para completar. La otra semana es la ronda $((10#$numero))."
