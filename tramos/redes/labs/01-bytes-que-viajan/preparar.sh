#!/usr/bin/env bash
# Arma una ronda nueva en trabajo/. Uso: preparar.sh [semilla]
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
exec python3 -I tramas.py nueva trabajo "$@"
