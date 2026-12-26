#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
clase=$PWD/../../clases/10-cola-de-casos
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
mkdir "$tmp/lab"
cp -R datos inicial ./*.py check.sh preparar.sh "$tmp/lab"
python3 -B probar.py "$tmp/lab" "$clase"
