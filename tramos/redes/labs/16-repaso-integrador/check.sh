#!/usr/bin/env bash
# Compara trabajo/aeroclub.txt con la tabla de la práctica. Con «refugio», la red del ensayo.
# Dice qué fila no se cumple o por dónde pasa algo de más. No dice dónde está la falla.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I diagnostico.py comprobar "${1:-aeroclub}"
