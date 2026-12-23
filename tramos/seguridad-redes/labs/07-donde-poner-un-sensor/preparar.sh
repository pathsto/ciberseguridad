#!/usr/bin/env bash
# Arma trabajo/, con lo que vas a completar y una ronda de eventos. Uso: bash preparar.sh [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ ! $numero =~ ^[0-9]{1,9}$ ]]; then
    echo "El número de ronda va con cifras, por ejemplo: bash preparar.sh 3" >&2
    exit 1
fi
if [[ -e $destino ]]; then
    echo "Ya hay una ronda en $destino. Para empezar otra, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
python3 -B revisar.py preparar "$((10#$numero))" "$destino"
