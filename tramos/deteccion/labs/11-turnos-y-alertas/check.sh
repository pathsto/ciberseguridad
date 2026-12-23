#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [mano|turnos|limite|decisiones]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
case ${1:-todo} in
    mano | turnos | limite | decisiones | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con mano, turnos, limite o decisiones" >&2
        exit 1
        ;;
esac
if [[ ! -d ${TRABAJO:-trabajo} ]]; then
    echo "No encuentro ${TRABAJO:-trabajo}/. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "${1:-todo}"
