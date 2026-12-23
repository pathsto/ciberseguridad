#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [casos|regla|rotas]
set -euo pipefail
cd "$(dirname "$0")"
que=${1:-todo}
case $que in
    casos | regla | rotas | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con casos, regla o rotas" >&2
        exit 1
        ;;
esac
python3 -B revisar.py "$que"
