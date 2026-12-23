#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal, con un PostgreSQL
# propio, sin sudo y sin puertos.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
export LC_ALL=C.UTF-8
lab=$PWD
tmp=$(mktemp -d "${TMPDIR:-/tmp}/sombreros.XXXXXXXX")
terminar() {
    if [[ -f "$tmp/lab/trabajo/entorno" ]]; then (cd "$tmp/lab" && bash servidor.sh parar) > /dev/null 2>&1 || true; fi
    rm -rf "$tmp"
}
trap terminar EXIT
mkdir "$tmp/lab"
cp -R ./*.sql ./*.sh sombreros.py mantenimiento "$tmp/lab/"
cd "$tmp/lab"
fallar() { echo "FALLÓ: $*" >&2; exit 1; }
tiene() { grep -Fq -- "$2" "$1" || { cat "$1"; fallar "no aparece «$2»"; }; }

echo '== SQLite'
python3 -c 'import sys, sqlite3; print("Python", sys.version.split()[0], "con SQLite", sqlite3.sqlite_version)'
python3 mantenimiento/lecturas.py
python3 mantenimiento/pruebas.py
if bash check.sh > salida.txt 2>&1; then fallar 'aprobó sin trabajo/'; fi
tiene salida.txt 'Corré primero bash preparar.sh'
if bash servidor.sh iniciar > salida.txt 2>&1; then fallar 'arrancó sin trabajo/'; fi

for numero in 1 2 3 4 5 6 7 8; do
    echo "== PostgreSQL, base $numero"
    bash preparar.sh "$numero"
    if bash preparar.sh "$numero" > salida.txt 2>&1; then fallar 'pisó trabajo/'; fi
    bash servidor.sh iniciar
    [[ $(. trabajo/entorno; psql -X -At -c 'SHOW listen_addresses') == '' ]] || fallar 'el servidor escucha en la red'
    if bash check.sh postgres > salida.txt; then fallar 'aprobó la base con sus fallas'; fi
    tiene salida.txt 'MAL   ningún rol puede hacer algo que nadie pidió'
    tiene salida.txt 'falta la base ensayo2'

    if ((numero <= 2)); then
        echo "-- consultas de la solución"
        bash mantenimiento/consultas.sh > consultas.txt 2>&1 || { cat consultas.txt; fallar 'las consultas'; }
        cat consultas.txt
    fi
    python3 mantenimiento/solucion.py
    if ((numero <= 2)); then cat trabajo/pg/como-se-copia.txt trabajo/reparar.sql trabajo/permisos.sql trabajo/dictamen.txt; fi
    python3 sombreros.py correr trabajo/sombrereria.db trabajo/reparar.sql
    python3 sombreros.py usar
    bash check.sh
    bash mantenimiento/salidas.sh obtenidas
    tail -n 2 obtenidas/4-despues.txt | grep -Fq 'Está todo.' || { cat obtenidas/4-despues.txt; fallar 'la solución no pasa en PostgreSQL'; }

    # Lo que falla tiene que verse: cada rotura, una por una.
    (
        . trabajo/entorno
        rompe() {
            psql -X -q -v ON_ERROR_STOP=1 -c "$2" > /dev/null
            if bash check.sh postgres > salida.txt; then fallar "aprobó: $2"; fi
            grep '^MAL' salida.txt | grep -Fq -- "$1" || { cat salida.txt; fallar "no explicó «$1»"; }
            psql -X -q -v ON_ERROR_STOP=1 -c "$3" > /dev/null
        }
        rompe 'agente ve los fieltros' 'REVOKE ALL ON fieltros FROM agente' 'GRANT SELECT ON fieltros TO agente'
        rompe 'informe: SELECT count(*) FROM clientes' 'GRANT SELECT (telefono) ON clientes TO informe' 'REVOKE SELECT ON clientes FROM informe'
        rompe 'ensayo2, permisos' 'GRANT SELECT ON salidas TO PUBLIC' 'REVOKE SELECT ON salidas FROM PUBLIC'
        rompe 'ensayo2, filas de clientes' "UPDATE clientes SET telefono = '555-9999' WHERE id = 1" "SELECT 1"
    )

    if ((numero <= 2)); then
        for archivo in obtenidas/*; do
            guardado=$lab/guardado/$numero/${archivo#obtenidas/}
            echo "----- guardado/$numero/${archivo#obtenidas/}"
            cat "$archivo"
            # Desde PostgreSQL 17 el dueño tiene un permiso más (m): se iguala, y con él los espacios.
            igualar() { sed -E 's/arwdDxtm/arwdDxt/g; s/-+/-/g; s/ +/ /g; s/ $//; /^$/d' "$1"; }
            if ! diff <(igualar "$guardado" 2> /dev/null) <(igualar "$archivo"); then
                echo "DISTINTO: guardado/$numero/${archivo#obtenidas/}"
                touch distintos
            fi
        done
        echo '----- fin'
    fi
    bash servidor.sh parar
    if bash intentar.sh agente 'SELECT 1' > salida.txt 2>&1; then fallar 'entró con el servidor apagado'; fi
    bash servidor.sh iniciar > /dev/null
    bash intentar.sh agente 'SELECT 1;' > salida.txt
    tiene salida.txt 'código: 00000'
    bash servidor.sh parar > /dev/null
    rm -rf trabajo obtenidas
done
[[ ! -e distintos ]] || fallar 'guardado/ no es lo que da la práctica'
echo 'Pruebas completas.'
