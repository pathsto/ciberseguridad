#!/usr/bin/env bash
# Arma una ronda nueva y una copia de la inmobiliaria en trabajo/. No pisa una que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I red6.py preparar
