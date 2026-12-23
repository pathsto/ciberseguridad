#!/usr/bin/env bash
# Arma en trabajo/ una ronda nueva y la plantilla de reglas. No pisa una carpeta que ya exista.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I filtro.py preparar
