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
# Cuatro partes que no comparten nada, cada una en su copia: van a la vez.
partes=()
for parte in publicado programas arreglos tablas; do
    mkdir "$tmp/$parte"
    cp -R ./*.py ./*.sh inicial solucion red teatro radio "$tmp/$parte"
    python3 probar.py "$tmp/$parte" ../../clases/05-almacenamiento-expuesto "$parte" & partes+=($!)
done
bien=1
for parte in "${partes[@]}"; do wait "$parte" || bien=0; done
[[ $bien = 1 ]]
echo 'Todo bien.'
