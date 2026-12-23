#!/usr/bin/env bash
# Arma una ronda al azar en trabajo/. No pisa una que ya esté.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I tcp.py preparar
