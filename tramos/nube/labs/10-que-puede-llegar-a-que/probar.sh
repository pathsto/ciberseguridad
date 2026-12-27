#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal, con un usuario común.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
for guion in *.sh; do bash -n "$guion"; done
cp -R ./*.py ./*.sh ./*.md inicial solucion calafate astillero club "$tmp"
python3 probar.py "$tmp" ../../clases/10-que-puede-llegar-a-que
echo 'Todo bien.'
