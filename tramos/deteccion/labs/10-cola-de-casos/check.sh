#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [mano|casos|cola]
set -euo pipefail
cd "$(dirname "$0")"
que=${1:-todo}
case $que in
    mano | casos | cola | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con mano, casos o cola" >&2
        exit 1
        ;;
esac
python3 -B revisar.py "$que"
