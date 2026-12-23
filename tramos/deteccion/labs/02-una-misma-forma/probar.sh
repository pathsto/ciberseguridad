#!/usr/bin/env bash
# Mantenimiento: resuelve la práctica con la solución publicada y prueba el verificador.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
exec python3 -I -B probar.py
