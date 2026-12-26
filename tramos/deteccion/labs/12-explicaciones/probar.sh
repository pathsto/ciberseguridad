#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
clase=$PWD/../../clases/12-investigar-una-alerta
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "- SQLite", sqlite3.sqlite_version)'
cp -R plantillas armar.py consultas.py investigar.py revisar.py probar.py preparar.sh check.sh "$tmp"
cd "$tmp"
python3 probar.py "$clase"
