#!/usr/bin/env bash
# Revisa tu tabla y tus reglas. En Windows, corré directamente: python check.py
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B check.py "$@"
