#!/usr/bin/env bash
# Arma trabajo/, con la hoja de respuestas, tu buscar.py y los tres modelos de la parte 5. Uso: bash preparar.sh [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ ! $numero =~ ^[0-9]{1,9}$ ]]; then
    echo "El número de ronda va con cifras, por ejemplo: bash preparar.sh 5" >&2
    exit 2
fi
if [[ -e $destino ]]; then
    echo "Ya hay una carpeta $destino con tu trabajo. Para empezar de nuevo, cambiale el nombre." >&2
    exit 2
fi
TRABAJO=$destino python3 -B verificar.py preparar "$((10#$numero))"
