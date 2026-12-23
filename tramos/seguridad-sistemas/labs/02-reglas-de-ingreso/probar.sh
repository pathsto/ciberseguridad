#!/usr/bin/env bash
# Para quien mantiene la clase. No hace falta sudo y no toca /etc. No lo abras antes de terminar la práctica.
# La corrida con pamtester, una cuenta y contraseñas de verdad está en en-debian.sh, que corre al armar la imagen.
set -euo pipefail
cd "$(dirname "$0")"
python3 -B probar.py
