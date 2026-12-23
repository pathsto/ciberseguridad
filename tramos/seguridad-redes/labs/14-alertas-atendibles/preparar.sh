#!/usr/bin/env bash
# Crea trabajo/, donde vas a escribir. Uso: bash preparar.sh [en]
set -euo pipefail
cd "$(dirname "$0")"
destino=${TRABAJO:-trabajo}
case "${1:-es}" in
    es) sufijo= ;;
    en) sufijo=.en ;;
    *) echo "Uso: bash preparar.sh, o bash preparar.sh en" >&2; exit 1 ;;
esac
if [[ -e $destino ]]; then
    echo "Ya existe $destino. Para empezar de nuevo, cambiale el nombre a esa carpeta." >&2
    exit 1
fi
mkdir -p "$destino"
cp "plantillas/respuestas$sufijo.txt" "$destino/respuestas.txt"
cp "plantillas/ficha$sufijo.txt" "$destino/ficha-1.txt"
cp "plantillas/ficha$sufijo.txt" "$destino/ficha-2.txt"
echo "Listo: $destino/ tiene respuestas.txt, ficha-1.txt y ficha-2.txt"
