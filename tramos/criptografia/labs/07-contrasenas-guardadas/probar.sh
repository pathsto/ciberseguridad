#!/bin/sh
# Mantenimiento: corre los programas publicados en la clase y prueba comprobar.py con ellos.
# Instala cryptography en un entorno temporal. Con PYTHON=/ruta/a/python usa ese, sin instalar nada.
set -eu
lab=$(cd "$(dirname "$0")" && pwd)
if [ -z "${PYTHON:-}" ]; then
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    python3 -m venv "$tmp/entorno"
    PYTHON=$tmp/entorno/bin/python
    "$PYTHON" -m pip install --disable-pip-version-check --only-binary=:all: "cryptography>=48.0.1"
fi
"$PYTHON" -B "$lab/probar.py" "$lab"
