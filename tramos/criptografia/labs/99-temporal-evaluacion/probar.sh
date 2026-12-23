#!/usr/bin/env bash
# Temporal: corre los programas de los casos de evaluación. Se saca antes de la revisión.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
python3 -m venv "$tmp/v"
"$tmp/v/bin/python" -m pip install -q --only-binary=:all: "cryptography>=48.0.1"
"$tmp/v/bin/python" -c 'import sys, cryptography; print(sys.version.split()[0], cryptography.__version__)'
cp -r es en p1 p2 correr.py "$tmp/"; cd "$tmp"
for i in es en; do v/bin/python correr.py $i $i b b2 a a2; done
(cd p1; echo "=== p1"; ../v/bin/python table.py); (cd p2; echo "=== p2"; ../v/bin/python tabla.py)
