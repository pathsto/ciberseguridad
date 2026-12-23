#!/usr/bin/env bash
# Lo mismo que python3 comprobar.py.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
exec python3 comprobar.py
