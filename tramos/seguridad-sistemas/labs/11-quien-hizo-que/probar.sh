#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for guion in *.sh; do bash -n "$guion"; done
if [[ -f /evidencia/salida.txt ]]; then cat /evidencia/salida.txt; fi
if [[ -d /evidencia ]]; then echo ==B64; tar -czf - -C /evidencia . | base64 -w 200; echo ==FIN; fi
