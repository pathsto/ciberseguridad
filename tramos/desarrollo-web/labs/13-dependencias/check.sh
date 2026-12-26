#!/usr/bin/env bash
# Revisa tu tabla, tus dos listas de dependencias y tu commit. No da la respuesta: dice qué mirar.
set -euo pipefail
cd "$(dirname "$0")"
trabajo=${TRABAJO:-trabajo}
python=python3
for posible in "$trabajo/venv-3/bin/python" "$trabajo/venv-3/Scripts/python.exe"; do
    if [[ -x $posible ]]; then python=$posible; fi
done
"$python" -B laboratorio.py revisar "$@"
