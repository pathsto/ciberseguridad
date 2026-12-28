#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el laboratorio con un usuario común, sin sudo ni red. No lo abras antes de terminar.
set -euo pipefail
cd "$(dirname "$0")"
exec "${PYTHON:-python3}" -B probar.py
