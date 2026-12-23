#!/usr/bin/env bash
# Prueba trabajo/pruebas.py y trabajo/copias.py. No dice la solución: dice qué revisar.
set -euo pipefail
cd "$(dirname "$0")"
python=${PYTHON:-}
if [[ -z $python ]]; then
    for uno in .venv/bin/python .venv/Scripts/python.exe; do
        if [[ -x $uno ]]; then python=$uno; break; fi
    done
fi
if [[ -z $python ]]; then
    echo 'No encuentro .venv: hacé primero la instalación de la parte 1.' >&2
    exit 1
fi
"$python" -B comprobar.py "$@"
