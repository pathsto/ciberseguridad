#!/usr/bin/env bash
# Revisa tu trabajo. Uso: bash check.sh [firma|versiones|proceso]. Sin nada, revisa las tres partes.
# Sale con 0 si está bien, con 1 si hay algo para revisar y con 2 si no pudo comprobarlo.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -B comprobar.py "$@"
