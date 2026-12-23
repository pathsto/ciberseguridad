#!/usr/bin/env bash
# Lo mismo que python3 check.py: prueba tu receptor.py con avisos nuevos.
set -euo pipefail
cd "$(dirname "$0")"
python3 -B check.py
