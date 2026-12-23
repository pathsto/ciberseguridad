#!/usr/bin/env bash
# TEMPORAL: ver ensayo.sh.
set -euo pipefail
cd "$(dirname "$0")"
[[ ${GITHUB_ACTIONS:-} == true && ${RUNNER_ENVIRONMENT:-} == github-hosted ]] || { echo 'Solo en el CI.'; exit 0; }
docker run --rm --privileged -v "$PWD:/lab:ro" debian:trixie bash /lab/ensayo.sh
