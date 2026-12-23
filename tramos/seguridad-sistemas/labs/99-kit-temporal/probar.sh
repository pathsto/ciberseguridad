#!/usr/bin/env bash
# Temporal: arma en un Debian 13 descartable los equipos de los casos de la evaluación.
set -euo pipefail
cd "$(dirname "$0")"
bash -n evidencia.sh
if [[ ${GITHUB_ACTIONS:-} != true || ${RUNNER_ENVIRONMENT:-} != github-hosted ]] || ! command -v docker > /dev/null; then
    echo 'Solo corre en el CI.'; exit 0
fi
trap 'docker rm -f lab-kit > /dev/null 2>&1 || true' EXIT
docker build -q -t lab-kit . > /dev/null
docker run -d --name lab-kit --privileged --cgroupns=private --network none --user 0:0 \
    --tmpfs /run --tmpfs /run/lock lab-kit /lib/systemd/systemd > /dev/null
for _ in $(seq 60); do
    estado=$(docker exec lab-kit systemctl is-system-running 2> /dev/null || true)
    [[ $estado != running && $estado != degraded ]] || break
    sleep 0.5
done
docker exec -e EQUIPO_DESCARTABLE=si lab-kit bash evidencia.sh
