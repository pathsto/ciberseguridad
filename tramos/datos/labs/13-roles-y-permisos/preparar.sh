#!/usr/bin/env bash
# Prepara trabajo/ con una contraseña nueva para cada rol. No toca PostgreSQL.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
if [[ -n $(ls -A trabajo 2> /dev/null) ]]; then
    echo 'Ya existe trabajo/. Para empezar de nuevo, movela a otro lugar.' >&2
    exit 1
fi
umask 077
mkdir -p trabajo

{
    echo '-- Se corre una sola vez, como superusuario.'
    echo 'BEGIN;'
} > trabajo/roles.sql
for rol in propietario aplicacion lectura agente; do
    clave=$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')
    echo "CREATE ROLE $rol LOGIN PASSWORD '$clave';" >> trabajo/roles.sql
    echo "localhost:*:mapoteca:$rol:$clave" >> trabajo/claves
done
cat >> trabajo/roles.sql <<'S'
COMMIT;
CREATE DATABASE mapoteca OWNER propietario;
-- PostgreSQL le deja a cualquier rol entrar a una base nueva y crear tablas
-- temporales. Acá se saca eso y se deja entrar solo a los de la mapoteca.
REVOKE ALL ON DATABASE mapoteca FROM PUBLIC;
GRANT CONNECT ON DATABASE mapoteca TO aplicacion, lectura, agente;
S

cat > trabajo/entorno.sh <<S
# Con esto, psql sabe a dónde ir y de dónde sacar la contraseña.
export PGHOST=localhost
export PGDATABASE=mapoteca
export PGPASSFILE=$(printf '%q' "$PWD/trabajo/claves")
S

cat > trabajo/permisos.sql <<'S'
-- Se corre como «propietario», las veces que haga falta.
-- GRANT suma y no saca: por eso, antes de dar, se borra lo anterior.
SET client_min_messages = warning;
DROP VIEW IF EXISTS socios_sin_telefono;
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM PUBLIC, aplicacion, lectura, agente;

-- 1. La vista socios_sin_telefono, con dos columnas: numero y nombre.

-- 2. Los permisos de tu tabla, y ninguno más.

S
echo 'Listo: trabajo/ tiene roles.sql, claves, entorno.sh y permisos.sql.'
