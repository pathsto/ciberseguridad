#!/usr/bin/env bash
# Crea trabajo/ con los dos archivos para completar. No pisa uno que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I revisar.py preparar
