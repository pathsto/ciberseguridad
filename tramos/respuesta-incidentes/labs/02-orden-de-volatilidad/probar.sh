#!/usr/bin/env bash
# Para quien mantiene la clase: prueba el laboratorio con un usuario común, sin sudo, en una carpeta temporal.
# En el CI, además, hace la práctica entera en un Debian 13 descartable con systemd, que sí vuelve a arrancar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'docker rm -f lab-volatilidad > /dev/null 2>&1 || true; rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
for guion in *.sh; do bash -n "$guion"; done
mkdir "$tmp/local" "$tmp/debian"
cp -R ./*.py ejemplo "$tmp/local"
cp ./*.py "$tmp/debian"
python3 probar.py local "$tmp/local" ../../clases/02-orden-de-volatilidad

# systemd necesita ser el proceso 1 y armar montajes: por eso --privileged. Solo en una máquina de GitHub, que se descarta:
# GITHUB_ACTIONS sola no alcanza, porque también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: la práctica en Debian 13, con reinicio. La hace el CI.'
    exit 0
fi
docker build -q -t lab-volatilidad -f prueba-debian/Dockerfile . > /dev/null
docker run -d --name lab-volatilidad --privileged --cgroupns=private --network none \
    --tmpfs /run --tmpfs /run/lock lab-volatilidad /lib/systemd/systemd > /dev/null
python3 probar.py debian "$tmp/debian" lab-volatilidad
echo 'Todo bien.'
