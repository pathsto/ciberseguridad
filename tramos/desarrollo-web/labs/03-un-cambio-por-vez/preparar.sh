#!/usr/bin/env bash
# Crea los repositorios de la práctica en trabajo/. No pisa una carpeta empezada.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
exec python3 -I cambios.py preparar
