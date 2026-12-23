#!/usr/bin/env bash
# Un servidor de PostgreSQL de práctica, dentro de trabajo/ y con tu cuenta común.
# No abre ningún puerto: solo se llega a él por un socket en una carpeta tuya.
# No usa ni cambia el servidor que instala Debian.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
pg=$PWD/trabajo/pg
unset PGHOST PGHOSTADDR PGPORT PGUSER PGDATABASE PGPASSWORD PGSERVICE PGOPTIONS PGDATA

fallar() { echo "$*" >&2; exit 1; }
[[ "$(id -u)" != 0 ]] || fallar 'Usá tu cuenta común: PostgreSQL no arranca como root.'
[[ -f "$pg/armar.sql" ]] || fallar 'No existe trabajo/. Corré primero bash preparar.sh.'
bin=$(printf '%s\n' /usr/lib/postgresql/*/bin | sort -V | tail -n 1)
[[ -x "$bin/initdb" ]] || fallar 'No encuentro PostgreSQL. En Debian: sudo apt install postgresql'

anda() { [[ -f "$pg/datos/PG_VERSION" ]] && "$bin/pg_ctl" -D "$pg/datos" status > /dev/null 2>&1; }

iniciar() {
    if anda; then echo 'Ya estaba andando.'; return; fi
    umask 077
    if [[ ! -f "$pg/listo" && -e "$pg/datos" ]]; then
        # Una base a medio armar se aparta en vez de borrarse.
        mv "$pg/datos" "$pg/datos.incompleto.$(date +%s)"
    fi
    if [[ ! -e "$pg/datos" ]]; then
        "$bin/initdb" -D "$pg/datos" -U postgres --auth=trust --encoding=UTF8 --locale=C.UTF-8 > "$pg/initdb.txt" 2>&1 \
            || fallar 'initdb falló: mirá trabajo/pg/initdb.txt'
    fi
    # La ruta de un socket no puede ser larga: va en una carpeta corta que solo abre tu cuenta.
    local socket
    socket=$(mktemp -d /tmp/fieltro.XXXXXX)
    "$bin/pg_ctl" -D "$pg/datos" -l "$pg/servidor.log" -w \
        -o "-c listen_addresses='' -c unix_socket_permissions=0700 -k $socket" start > /dev/null \
        || fallar 'No arrancó: mirá trabajo/pg/servidor.log'
    echo "$socket" > "$pg/socket"
    echo "$bin" > "$pg/programas"
    {
        echo "export PATH='$bin':\"\$PATH\""
        echo "export PGHOST='$socket' PGDATABASE=sombrereria PGUSER=postgres"
        echo 'unset PGHOSTADDR PGPORT PGPASSWORD PGSERVICE PGOPTIONS'
    } > trabajo/entorno
    if [[ ! -f "$pg/listo" ]]; then
        "$bin/psql" -X -q -v ON_ERROR_STOP=1 -h "$socket" -U postgres -d postgres -f "$pg/armar.sql"
        copiar "$socket"
        touch "$pg/listo"
    fi
    echo "Anda un servidor con $("$bin/postgres" --version)."
    echo 'En cada terminal que uses: . trabajo/entorno'
}

# La copia que hace el taller todas las noches. Leelo recién cuando termines la parte 5.
copiar() {
    local tabla falta opciones=()
    falta=$(python3 -B -c 'import sombreros; print(sombreros.caso_actual()["dictamen"]["tabla_que_falta_en_la_copia"])')
    for tabla in fieltros clientes encargos salidas; do
        if [[ $tabla != "$falta" ]]; then opciones+=(-t "$tabla"); fi
    done
    "$bin/pg_dump" -h "$1" -U postgres -d sombrereria "${opciones[@]}" > trabajo/copia.sql
    echo "pg_dump -d sombrereria ${opciones[*]} > copia.sql" > trabajo/pg/como-se-copia.txt
}

parar() {
    if anda; then "$bin/pg_ctl" -D "$pg/datos" -m fast -w stop > /dev/null; fi
    if [[ -f "$pg/socket" ]]; then rmdir "$(cat "$pg/socket")" 2> /dev/null || true; fi
    echo 'Paró. Los datos siguen en trabajo/pg.'
}

case "${1:-}" in
    iniciar) iniciar ;;
    parar) parar ;;
    *) fallar 'Uso: bash servidor.sh iniciar | parar' ;;
esac
