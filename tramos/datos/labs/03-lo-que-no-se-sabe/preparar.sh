#!/usr/bin/env bash
# Deja en trabajo/ las tres bases y los archivos de las consultas. No pisa una carpeta que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I comprobar.py preparar
