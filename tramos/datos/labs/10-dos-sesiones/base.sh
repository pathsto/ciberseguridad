#!/usr/bin/env bash
# Una base de PostgreSQL propia y temporal, sin sudo y sin puertos de red.
# Uso: base.sh arrancar | consola <A|B> | de-nuevo | apagar
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
export LC_ALL=C.UTF-8 PGDATABASE=postgres
unset PGHOST PGPORT PGUSER PGOPTIONS PGSERVICE
datos=${BASE_DATOS:-$PWD/trabajo/base}

avisar() { echo "$*" >&2; exit 2; }

[[ "$(id -u)" != 0 ]] || avisar 'Corré esto con tu usuario común, no con root ni con sudo.'
programas=$(find /usr/lib/postgresql/*/bin -name initdb 2>/dev/null | sort -V | tail -n 1 || true)
[[ -n "$programas" ]] || avisar 'No encuentro PostgreSQL. En Debian se instala con: sudo apt install postgresql'
programas=${programas%/initdb}

encendida() { "$programas/pg_ctl" -D "$datos" status > /dev/null 2>&1; }
# La quinta línea de ese archivo es la carpeta de la conexión.
carpeta() { sed -n 5p "$datos/postmaster.pid"; }
conectar() { "$programas/psql" -X -h "$(carpeta)" -p 5432 "$@"; }
llenar() { conectar -q -v ON_ERROR_STOP=1 -f tablas.sql; }

case "${1:-}" in
    arrancar)
        if encendida; then echo 'La base ya estaba encendida. No cambié nada.'; exit 0; fi
        nueva=no
        if [[ ! -e "$datos" ]]; then
            nueva=sí
            mkdir -p "$(dirname "$datos")"
            "$programas/initdb" -D "$datos" -E UTF8 --locale=C.UTF-8 --no-sync \
                --auth-local=peer --auth-host=reject > "$datos.log" 2>&1 \
                || { cat "$datos.log" >&2; avisar 'No pude crear la base.'; }
        fi
        # La ruta de la conexión tiene que ser corta: por eso va en /tmp.
        conexion=$(mktemp -d /tmp/dos-sesiones.XXXXXX)
        "$programas/pg_ctl" -D "$datos" -l "$datos.log" -w \
            -o "-c listen_addresses='' -k $conexion -p 5432" start > /dev/null \
            || { tail -n 5 "$datos.log" >&2; rmdir "$conexion"; avisar 'No pude encender la base.'; }
        if [[ $nueva == sí ]]; then llenar; fi
        echo "Base encendida: PostgreSQL $(conectar -Atc 'SHOW server_version')."
        ;;
    consola)
        [[ "${2:-}" =~ ^[A-Z]$ ]] || avisar 'Decime qué ventana es: base.sh consola A'
        encendida || avisar 'La base está apagada. Corré primero: bash base.sh arrancar'
        ventana=$2
        shift 2
        export PGAPPNAME=$ventana
        # %x muestra * con una transacción abierta y ! si quedó con un error.
        exec "$programas/psql" -X -h "$(carpeta)" -p 5432 -P pager=off \
            -v "PROMPT1=$ventana%x> " -v "PROMPT2=$ventana%x..> " "$@"
        ;;
    de-nuevo)
        encendida || avisar 'La base está apagada. Corré primero: bash base.sh arrancar'
        llenar || avisar 'No pude. ¿Quedó una transacción abierta? Cerrala con ROLLBACK en cada ventana.'
        echo 'Las tablas volvieron al principio.'
        ;;
    apagar)
        encendida || { echo 'La base ya estaba apagada.'; exit 0; }
        conexion=$(carpeta)
        "$programas/pg_ctl" -D "$datos" -m fast -w stop > /dev/null
        rmdir "$conexion"
        echo 'Base apagada. Los datos siguen en trabajo/base.'
        ;;
    *) avisar 'Uso: base.sh arrancar | consola <A|B> | de-nuevo | apagar' ;;
esac
