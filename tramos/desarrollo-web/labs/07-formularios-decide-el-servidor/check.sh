#!/usr/bin/env bash
# Revisa tus reglas, tu ruta, tu programa y tu tabla. No da la respuesta: dice qué mirar.
set -euo pipefail
cd "$(dirname "$0")"
trabajo=${TRABAJO:-trabajo}
python=python3
for posible in "$trabajo/.venv/bin/python" "$trabajo/.venv/Scripts/python.exe"; do
    if [[ -x $posible ]]; then python=$posible; fi
done
"$python" -B laboratorio.py revisar "$@"
