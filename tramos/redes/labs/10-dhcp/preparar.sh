#!/usr/bin/env bash
# Arma trabajo/ con una ronda nueva y la red de la parte 5. No pisa una que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I dhcp.py preparar
