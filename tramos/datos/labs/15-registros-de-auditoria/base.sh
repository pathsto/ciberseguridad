#!/usr/bin/env bash
# Un PostgreSQL propio y temporal dentro de trabajo/, con tu usuario y sin puertos.
# Uso: bash base.sh armar | encender | apagar | entrar <rol> [base] | registro | ronda
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
export LC_ALL=C.UTF-8
# Que ninguna configuración tuya de psql lo mande a otra base.
unset PGHOST PGHOSTADDR PGPORT PGUSER PGDATABASE PGSERVICE PGOPTIONS PGSSLMODE

fallar() { echo "$*" >&2; exit 1; }

programas() {
    local d
    d=$(find /usr/lib/postgresql -mindepth 2 -maxdepth 2 -name bin 2> /dev/null | sort -V | tail -n 1)
    [[ -n "$d" && -x "$d/initdb" ]] || fallar 'No encontré PostgreSQL. En Debian: sudo apt install postgresql'
    echo "$d"
}

andando() { [[ -f trabajo/datos/PG_VERSION ]] && "$(programas)/pg_ctl" -D trabajo/datos status > /dev/null 2>&1; }

encender() {
    [[ -f trabajo/datos/PG_VERSION ]] || fallar 'Falta la base: corré bash preparar.sh'
    if andando; then echo 'La base ya estaba encendida.'; return; fi
    local enlace
    # El socket va en /tmp porque su ruta no puede ser larga. La carpeta es solo tuya (permisos 700).
    enlace=$(mktemp -d /tmp/bonsais.XXXXXXXX)
    echo "$enlace" > trabajo/socket
    "$(programas)/pg_ctl" -D trabajo/datos -l trabajo/servidor.log -w \
        -o "-c listen_addresses='' -c unix_socket_directories='$enlace'" start > /dev/null \
        || { tail -n 5 trabajo/servidor.log >&2; fallar 'La base no arrancó.'; }
    echo 'Base encendida.'
}

apagar() {
    if andando; then "$(programas)/pg_ctl" -D trabajo/datos -m fast -w stop > /dev/null; fi
    if [[ -f trabajo/socket ]]; then rmdir "$(cat trabajo/socket)" 2> /dev/null || true; fi
    echo 'Base apagada.'
}

# conectar <rol> <base> [opciones de psql]
conectar() {
    local rol=$1 base=$2
    shift 2
    andando || fallar 'La base está apagada: corré bash base.sh encender'
    psql -X -h "$(cat trabajo/socket)" -U "$rol" -d "$base" -P pager=off -P null=NULL "$@"
}

orden() { conectar "$1" "$2" -q -v ON_ERROR_STOP=1 -c "$3" > /dev/null; }

armar() {
    [[ "$(id -u)" != 0 ]] || fallar 'Corré esto con tu usuario, sin sudo.'
    [[ ! -e trabajo || (-d trabajo && -z "$(ls -A trabajo)") ]] || fallar 'Ya existe trabajo/. Para empezar de nuevo: bash base.sh apagar, y mové esa carpeta.'
    command -v psql > /dev/null || fallar 'No encontré psql. En Debian: sudo apt install postgresql'
    local bin
    bin=$(programas)
    mkdir -p trabajo
    "$bin/initdb" -D trabajo/datos -U postgres -A trust -E UTF8 --locale=C.UTF-8 --no-sync > trabajo/initdb.log 2>&1 \
        || { cat trabajo/initdb.log >&2; fallar 'No se pudo crear la base.'; }
    encender
    for rol in duena app agente; do orden postgres postgres "CREATE ROLE $rol LOGIN"; done
    base_nueva bonsais
    orden duena bonsais "INSERT INTO arboles VALUES
        (1, 'Olmo', 2, '555-0101'), (2, 'Ficus', 4, '555-0102'),
        (3, 'Junípero', 3, '555-0103'), (4, 'Arce', 2, '555-0104')"
    echo "PostgreSQL $(cat trabajo/datos/PG_VERSION), en trabajo/. Falta crear el registro: bash base.sh registro"
}

base_nueva() {
    orden postgres postgres "CREATE DATABASE $1 OWNER duena"
    # Solo la dueña crea tablas en public (ya es así desde PostgreSQL 15).
    orden postgres "$1" 'ALTER SCHEMA public OWNER TO duena'
    conectar duena "$1" -q -v ON_ERROR_STOP=1 -f tabla.sql
}

azar() { echo $((RANDOM % $1)); }

# Un rato en la guardería: cambios al azar y una copia de antes. No lo leas antes de resolverlo.
ronda() {
    andando || fallar 'La base está apagada: corré bash base.sh encender'
    [[ ! -e trabajo/ronda ]] || fallar 'Ya hay una ronda en trabajo/ronda. Si querés otra, mové esa carpeta.'
    orden postgres postgres 'DROP DATABASE IF EXISTS ronda'
    base_nueva ronda
    local ids=() r=() i j t nombres=(Olmo Ficus Junípero Arce Glicina Azalea Pino Granado)
    mapfile -t ids < <(seq 1 8 | shuf)
    for i in 1 2 3 4 5 6 7 8; do
        r[i]=$((2 + $(azar 4)))
        orden duena ronda "INSERT INTO arboles VALUES ($i, '${nombres[i-1]}', ${r[i]}, '555-01$((10 + $(azar 90)))')"
    done
    conectar duena ronda -q -v ON_ERROR_STOP=1 -f registro.sql
    mkdir trabajo/ronda
    conectar duena ronda -q -c "\\copy (SELECT * FROM arboles ORDER BY id) TO 'trabajo/ronda/copia.csv' CSV HEADER"

    local R=${ids[0]} H=${ids[1]} B=${ids[2]} V=${ids[3]} otros=("${ids[@]:4}") quienes=(app agente) q
    regar() { r[$2]=$3; orden "$1" ronda "UPDATE arboles SET riego = $3 WHERE id = $2"; }
    relleno() {
        for ((j = $(azar 3); j >= 0; j--)); do
            t=${otros[$(azar 4)]}
            regar "${quienes[$(azar 2)]}" "$t" $((r[t] % 9 + 1))
        done
    }
    local pasos=($(seq 6 14 | shuf -n 5))
    relleno
    regar "${quienes[$(azar 2)]}" "$R" "${pasos[0]}"
    regar app "$H" "${pasos[1]}"
    relleno
    regar "${quienes[$(azar 2)]}" "$R" "${pasos[2]}"
    orden app ronda "BEGIN; UPDATE arboles SET riego = 1 WHERE id = $V; ROLLBACK"
    relleno
    orden duena ronda "ALTER TABLE arboles DISABLE TRIGGER anotar_cambio;
        UPDATE arboles SET riego = ${pasos[3]} WHERE id = $H;
        ALTER TABLE arboles ENABLE TRIGGER anotar_cambio"
    orden app ronda "UPDATE arboles SET telefono = '555-0100' WHERE id = $R"
    relleno
    q=${quienes[$(azar 2)]}
    regar "$q" "$H" "${pasos[4]}"
    orden app ronda "DELETE FROM arboles WHERE id = $B"
    relleno

    conectar duena ronda -q -c "\\copy (SELECT * FROM arboles ORDER BY id) TO 'trabajo/ronda/arboles.csv' CSV HEADER"
    conectar duena ronda -q -c "\\copy (SELECT * FROM cambios ORDER BY id) TO 'trabajo/ronda/cambios.csv' CSV HEADER"
    echo "$R" > trabajo/ronda/reclamo.txt
    cat > trabajo/ronda/respuestas.txt <<R
# El reclamo es por el árbol $R. Escribí después de cada signo igual, sin comillas.
riego_en_la_copia=
anotacion_que_dejo_el_riego_de_hoy=
rol_de_esa_anotacion=
arbol_que_no_encaja=
primera_anotacion_que_no_encaja=
R
    echo "Ronda lista. El reclamo es por el árbol $R. Las tablas están en la base ronda y en trabajo/ronda/."
}

case "${1:-}" in
    armar) armar ;;
    encender) encender ;;
    apagar) apagar ;;
    registro) conectar duena bonsais -v ON_ERROR_STOP=1 -f registro.sql ;;
    ronda) ronda ;;
    entrar)
        [[ -n "${2:-}" ]] || fallar 'Falta el rol: duena, app, agente o postgres'
        # Con un archivo en la entrada, -a muestra cada orden arriba de su resultado.
        if [[ -t 0 ]]; then conectar "$2" "${3:-bonsais}"; else conectar "$2" "${3:-bonsais}" -a; fi
        ;;
    consulta) conectar "$2" "$3" -qAt -v ON_ERROR_STOP=1 -c "$4" ;;  # para check.sh
    *) fallar 'Uso: bash base.sh armar | encender | apagar | entrar <rol> [base] | registro | ronda' ;;
esac
