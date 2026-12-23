#!/usr/bin/env bash
# Comprueba los dos repartos de trabajo/.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
estado=0
for caso in escuela cooperativa; do
    echo "== $caso"
    python3 reparto.py "casos/$caso.txt" "trabajo/$caso.txt" || estado=1
done
exit "$estado"
