#!/usr/bin/env bash
# Para quien mantiene la clase: prueba el laboratorio y lo que publica clases/08-repaso-integrador, en una copia temporal.
# No lo abras antes de terminar: probar.py y casos.py tienen las respuestas.
set -euo pipefail
cd "$(dirname "$0")"
copia="$(mktemp -d)"
trap 'rm -rf "$copia"' EXIT
cp ./*.py ./*.txt check.sh "$copia/"
"${PYTHON:-python3}" -B probar.py "$copia" ../../clases/08-repaso-integrador "$PWD/guardado" "$@"
