#!/usr/bin/env bash
# Comprueba las cuatro consultas de trabajo/.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
exec python3 comprobar.py
