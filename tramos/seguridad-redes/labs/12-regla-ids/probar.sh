#!/usr/bin/env bash
# TEMPORAL: ensayo único con el Suricata de Debian 13. Se reemplaza en el próximo commit.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d); cp -R . "$tmp/lab"; chmod -R a+rwX "$tmp"
docker run --rm -v "$tmp/lab:/lab" debian:trixie bash /lab/ensayo.sh
