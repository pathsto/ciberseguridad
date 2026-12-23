#!/usr/bin/env bash
# Revisa tus tablas. No da la respuesta: dice qué mirar. Uso: bash check.sh [pedidos|metodos]
set -euo pipefail
cd "$(dirname "$0")"
python3 -B laboratorio.py revisar "$@"
