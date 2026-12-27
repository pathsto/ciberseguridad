#!/usr/bin/env bash
# Arma trabajo/: los archivos recibidos, tu función, la hoja de respuestas y una ronda. Uso: bash preparar.sh [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ ! $numero =~ ^[0-9]{1,9}$ ]]; then
    echo "Va un número de ronda, o nada. Por ejemplo: bash preparar.sh 11" >&2
    exit 2
fi
if [[ -e $destino ]]; then
    echo "Ya hay una carpeta $destino con tu trabajo. Para empezar de nuevo, cambiale el nombre." >&2
    exit 2
fi
python3 -B verificar.py preparar "$((10#$numero))" "$destino"
