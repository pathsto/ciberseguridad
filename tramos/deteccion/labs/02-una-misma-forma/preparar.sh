#!/usr/bin/env bash
# Crea trabajo/ con los programas y los datos de partida. No pisa lo que ya haya.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
[[ ! -e trabajo ]] || { echo 'trabajo/ ya existe: no la toco. Para empezar de cero, movela a otro lado.' >&2; exit 1; }
cp -R inicial trabajo
echo 'Listo: los archivos están en trabajo/.'
