#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el laboratorio con un usuario común, sin sudo.
# En el CI, además, hace la práctica entera en un Debian 13 descartable con systemd (evidencia.sh).
set -euo pipefail
cd "$(dirname "$0")"

for guion in *.sh; do bash -n "$guion"; done
if [[ $(id -u) != 0 ]]; then
    for orden in 'bash taller.sh crear' 'bash check.sh equipo' 'python3 -B cambiar.py'; do
        # shellcheck disable=SC2086  # orden y argumento
        if $orden > /dev/null 2>&1; then echo "$orden corrió sin root" >&2; exit 1; fi
    done
fi
if [[ -f probar.py && -f ../../clases/15-volver-a-comprobar/solucion-practica.md ]]; then
    python3 -B probar.py
else
    echo 'Sin probar acá: la solución está en la carpeta de la clase, que no entra en la imagen.'
fi

# systemd necesita ser el proceso 1 y armar montajes: por eso --privileged. Solo en una máquina de GitHub, que se descarta:
# GITHUB_ACTIONS sola no alcanza, porque también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: la práctica con systemd. La hace el CI.'
    exit 0
fi
tmp=$(mktemp -d)
trap 'docker rm -f lab-systemd > /dev/null 2>&1 || true; rm -rf "$tmp"' EXIT
python3 -B armar.py "$tmp/resuelto"
chmod -R a+rX "$tmp"
docker build -q -t lab-systemd . > /dev/null
docker run -d --name lab-systemd --privileged --cgroupns=private --network none --user 0:0 \
    --tmpfs /run --tmpfs /run/lock lab-systemd /lib/systemd/systemd > /dev/null
estado=
for _ in $(seq 60); do
    estado=$(docker exec lab-systemd systemctl is-system-running 2> /dev/null || true)
    [[ $estado != running && $estado != degraded ]] || break
    sleep 0.5
done
echo "systemd en el contenedor: ${estado:-no contestó}"
docker cp -q "$tmp/resuelto" lab-systemd:/laboratorio/resuelto
docker exec -e EQUIPO_DESCARTABLE=si lab-systemd bash evidencia.sh
