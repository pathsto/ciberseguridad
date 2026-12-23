#!/usr/bin/env bash
# Compara trabajo/respuestas.txt con las medidas que salen de los bytes.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
exec python3 -I tramas.py revisar trabajo
