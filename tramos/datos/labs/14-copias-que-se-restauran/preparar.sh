#!/usr/bin/env bash
# Crea trabajo/ con las bases de SQLite.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 orquideas.py nueva
