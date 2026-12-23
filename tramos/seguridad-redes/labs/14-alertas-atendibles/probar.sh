#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal y prueba el verificador.
set -euo pipefail
cd "$(dirname "$0")"
lab=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version
cp -R datos plantillas mirar.py revisar.py preparar.sh check.sh probar.py "$tmp"
cd "$tmp"
python3 probar.py "$lab/../../clases/14-alertas-atendibles"
echo 'Todo bien.'
