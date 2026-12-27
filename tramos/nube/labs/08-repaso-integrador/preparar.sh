#!/usr/bin/env bash
# Arma en trabajo/ el caso de la práctica. Uso: bash preparar.sh [ensayo|evaluacion] [en] [--numero N]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
python3 -B nube.py armar "$@"
