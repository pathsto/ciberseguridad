#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal, con un usuario común.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
python3 -c 'import sqlite3; print("SQLite", sqlite3.sqlite_version)'
for guion in *.sh; do bash -n "$guion"; done
cp -R ./*.py ./*.sh textos solucion "$tmp"
python3 probar.py "$tmp" ../../clases/13-de-punta-a-punta
echo 'Todo bien.'
