#!/usr/bin/env bash
# Arma trabajo/ con la planilla de la revisión y una copia de las reglas. No pisa una carpeta que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I revisar.py preparar
