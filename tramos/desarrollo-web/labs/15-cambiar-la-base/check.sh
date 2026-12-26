#!/usr/bin/env bash
# Revisa tu migración y tu tabla de cuentas. No da la respuesta: dice qué mirar.
set -euo pipefail
cd "$(dirname "$0")"
python3 -B laboratorio.py revisar "$@"
