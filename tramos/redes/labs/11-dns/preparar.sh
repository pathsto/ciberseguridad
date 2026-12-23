#!/usr/bin/env bash
# Arma una ronda nueva en trabajo/. No pisa una que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I nombres.py preparar
