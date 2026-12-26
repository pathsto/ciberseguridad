#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal. Tiene respuestas.
set -euo pipefail
cd "$(dirname "$0")"
clase=$PWD/../../clases/15-repaso-integrador
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
partes=4
procesos=()
for parte in $(seq 0 $((partes - 1))); do   # cada parte trabaja en su propia copia
  mkdir "$tmp/$parte"
  cp -R inicial ./*.py check.sh preparar.sh README.md "$tmp/$parte"
  python3 -B probar.py "$tmp/$parte" "$clase" "$parte" "$partes" > "$tmp/$parte.txt" 2>&1 &
  procesos+=($!)
done
mal=0
for parte in $(seq 0 $((partes - 1))); do
  wait "${procesos[$parte]}" || mal=1
  cat "$tmp/$parte.txt"
done
[ "$mal" = 0 ] || { echo "Algo falló: está más arriba."; exit 1; }
echo "Todo bien."
