#!/usr/bin/env bash
# Revisa lo que escribiste en trabajo/. Uso: bash check.sh [filas|contexto|afuera]
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
case ${1:-todo} in
    filas | contexto | afuera | todo) ;;
    *)
        echo "Uso: bash check.sh, solo o con filas, contexto o afuera" >&2
        exit 1
        ;;
esac
if [[ ! -d ${TRABAJO:-trabajo} ]]; then
    echo "No encuentro ${TRABAJO:-trabajo}/. Empezá con: bash preparar.sh" >&2
    exit 1
fi
python3 -B revisar.py "${1:-todo}"
