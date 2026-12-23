#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for guion in *.sh; do bash -n "$guion"; done
if [[ -f /evidencia/salida.txt ]]; then cat /evidencia/salida.txt; fi
