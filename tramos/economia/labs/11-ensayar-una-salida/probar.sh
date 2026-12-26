#!/usr/bin/env bash
# Mantenimiento: corre la práctica en una carpeta temporal y prueba el verificador.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
exec python3 -I -B probar.py
