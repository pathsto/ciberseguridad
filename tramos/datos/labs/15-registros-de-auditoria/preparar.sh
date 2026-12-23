#!/usr/bin/env bash
# Crea trabajo/ con una base propia, los tres roles y la tabla arboles.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
bash base.sh armar
