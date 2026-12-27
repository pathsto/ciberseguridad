#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal, con un usuario común.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "con SQLite", sqlite3.sqlite_version)'
for guion in *.sh; do bash -n "$guion"; done
# Tres partes que no dependen entre sí, a la vez y cada una en su copia.
declare -A procesos
for parte in publicado validas rechazos; do
    mkdir "$tmp/$parte"
    cp -R ./*.py ./*.sh solucion "$tmp/$parte"
    python3 probar.py "$tmp/$parte" ../../clases/07-lo-que-hizo-un-agente "$parte" > "$tmp/$parte.txt" 2>&1 &
    procesos[$parte]=$!
done
mal=0
for parte in publicado validas rechazos; do
    wait "${procesos[$parte]}" || mal=1
    cat "$tmp/$parte.txt"
done
[[ $mal == 0 ]] || { echo 'Alguna parte falló.'; exit 1; }
echo 'Todo bien.'
