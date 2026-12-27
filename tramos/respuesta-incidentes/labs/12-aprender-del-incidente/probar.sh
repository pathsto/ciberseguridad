#!/usr/bin/env bash
# Para quien mantiene la clase: prueba el laboratorio con un usuario común, sin sudo, en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
for guion in *.sh; do bash -n "$guion"; done
mkdir "$tmp/lab"
cp -R ./*.py ./*.sh textos solucion "$tmp/lab"
cp -R ../../clases/12-aprender-del-incidente "$tmp/clase"
python3 probar.py "$tmp/lab" "$tmp/clase"
echo 'Todo bien.'
