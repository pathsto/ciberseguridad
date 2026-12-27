#!/usr/bin/env bash
# Revisa los avisos de trabajo/. Uso: bash check.sh [1|2|3|reparado]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B revisar.py "$@"
