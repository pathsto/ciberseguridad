#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
clase=$(cd ../../clases/02-preguntar-con-sql && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/preguntar.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
cp funicular.sql preparar.sh check.sh comprobar.py salidas.py "$tmp/"
cd "$tmp"
export PYTHONDONTWRITEBYTECODE=1

echo "Consola: $(sqlite3 --version | cut -d' ' -f1). Python: $(python3 -c 'import sqlite3; print(sqlite3.sqlite_version)')."

fallar() { echo "FALLÓ: $*" >&2; exit 1; }

correr() { sqlite3 -batch trabajo/funicular.db "$1"; }

# ids <esperados> <condición>: los id que pasan, en orden.
ids() {
    local salida
    salida=$(correr "SELECT id FROM equipos WHERE $2 ORDER BY id;" | tr '\n' ' ')
    [[ $salida == "$1 " ]] || fallar "«$2» dio $salida y no $1"
}

# aceptar <pedido> <consulta>
aceptar() {
    printf '%s\n' "$2" > "trabajo/p$1.sql"
    python3 comprobar.py > salida.txt 2>&1 || true
    grep -q "^bien p$1:" salida.txt || { cat salida.txt; fallar "rechazó una consulta válida: $2"; }
}

# rechazar <pedido> <texto esperado> <consulta>
rechazar() {
    local estado=0
    printf '%s\n' "$3" > "trabajo/p$1.sql"
    python3 comprobar.py > salida.txt 2>&1 || estado=$?
    [[ $estado == 1 ]] || { cat salida.txt; fallar "salió con $estado y no con 1: $3"; }
    grep "^MAL  p$1" salida.txt | grep -Fq -- "$2" || { cat salida.txt; fallar "no explicó «$2»: $3"; }
}

bash preparar.sh > /dev/null
if bash check.sh > /dev/null 2>&1; then fallar 'aceptó los archivos sin completar'; fi
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi

# Partes 2 a 4: las listas de la solución.
ids '2 4 7 9' "expuesto = 'si' AND criticidad >= 2"
ids '7 8 9 10 11' "lugar = 'taller' OR lugar = 'cima'"
ids '1 5 11' "NOT expuesto = 'si' AND actualizado < '2026-01-01'"
ids '1 2 3 5 6 8 9 11 12' "NOT (expuesto = 'si' AND actualizado < '2026-01-01')"
ids '4 5 7 9 11' "NOT (lugar = 'base' OR criticidad = 1)"
ids '1 2 4 5 6' "lugar = 'media' OR lugar = 'base' AND criticidad = 3"
ids '1 2 4' "(lugar = 'media' OR lugar = 'base') AND criticidad = 3"
ids '3 5 6 7 9 10' "expuesto = 'si' AND criticidad = 1 OR criticidad = 2"
ids '6 7 8 9 10 12' "criticidad = 1 OR criticidad = 2 AND expuesto = 'si'"
for bien in "expuesto = 'si' AND (criticidad = 1 OR criticidad = 2)" \
    "expuesto = 'si' AND criticidad <= 2" "expuesto = 'si' AND criticidad IN (1, 2)" \
    "expuesto = 'si' AND criticidad = 1 OR expuesto = 'si' AND criticidad = 2"; do
    ids '6 7 9 10' "$bien"
done

# Error plantado.
ids '3 5 6 9 10 12' "NOT (lugar = 'taller' OR criticidad = 3)"
ids '3 5 6 9 10 12' "NOT lugar = 'taller' AND NOT criticidad = 3"
ids '1 2 3 4 5 6 7 8 9 10 12' "NOT lugar = 'taller' OR NOT criticidad = 3"
ids '1 2 4' "criticidad = 3 AND (lugar = 'base' OR lugar = 'media')"
ids '1 2 4' "criticidad = 3 AND lugar = 'base' OR criticidad = 3 AND lugar = 'media'"
ids '9 10' "lugar = 'cima'"
ids '9 10' "lugar = 'cima' AND expuesto = 'si'"
[[ -z $(correr "SELECT id FROM equipos WHERE lugar = 'cima' AND criticidad = 3;") ]] || fallar 'hay un equipo de criticidad 3 en la cima'
[[ $(correr "SELECT id FROM equipos ORDER BY criticidad DESC, id LIMIT 3;" | tr '\n' ' ') == '1 2 4 ' ]] || fallar 'nota 8, por id'
[[ $(correr "SELECT id FROM equipos ORDER BY criticidad DESC, actualizado LIMIT 3;" | tr '\n' ' ') == '1 4 11 ' ]] || fallar 'nota 8, por fecha'

# Lo que afirman las lecturas.
[[ $(correr "SELECT id FROM avisos WHERE tipo = 'acceso' OR 'red' ORDER BY id;" | tr '\n' ' ') == '1 3 6 ' ]] || fallar "OR 'red'"
[[ -z $(correr "SELECT id FROM avisos WHERE tipo = 'acceso' AND tipo = 'red';") ]] || fallar 'dos valores a la vez'
if correr 'SELECT id FROM avisos WHERE estado = abierto;' > salida.txt 2>&1; then fallar 'aceptó un texto sin comillas'; fi
grep -q 'no such column: abierto' salida.txt || { cat salida.txt; fallar 'otro mensaje de error'; }

# Parte 6: más de una consulta es válida.
aceptar 1 "SELECT id, nombre FROM equipos WHERE lugar IN ('taller', 'cima') AND expuesto = 'si' ORDER BY nombre;"
aceptar 1 "SELECT id, nombre FROM equipos WHERE (lugar = 'taller' OR lugar = 'cima') AND expuesto = 'si';"
aceptar 2 "SELECT id, nombre FROM equipos WHERE lugar <> 'base' OR expuesto = 'si';"
aceptar 2 "SELECT id, nombre FROM equipos WHERE NOT (lugar = 'base' AND expuesto = 'no');"
aceptar 3 "SELECT id, nombre FROM equipos WHERE expuesto = 'si' ORDER BY actualizado, id LIMIT 3;"
aceptar 4 "SELECT id, nombre FROM equipos WHERE lugar <> 'cima' AND (criticidad = 3 OR (expuesto = 'si' AND actualizado <= '2025-12-31'));"
aceptar 4 "-- Un comentario
SELECT id, nombre FROM equipos
WHERE (criticidad = 3 OR expuesto = 'si' AND actualizado < '2026-01-01')
  AND NOT lugar = 'cima';"
aceptar 4 "SELECT id, nombre FROM equipos WHERE (criticidad = '3' OR expuesto = 'si' AND actualizado < 2026) AND NOT lugar = 'cima';"
bash check.sh

rechazar 1 'con los doce equipos: filas de más' "SELECT id, nombre FROM equipos WHERE lugar = 'taller' OR lugar = 'cima' AND expuesto = 'si';"
rechazar 1 'filas que faltan' "SELECT id, nombre FROM equipos WHERE lugar = 'taller' AND lugar = 'cima' AND expuesto = 'si';"
rechazar 1 'id y nombre, en ese orden' "SELECT nombre, id FROM equipos;"
rechazar 1 'no such column' "SELECT id, nombre FROM equipos WHERE lugar = taller;"
rechazar 1 'SQLite contestó' "SELECT id, nombre FROM equipos; SELECT id, nombre FROM equipos;"
rechazar 1 'no hay ninguna consulta' '-- nada'
rechazar 2 'filas que faltan' "SELECT id, nombre FROM equipos WHERE NOT lugar = 'base' AND NOT expuesto = 'no';"
rechazar 3 'salieron 6' "SELECT id, nombre FROM equipos WHERE expuesto = 'si' ORDER BY actualizado, id;"
rechazar 3 'no está expuesto' "SELECT id, nombre FROM equipos ORDER BY actualizado, id LIMIT 3;"
rechazar 3 'las tres más viejas' "SELECT id, nombre FROM equipos WHERE expuesto = 'si' ORDER BY actualizado DESC, id LIMIT 3;"
rechazar 3 'bien con los doce equipos y mal con la tabla grande: las fechas están bien' "SELECT id, nombre FROM equipos WHERE expuesto = 'si' ORDER BY actualizado LIMIT 3;"
rechazar 4 'bien con los doce equipos y mal con la tabla grande: filas de más: 8. Por ejemplo, id 4, lugar cima' "SELECT id, nombre FROM equipos WHERE criticidad = 3 OR expuesto = 'si' AND actualizado < '2026-01-01' AND NOT lugar = 'cima';"
rechazar 4 'filas de más' "SELECT id, nombre FROM equipos WHERE NOT lugar = 'cima' AND (criticidad = 3 OR expuesto = 'si' AND actualizado <= '2026-01-01');"
rechazar 4 'bien con los doce equipos y mal con la tabla grande: filas que faltan: 6' "SELECT id, nombre FROM equipos WHERE (criticidad = 3 OR expuesto = 'si' AND actualizado LIKE '2025%') AND NOT lugar = 'cima';"

rm trabajo/p1.sql
estado=0
bash check.sh > salida.txt 2>&1 || estado=$?
[[ $estado == 2 ]] && grep -q 'No pude leer' salida.txt || { cat salida.txt; fallar 'no avisó que falta un archivo'; }

# Los bloques de consola de los textos.
python3 salidas.py "$clase" funicular.sql
echo 'Pruebas completas.'
