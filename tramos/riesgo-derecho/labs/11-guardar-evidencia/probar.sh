#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica en una carpeta temporal, en los dos idiomas.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
clase=$PWD/../../clases/11-guardar-evidencia
tmp=$(mktemp -d "${TMPDIR:-/tmp}/evidencia.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp -R entregado plantillas comprobar.py check.sh "$tmp/"
PYTHONDONTWRITEBYTECODE=1 python3 -B probar.py "$clase" "$tmp"
