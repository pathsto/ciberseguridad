#!/usr/bin/env bash
# Para quien mantiene la clase: hace las partes de PostgreSQL con la base que haya en trabajo/ y
# deja las salidas en la carpeta que le pases. De acá sale guardado/. No lo abras antes de resolver.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")/.."
destino=$1
mkdir -p "$destino"
# shellcheck disable=SC1091
. trabajo/entorno
umask 077

# ver <comando>: lo muestra, lo corre y muestra con qué código salió si no fue 0.
ver() {
    local codigo=0
    echo "\$ $1"
    bash -c "$1" 2>&1 || codigo=$?
    if [[ $codigo != 0 ]]; then echo "[salió con $codigo]"; fi
    echo
}

{
    ver 'psql -X -c "\du"'
    ver "psql -X -c \"SELECT datname, pg_get_userbyid(datdba) AS duenio FROM pg_database WHERE datname = 'sombrereria'\""
    ver 'psql -X -c "\dtv"'
    ver 'psql -X -c "\dp"'
} > "$destino/1-permisos.txt"

intentos() {
    local pendiente
    pendiente=$(psql -X -At -c "SELECT min(id) FROM encargos LEFT JOIN salidas ON encargo = id WHERE estado = 'pendiente' AND encargo IS NULL")
    ver 'bash intentar.sh agente "SELECT * FROM clientes_sin_telefono"'
    ver 'bash intentar.sh agente "SELECT telefono FROM clientes"'
    ver 'bash intentar.sh agente "SELECT codigo, quedan FROM fieltros"'
    ver "bash intentar.sh agente \"UPDATE fieltros SET quedan = 0\""
    ver "bash intentar.sh agente \"INSERT INTO encargos (cliente, fieltro, piezas) VALUES (2, 'F1', 1)\""
    ver "bash intentar.sh agente \"INSERT INTO encargos (cliente, fieltro, piezas, estado) VALUES (2, 'F1', 1, 'armado')\""
    ver "bash intentar.sh agente \"UPDATE encargos SET estado = 'armado' WHERE id = $pendiente\""
    ver 'bash intentar.sh informe "SELECT telefono FROM clientes"'
    ver 'bash intentar.sh informe "DELETE FROM salidas"'
    ver "bash intentar.sh mostrador \"UPDATE fieltros SET quedan = quedan - 1 WHERE codigo = 'F6'\""
    ver "bash intentar.sh mostrador \"DELETE FROM encargos WHERE id = $pendiente\""
}
intentos > "$destino/2-intentos.txt"

{
    ver 'createdb -T template0 ensayo'
    ver 'psql -X -q -v ON_ERROR_STOP=1 -1 -d ensayo < trabajo/copia.sql > /dev/null; echo "código: $?"'
    ver 'psql -X -d sombrereria -c "\dtv"'
    ver 'psql -X -d ensayo -c "\dtv"'
    for tabla in fieltros clientes encargos salidas; do
        ver "diff <(psql -X -At -d sombrereria -c 'SELECT * FROM $tabla ORDER BY 1' 2>&1) <(psql -X -At -d ensayo -c 'SELECT * FROM $tabla ORDER BY 1' 2>&1) && echo iguales"
    done
} > "$destino/3-copia.txt"

{
    ver 'psql -X -v ON_ERROR_STOP=1 -U duenio -f trabajo/reparar.sql'
    ver 'psql -X -v ON_ERROR_STOP=1 -U duenio -f trabajo/permisos.sql'
    ver 'python3 sombreros.py usar postgres'
    intentos
    ver 'pg_dump -d sombrereria > trabajo/copia-nueva.sql'
    ver 'createdb -T template0 ensayo2'
    ver 'psql -X -q -v ON_ERROR_STOP=1 -1 -d ensayo2 < trabajo/copia-nueva.sql > /dev/null; echo "código: $?"'
    ver 'psql -X -d ensayo2 -c "\dtv"'
    for tabla in fieltros clientes encargos salidas; do
        ver "diff <(psql -X -At -d sombrereria -c 'SELECT * FROM $tabla ORDER BY 1') <(psql -X -At -d ensayo2 -c 'SELECT * FROM $tabla ORDER BY 1') && echo iguales"
    done
    ver 'bash check.sh postgres'
} > "$destino/4-despues.txt"
