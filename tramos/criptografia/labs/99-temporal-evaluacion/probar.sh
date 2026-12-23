#!/usr/bin/env bash
# Temporal: corre los programas de los casos de evaluación. Se saca antes de la revisión.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/v"
"$tmp/v/bin/python" -m pip install -q --only-binary=:all: "cryptography>=48.0.1"
"$tmp/v/bin/python" -c 'import sys, cryptography; print(sys.version.split()[0], cryptography.__version__)'
cp -r es en correr.py "$tmp/"; cd "$tmp"
for i in es en; do v/bin/python correr.py $i $i b b2 a a2; done
