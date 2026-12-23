#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sudo apt-get update -qq
sudo apt-get install -y -qq nftables tcpdump curl ethtool wireguard-tools > /dev/null
nft --version; tcpdump --version 2>&1 | head -1
docker build -q -t suri -f Dockerfile.suricata . 
docker run --rm suri suricata -V
sudo python3 red.py
