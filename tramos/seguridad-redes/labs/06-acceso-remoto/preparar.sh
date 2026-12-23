#!/usr/bin/env bash
# Arma trabajo/ con lo que vas a completar. No pisa una carpeta que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I tunel.py preparar
