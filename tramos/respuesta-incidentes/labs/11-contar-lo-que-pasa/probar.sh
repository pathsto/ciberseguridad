#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
cp -R ./*.py ./*.sh textos solucion "$tmp"
python3 probar.py "$tmp" ../../clases/11-contar-lo-que-pasa
echo 'Todo bien.'
