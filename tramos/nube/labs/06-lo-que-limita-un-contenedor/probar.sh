#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el laboratorio con un usuario común, sin sudo ni red. No lo abras antes de terminar.
# En el CI, además, corre con Docker los comandos que muestra la clase (evidencia.sh).
set -euo pipefail
cd "$(dirname "$0")"

"${PYTHON:-python3}" -B probar.py

# GITHUB_ACTIONS sola no alcanza: también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: los comandos con Docker. Los corre el CI.'
    exit 0
fi
bash evidencia.sh
