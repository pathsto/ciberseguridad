#!/usr/bin/env bash
# Para quien mantiene la clase: prueba el laboratorio con un usuario común, sin sudo, en una carpeta temporal.
# En el CI, además, corre las órdenes publicadas de Sleuth Kit y xxd en un Debian 13 y las compara con leer.py.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
uname -sm
python3 --version
for guion in *.sh; do bash -n "$guion"; done
mkdir "$tmp/lab"
cp -R ./*.py ./*.sh disquete.sha256 ejemplo solucion "$tmp/lab"
cp -R ../../clases/09-archivo-borrado "$tmp/clase"
python3 probar.py local "$tmp/lab" "$tmp/clase"

# Solo en una máquina de GitHub: GITHUB_ACTIONS sola no alcanza, porque también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: fls, istat e icat de Sleuth Kit. Los corre el CI.'
    exit 0
fi
docker build -q -t lab-archivo-borrado -f prueba-debian/Dockerfile prueba-debian > /dev/null
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$tmp:/prueba" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 lab-archivo-borrado \
    python3 /prueba/lab/probar.py sleuthkit /prueba/lab /prueba/clase
echo 'Todo bien.'
