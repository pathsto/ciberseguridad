#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ -f /evidencia/salida.txt ]]; then cat /evidencia/salida.txt; fi
