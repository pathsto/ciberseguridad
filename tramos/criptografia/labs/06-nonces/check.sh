#!/usr/bin/env bash
# Prueba tu copia, trabajo/recuperar.py. No dice la solución: dice qué revisar.
# No necesita la biblioteca: alcanza con Python.
set -euo pipefail
cd "$(dirname "$0")"
python=${PYTHON:-}
if [[ -z $python ]]; then
    for uno in .venv/bin/python .venv/Scripts/python.exe python3 python; do
        if command -v "$uno" > /dev/null; then python=$uno; break; fi
    done
fi
if [[ -z $python ]]; then
    echo 'No encuentro Python.' >&2
    exit 1
fi
"$python" -B comprobar.py "$@"
