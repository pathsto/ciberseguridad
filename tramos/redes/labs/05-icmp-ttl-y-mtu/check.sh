#!/usr/bin/env bash
# Revisa trabajo/respuestas.txt. Sale con 0 solo si están bien las siete.
set -euo pipefail
cd "$(dirname "$0")"
exec python3 -I avisos.py comprobar
