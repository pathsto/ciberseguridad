#!/usr/bin/env bash
# Revisa trabajo/respuestas.txt. Sale con 0 solo si están bien las ocho.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I red.py comprobar
