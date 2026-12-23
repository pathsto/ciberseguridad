#!/usr/bin/env bash
# Prueba trabajo/mover.py en bases temporales. No dice la respuesta: dice qué revisar.
set -euo pipefail
cd "$(dirname "$0")"
python3 -B taller.py revisar
