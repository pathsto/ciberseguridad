#!/usr/bin/env bash
# TEMPORAL: vuelve a pasar Suricata por hojalata/captura en el CI. No queda en la entrega.
set -euo pipefail
cd "$(dirname "$0")"
[[ ${GITHUB_ACTIONS:-} == true ]] || { echo 'Solo en el CI.'; exit 0; }
# shellcheck disable=SC2016
docker run --rm -v "$PWD:/lab:ro" debian:trixie bash -c '
apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends suricata nftables tcpdump python3 > /tmp/apt.txt 2>&1 || tail /tmp/apt.txt
dpkg-query -W suricata tcpdump nftables python3; useradd -m ana; mkdir /s; chown ana /s; cd /lab
su ana -c "suricata -r hojalata/captura -S hojalata/vigilancia.rules -k none -l /s; python3 -B leer.py eve /s/eve.json; python3 -B avisar.py hojalata/avisar.txt 7 hojalata/captura /s/eve.json /s/avisos.txt"
tar cz -C /s eve.json avisos.txt | base64 -w 120 | sed "s/^/@@/"'
