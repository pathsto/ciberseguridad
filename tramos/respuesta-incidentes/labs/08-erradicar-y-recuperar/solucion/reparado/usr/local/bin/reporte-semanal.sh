#!/bin/sh
set -eu
sqlite3 /srv/tienda/tienda.db 'SELECT count(*) FROM ventas' > /srv/tienda/reporte.txt
