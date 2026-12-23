#!/usr/bin/env bash
# Revisa trabajo/respuestas.txt y trabajo/plan.txt. Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I nombres.py comprobar
