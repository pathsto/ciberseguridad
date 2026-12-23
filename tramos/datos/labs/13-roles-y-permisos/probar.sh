#!/usr/bin/env bash
# Para quien mantiene la clase. Arma un PostgreSQL temporal con un usuario común, hace la
# práctica completa y lo borra. Escucha solo en esta máquina, en un puerto al azar.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
[[ "$(id -u)" != 0 ]] || { echo 'Corré esto con un usuario común: PostgreSQL no arranca con root.' >&2; exit 1; }
tmp=$(mktemp -d "${TMPDIR:-/tmp}/mapoteca.XXXXXXXX")
cerrar() {
    [[ ! -f $tmp/datos/postmaster.pid ]] || pg_ctl -D "$tmp/datos" -m immediate stop > /dev/null || true
    rm -rf "$tmp"
}
trap cerrar EXIT

bin=$(printf '%s\n' /usr/lib/postgresql/*/bin | sort -V | tail -n 1)
[[ -x $bin/initdb ]] || { echo 'No encuentro initdb: falta el servidor de PostgreSQL.' >&2; exit 1; }
export PATH="$bin:$PATH"

mkdir "$tmp/lab"
cp -R ./*.sql ./*.sh salidas mantenimiento "$tmp/lab/"
CLASE=$PWD/../../clases/13-roles-y-permisos
[[ ! -d $CLASE ]] || CLASE=$(cd "$CLASE" && pwd)
cd "$tmp/lab"

# En Docker se corre con un número de usuario que no figura en /etc/passwd, y PostgreSQL lo pide.
usuario=$(id -un 2> /dev/null) || {
    usuario=estudiante
    echo "$usuario:x:$(id -u):$(id -g)::$tmp:/bin/bash" > "$tmp/passwd"
    echo "$usuario:x:$(id -g):" > "$tmp/group"
    export NSS_WRAPPER_PASSWD=$tmp/passwd NSS_WRAPPER_GROUP=$tmp/group
    LD_PRELOAD=$(find /usr/lib -name libnss_wrapper.so | head -n 1)
    export LD_PRELOAD
}

postgres --version
initdb -D "$tmp/datos" -U postgres -E UTF8 --locale=C.UTF-8 > /dev/null
# Las mismas reglas de acceso que deja Debian. La primera agrega un mapa, para que esta
# cuenta entre como superusuario sin sudo.
echo "ci $usuario postgres" > "$tmp/datos/pg_ident.conf"
cat > "$tmp/datos/pg_hba.conf" <<'S'
local all postgres              peer map=ci
local all all                   peer
host  all all      127.0.0.1/32 scram-sha-256
host  all all      ::1/128      scram-sha-256
S
mkdir "$tmp/s"
arranco=no
for _ in 1 2 3 4 5; do
    PGPORT=$((20000 + RANDOM % 20000))
    if pg_ctl -D "$tmp/datos" -w -l "$tmp/servidor.log" -o "-p $PGPORT -k $tmp/s -c listen_addresses=localhost" start > /dev/null; then
        arranco=sí
        break
    fi
done
[[ $arranco == sí ]] || { cat "$tmp/servidor.log"; exit 1; }
# Hasta que entorno.sh diga otra cosa, psql va al socket, como en Debian.
export PGPORT PGHOST=$tmp/s

super() { env -u PGDATABASE PGHOST="$tmp/s" psql -X -U postgres "$@"; }
# shellcheck source=mantenimiento/recorrido.sh
source mantenimiento/recorrido.sh
recorrido
echo "Todo bien con PostgreSQL $(postgres --version | cut -d' ' -f3)."
