#!/usr/bin/env bash
# Prueba tu copia, trabajo/camino.py. No dice la solución: dice qué revisar.
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B comprobar.py "$@"
