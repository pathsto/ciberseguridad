#!/usr/bin/env bash
# Compara trabajo/respuestas.txt con lo que pasa en otro reino, armado para eso. Tarda cerca de un minuto.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
[[ -f trabajo/respuestas.txt ]] || { echo 'Falta trabajo/respuestas.txt. La deja crear.sh.' >&2; exit 2; }
medidas=$(mktemp)
trap 'rm -f "$medidas"' EXIT
echo 'Armo otro reino, hago cada cambio y espero a que venzan los tickets. Tarda cerca de un minuto.'
bash medir.sh "$medidas" || { echo 'No pude medir. No es un problema de tu tabla: mirá «Si algo falla» en el README.' >&2; exit 2; }
python3 -B revisar.py trabajo/respuestas.txt "$medidas"
