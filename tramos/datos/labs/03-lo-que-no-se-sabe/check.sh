#!/usr/bin/env bash
# Revisa las consultas de trabajo/: todas, o las de una parte (tres, revisar, sin-aprobar).
# Dice qué no se cumple, no cómo se arregla. Sale con 0 solo si está todo bien.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I comprobar.py "${1:-todo}"
