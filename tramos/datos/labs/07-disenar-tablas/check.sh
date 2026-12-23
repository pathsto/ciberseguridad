#!/usr/bin/env bash
# Revisa trabajo/partir-club.sql o trabajo/partir-ventas.sql.
# Uso: check.sh [club|ventas]. Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I revisar.py comprobar "${1:-club}"
