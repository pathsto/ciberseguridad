#!/usr/bin/env bash
# Arma trabajo/ con la base de pasadas y la plantilla de respuestas. No pisa una que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I pasadas.py preparar
