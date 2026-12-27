#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal y prueba el verificador con versiones
# correctas e incorrectas. No lo abras antes de terminar la práctica: probar.py tiene las respuestas.
set -euo pipefail
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B probar.py
