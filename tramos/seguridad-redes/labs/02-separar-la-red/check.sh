#!/usr/bin/env bash
# Revisa tu ronda y tu plan, o uno solo: bash check.sh ronda. En Windows: python alcance.py comprobar
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B alcance.py comprobar "$@"
