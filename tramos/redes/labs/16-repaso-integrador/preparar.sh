#!/usr/bin/env bash
# Copia las redes para trabajar a trabajo/. No pisa las que ya estén.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I diagnostico.py preparar
