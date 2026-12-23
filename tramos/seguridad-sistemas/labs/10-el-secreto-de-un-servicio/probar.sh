#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el laboratorio con un usuario común, sin sudo.
# En el CI, además, hace la práctica entera en un Debian 13 descartable con systemd (evidencia.sh).
set -euo pipefail
cd "$(dirname "$0")"

for guion in *.sh; do bash -n "$guion"; done
if [[ $(id -u) != 0 ]]; then
    for orden in 'bash vivero.sh crear' 'python3 -B buscar.py' 'bash check.sh'; do
        # shellcheck disable=SC2086  # orden y argumentos
        if $orden > /dev/null 2>&1; then echo "$orden corrió sin root" >&2; exit 1; fi
    done
fi
python3 -B probar.py

# systemd necesita ser el proceso 1 y armar montajes: por eso --privileged. Solo en una máquina de GitHub, que se descarta:
# GITHUB_ACTIONS sola no alcanza, porque también vale true en un runner propio y en act.
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Sin probar acá: la práctica con systemd. La hace el CI.'
    exit 0
fi
docker build -q -t lab-secreto . > /dev/null
trap 'docker rm -f lab-secreto > /dev/null 2>&1 || true' EXIT
docker run -d --name lab-secreto --privileged --cgroupns=private --network none --user 0:0 \
    --sysctl net.ipv4.ip_unprivileged_port_start=1024 --tmpfs /run --tmpfs /run/lock \
    lab-secreto /lib/systemd/systemd > /dev/null
estado=
for _ in $(seq 60); do
    estado=$(docker exec lab-secreto systemctl is-system-running 2> /dev/null || true)
    [[ $estado != running && $estado != degraded ]] || break
    sleep 0.5
done
echo "systemd en el contenedor: ${estado:-no contestó}"
docker exec -e EQUIPO_DESCARTABLE=si lab-secreto bash evidencia.sh
