#!/usr/bin/env bash
# Arma trabajo/: la ficha en blanco, la regla y la hoja de respuestas. Uso: bash preparar.sh [es|en]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
idioma=${1:-es}
if [[ ! $idioma =~ ^(es|en)$ ]]; then
    echo "Va el idioma de la ficha, es o en. Por ejemplo: bash preparar.sh es" >&2
    exit 2
fi
if [[ -e $destino ]]; then
    echo "Ya hay una carpeta $destino con tu trabajo. Para empezar de nuevo, cambiale el nombre." >&2
    exit 2
fi
mkdir -p "$destino"
cp "plantillas/ficha_$idioma.txt" "$destino/ficha.txt"
cp plantillas/regla.txt plantillas/respuestas.txt "$destino/"
echo "Listo: en $destino/ están ficha.txt, regla.txt y respuestas.txt."
