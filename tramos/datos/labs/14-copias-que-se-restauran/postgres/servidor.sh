#!/usr/bin/env bash
# Dos servidores de PostgreSQL de práctica, «origen» y «nuevo», con tu cuenta común.
# No abren ningún puerto: solo se llega a ellos por un socket en una carpeta tuya.
# No usan ni cambian el servidor que instala Debian.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")/.."
pg=$PWD/trabajo/pg

fallar() { echo "$*" >&2; exit 1; }
unset PGHOST PGPORT PGUSER PGDATABASE PGPASSWORD PGSERVICE PGOPTIONS PGDATA

programas() {
    # El más nuevo de los instalados por Debian o Ubuntu, o el de PGBIN.
    if [[ -z "${PGBIN:-}" ]]; then
        PGBIN=$(printf '%s\n' /usr/lib/postgresql/*/bin | sort -V | tail -n 1)
    fi
    [[ -x "$PGBIN/initdb" ]] || fallar 'No encuentro PostgreSQL. En Debian: sudo apt install postgresql'
}

anda() { [[ -d "$pg/$1" ]] && "$PGBIN/pg_ctl" -D "$pg/$1" status > /dev/null 2>&1; }

iniciar() {
    [[ "$(id -u)" != 0 ]] || fallar 'Usá tu cuenta común: PostgreSQL no arranca como root.'
    if anda origen && anda nuevo; then echo 'Ya estaban andando.'; return; fi
    umask 077
    mkdir -p "$pg"
    # El nombre de un socket no puede ser largo: va en una carpeta corta que solo abre tu cuenta.
    sockets=$(mktemp -d /tmp/orq.XXXXXX)
    for cual in origen nuevo; do
        if anda "$cual"; then parar_uno "$cual"; fi
        mkdir "$sockets/$cual"
        if [[ ! -f "$pg/$cual.listo" ]]; then
            # Una carpeta a medio armar se aparta en vez de borrarse.
            if [[ -e "$pg/$cual" ]]; then mv "$pg/$cual" "$pg/$cual.incompleto.$(date +%s)"; fi
            "$PGBIN/initdb" -D "$pg/$cual" -U postgres --auth=trust --encoding=UTF8 --locale=C.UTF-8 > "$pg/$cual.initdb.txt" 2>&1 \
                || fallar "initdb falló: mirá trabajo/pg/$cual.initdb.txt"
        fi
        "$PGBIN/pg_ctl" -D "$pg/$cual" -l "$pg/$cual.log" -w \
            -o "-c listen_addresses='' -c unix_socket_permissions=0700 -k $sockets/$cual" start > /dev/null \
            || fallar "No arrancó «$cual»: mirá trabajo/pg/$cual.log"
        if [[ ! -f "$pg/$cual.listo" ]]; then
            if [[ $cual == origen ]]; then cargar "$sockets/origen"; fi
            touch "$pg/$cual.listo"
        fi
    done
    {
        echo "export ORIGEN='$sockets/origen' NUEVO='$sockets/nuevo'"
        echo "export PATH='$PGBIN':\"\$PATH\""
        echo 'export PGUSER=postgres'
        echo 'unset PGHOST PGPORT PGDATABASE PGPASSWORD PGSERVICE PGOPTIONS'
    } > "$pg/entorno"
    echo "Andan «origen» y «nuevo», con $("$PGBIN/postgres" --version)."
    echo 'En cada terminal que uses: . trabajo/pg/entorno'
}

cargar() {
    "$PGBIN/createdb" -h "$1" -U postgres -T template0 orquideario
    for archivo in roles orquideario; do
        "$PGBIN/psql" -X -q -v ON_ERROR_STOP=1 -h "$1" -U postgres -d orquideario -f "postgres/$archivo.sql"
    done
}

parar_uno() { "$PGBIN/pg_ctl" -D "$pg/$1" -m fast -w stop > /dev/null; }

parar() {
    for cual in origen nuevo; do
        if anda "$cual"; then parar_uno "$cual"; echo "Paró «$cual»."; fi
    done
    echo 'Los datos siguen en trabajo/pg.'
}

programas
case "${1:-}" in
    iniciar) iniciar ;;
    parar) parar ;;
    *) fallar 'Uso: bash postgres/servidor.sh iniciar | parar' ;;
esac
