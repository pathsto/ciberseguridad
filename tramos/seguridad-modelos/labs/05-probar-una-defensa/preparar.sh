#!/usr/bin/env bash
# Arma trabajo/: tu copia del filtro, la hoja de respuestas, la de tus textos y una ronda. Uso: bash preparar.sh [es|en] [NUMERO]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
idioma=es
if [[ ${1:-} =~ ^(es|en)$ ]]; then
    idioma=$1
    shift
fi
numero=${1:-$(od -An -N2 -tu2 /dev/urandom | tr -d ' ')}
if [[ ! $numero =~ ^[0-9]{1,9}$ ]]; then
    echo "Va el idioma, es o en, y si querés un número de ronda. Por ejemplo: bash preparar.sh es 4" >&2
    exit 2
fi
if [[ -e $destino ]]; then
    echo "Ya hay una carpeta $destino con tu trabajo. Para empezar de nuevo, cambiale el nombre." >&2
    exit 2
fi
python3 -B verificar.py preparar "$idioma" "$((10#$numero))" "$destino"
