#!/usr/bin/env bash
# Prueba tus dos correcciones con dos sesiones de verdad, en una base aparte.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
exec python3 sesiones.py comprobar
