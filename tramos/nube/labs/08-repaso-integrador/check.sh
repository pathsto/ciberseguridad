#!/usr/bin/env bash
# Revisa lo que hay en trabajo/. Uso: bash check.sh programa | bash check.sh nube CASO. Sin nada: el programa y el caso practica.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ $# -gt 0 ]]; then
    python3 -B revisar.py "$@"
else
    python3 -B revisar.py programa
    python3 -B revisar.py nube practica
fi
