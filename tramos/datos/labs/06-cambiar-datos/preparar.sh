#!/usr/bin/env bash
# Arma las bases en trabajo/. No pisa una carpeta empezada.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
exec python3 -I titeres.py preparar
