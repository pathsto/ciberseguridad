#!/usr/bin/env bash
# Crea trabajo/, con la semana de la clase y otra semana. Uso: bash preparar.sh [ronda]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
ronda=${1:-$((RANDOM % 900 + 100))}
if [[ ! $ronda =~ ^[0-9]{1,6}$ ]]; then
    echo "La ronda es un número, por ejemplo: bash preparar.sh 3" >&2
    exit 1
fi
if [[ -e $destino ]]; then
    echo "Ya hay una ronda en $destino/. Para empezar otra, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
mkdir "$destino"
python3 -B semana.py "$destino/semana.db"
python3 -B semana.py "$destino/otra.db" "$((10#$ronda))"
cp consultas/huecos.sql "$destino/huecos.sql"
cp plantilla.txt "$destino/respuestas.txt"
cp plantilla.txt "$destino/otra.txt"
echo "$((10#$ronda))" > "$destino/numero.txt"
echo "Listo: $destino/, ronda $((10#$ronda))."
