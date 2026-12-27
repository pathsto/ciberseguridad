#!/bin/sh
set -eu
dia=$(date -u +%d)
sqlite3 /datos/socios.db ".backup /datos/copias/copia-$dia.db"
find /datos/copias -name 'copia-*.db' -mtime +7 -delete
