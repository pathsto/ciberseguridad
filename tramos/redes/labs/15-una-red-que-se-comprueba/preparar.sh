#!/usr/bin/env bash
# Deja en trabajo/ las plantillas de la tabla y de las reglas. No pisa una carpeta que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I red.py preparar
