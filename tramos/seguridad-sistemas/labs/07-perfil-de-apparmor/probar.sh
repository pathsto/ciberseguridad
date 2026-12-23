#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el laboratorio con un usuario común, sin sudo.
# En el CI, además, hace la práctica entera en un Debian 13 descartable (evidencia.sh).
set -euo pipefail
cd "$(dirname "$0")"

for guion in *.sh; do bash -n "$guion"; done
if [[ $(id -u) != 0 ]]; then
    for orden in 'caso.sh crear' 'registro.sh' 'sonda.sh' 'check.sh'; do
        # shellcheck disable=SC2086  # orden y argumento
        if bash $orden > /dev/null 2>&1; then echo "$orden corrió sin root" >&2; exit 1; fi
    done
fi
python3 -B probar.py

# Cargar un perfil en el kernel pide privilegios de administración: por eso --privileged. Solo en una máquina de GitHub, que se descarta:
# GITHUB_ACTIONS sola no alcanza, porque también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: la práctica con AppArmor. La hace el CI.'
    exit 0
fi
docker build -q -t lab-apparmor . > /dev/null
docker run --rm --privileged --network none --user 0:0 -e EQUIPO_DESCARTABLE=si lab-apparmor bash evidencia.sh
