#!/usr/bin/env bash
# Para quien mantiene la clase: prueba el laboratorio con un usuario común, sin sudo, en una carpeta temporal.
# En el CI, además, corre los comandos publicados en un Debian 13 descartable, donde sí se monta.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
for guion in *.sh; do bash -n "$guion"; done
mkdir "$tmp/lab"
cp -R ./*.py ./*.sh ejemplo "$tmp/lab"
cp -R ../../clases/04-copiar-un-disco "$tmp/clase"
python3 probar.py local "$tmp/lab" "$tmp/clase"

# Montar pide root y dispositivos loop: por eso --privileged y /dev. Solo en una máquina de GitHub, que se descarta:
# GITHUB_ACTIONS sola no alcanza, porque también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: los cuatro montajes. Los hace el CI.'
    exit 0
fi
docker build -q -t lab-copiar-disco -f prueba-debian/Dockerfile prueba-debian > /dev/null
# El contenedor trabaja en su propia copia: no deja archivos de root en la carpeta temporal.
docker run --rm --privileged --network none -v /dev:/dev -v "$tmp:/origen:ro" -e PYTHONDONTWRITEBYTECODE=1 lab-copiar-disco \
    bash -c 'cp -R /origen /copia && python3 /copia/lab/probar.py montar /copia/lab /copia/clase'
echo 'Todo bien.'
