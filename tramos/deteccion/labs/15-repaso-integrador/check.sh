#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [forma|regla]
set -euo pipefail
cd "$(dirname "$0")"
que=${1:-todo}
case $que in
    forma | regla | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con forma o regla" >&2
        exit 1
        ;;
esac
python3 -B revisar.py "$que"
