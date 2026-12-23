#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica en una carpeta temporal, en los dos idiomas.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
clase=$PWD/../../clases/13-linea-de-tiempo
tmp=$(mktemp -d "${TMPDIR:-/tmp}/linea.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp -R datos taller.py revisar.py preparar.sh check.sh probar.py "$tmp/"
cd "$tmp"
export PYTHONDONTWRITEBYTECODE=1
bash preparar.sh
if bash preparar.sh > /dev/null 2>&1; then echo 'FALLA: pisó una carpeta con trabajo' >&2; exit 1; fi
rm -rf trabajo
python3 -B probar.py "$clase"
