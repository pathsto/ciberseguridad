#!/usr/bin/env bash
# TEMPORAL: comprueba en el CI que red.sh ronda corta solo su captura. No queda en la entrega.
set -euo pipefail
cd "$(dirname "$0")"
[[ ${GITHUB_ACTIONS:-} == true ]] || { echo 'Solo en el CI.'; exit 0; }
# shellcheck disable=SC2016
docker run --rm --privileged -v "$PWD:/lab:ro" debian:trixie bash -c '
apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends tcpdump nftables iproute2 procps curl python3 sudo > /tmp/apt.txt 2>&1 || tail /tmp/apt.txt
useradd -m ana; echo "ana ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/ana; cp -r /lab /home/ana/lab; chown -R ana: /home/ana/lab
tcpdump -i lo -w /tmp/otra.pcap 2> /dev/null & otra=$!
sudo -u ana bash -c "cd /home/ana/lab && sudo bash red.sh armar && sudo bash red.sh probar && sudo bash red.sh ronda 3 taller0 && sudo bash red.sh ronda 4 serv0 && python3 leer.py captura trabajo/r3.pcap && python3 leer.py captura trabajo/r4.pcap; ls -l trabajo; sudo ip netns pids sr15-r1 | wc -l; sudo bash red.sh borrar"
kill -0 $otra && echo "la otra captura sigue abierta"; ip netns list'
