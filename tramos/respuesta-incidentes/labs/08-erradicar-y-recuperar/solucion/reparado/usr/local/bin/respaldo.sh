#!/bin/sh
set -eu
dia=$(date -u +%d)
sqlite3 /srv/tienda/tienda.db ".backup /srv/copias/copia-$dia.db"
find /srv/copias -name 'copia-*.db' -mtime +7 -delete
