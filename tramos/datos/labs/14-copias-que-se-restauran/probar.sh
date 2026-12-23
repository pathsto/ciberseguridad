#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
export LC_ALL=C.UTF-8
tmp=$(mktemp -d "${TMPDIR:-/tmp}/copias.XXXXXXXX")
terminar() {
    if [[ -f "$tmp/lab/trabajo/pg/entorno" ]]; then (cd "$tmp/lab" && bash postgres/servidor.sh parar) || true; fi
    rm -rf "$tmp"
}
trap terminar EXIT
mkdir "$tmp/lab"
cp -R ./*.sql ./*.sh orquideas.py postgres "$tmp/lab/"
cd "$tmp/lab"
umask 022

fallar() { echo "FALLÓ: $*" >&2; exit 1; }
igual() { [[ "$2" == "$3" ]] || fallar "$1: se esperaba «$2» y dio «$3»"; }
py() { python3 orquideas.py "$@"; }
revisar_falla() {
    if bash check.sh > salida.txt 2>&1; then fallar "aceptó: $1"; fi
    grep -Fq -- "$1" salida.txt || { cat salida.txt; fallar "no explicó «$1»"; }
}

echo '== Parte de SQLite'
python3 -c 'import sqlite3; print("SQLite de Python:", sqlite3.sqlite_version)'
bash preparar.sh
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi
igual 'permiso de la base' 600 "$(stat -c %a trabajo/orquideario.db)"
revisar_falla 'copia-1.db: no existe todavía'

# El programa espera en cada momento: se le contesta por una tubería, como desde otra terminal.
mkfifo entrada
python3 -u orquideas.py usar < entrada > usar.txt &
programa=$!
exec 9> entrada
esperar() { for _ in {1..100}; do if grep -q "$1" usar.txt; then return; fi; sleep 0.1; done; cat usar.txt; fallar "no llegó a $1"; }
bd=trabajo/orquideario.db
rondas() { py correr "$1" 'SELECT ronda, COUNT(*) FROM plantas GROUP BY ronda' | tr '\n' ' '; }

esperar 'Momento 1'
cp $bd trabajo/cp-1.db
py correr $bd "VACUUM INTO 'trabajo/copia-1.db'"
echo >&9; esperar 'Momento 2'
cp $bd trabajo/cp-2.db
cp $bd-journal trabajo/journal-2
if py correr $bd "VACUUM INTO 'trabajo/copia-2.db'" 2> salida.txt; then fallar 'copió en medio de la escritura'; fi
grep -Fq 'database is locked' salida.txt || fallar 'VACUUM INTO falló por otra cosa'
[[ ! -e trabajo/copia-2.db ]] || fallar 'quedó un archivo de la copia rechazada'
if command -v sqlite3 > /dev/null; then
    echo "Consola: $(sqlite3 --version | cut -d' ' -f1)"
    if sqlite3 $bd "VACUUM INTO 'trabajo/copia-2.db'" 2> salida.txt; then fallar 'la consola copió'; fi
    cat salida.txt; grep -Fq 'database is locked' salida.txt || fallar 'la consola falló por otra cosa'
fi
echo >&9; esperar 'Momento 3'
cp $bd trabajo/cp-3.db
echo >&9; exec 9>&-; wait "$programa"; cat usar.txt

igual 'cp en el momento 1' '7|600 ' "$(rondas trabajo/cp-1.db)"
igual 'VACUUM INTO en el momento 1' '7|600 ' "$(rondas trabajo/copia-1.db)"
igual 'cp en el momento 3' '8|600 ' "$(rondas trabajo/cp-3.db)"
echo "cp en el momento 2: $(rondas trabajo/cp-2.db)"
[[ $(rondas trabajo/cp-2.db) == '7|'*' 8|'* ]] || fallar 'cp en el momento 2 no dio una mezcla'
igual 'integridad de la mezcla' ok "$(py correr trabajo/cp-2.db 'PRAGMA integrity_check')"
igual 'filas de la mezcla' 600 "$(py correr trabajo/cp-2.db 'SELECT COUNT(*) FROM plantas')"
py correr trabajo/cp-2.db mirar.sql
if command -v sqlite3 > /dev/null; then
    igual 'las dos vías' "$(py correr trabajo/cp-2.db mirar.sql)" "$(sqlite3 -readonly -list trabajo/cp-2.db < mirar.sql)"
fi
# Con su journal, SQLite deshace la escritura a medias.
cp trabajo/cp-2.db con-journal.db; cp trabajo/journal-2 con-journal.db-journal
igual 'mezcla con su journal' '7|600 ' "$(rondas con-journal.db)"

if py correr $bd "VACUUM INTO 'trabajo/copia-1.db'" 2> salida.txt; then fallar 'pisó una copia'; fi
cat salida.txt; grep -Fq 'output file already exists' salida.txt || fallar 'no avisó que existe'

revisar_falla 'copia-1.db: la pueden abrir más cuentas'
igual 'permiso de la copia' 644 "$(stat -c %a trabajo/copia-1.db)"
chmod 600 trabajo/copia-1.db
cp trabajo/copia-1.db trabajo/restaurada.db
bash check.sh

# Las filas malas que prueba quien estudia.
if py correr trabajo/restaurada.db "INSERT INTO plantas VALUES (700, 'Miltonia', 'oeste', 7)" 2> salida.txt; then fallar 'aceptó la sala'; fi
cat salida.txt; grep -Fq 'CHECK constraint failed' salida.txt || fallar 'otra restricción'
if py correr trabajo/restaurada.db "PRAGMA foreign_keys = ON; INSERT INTO floraciones VALUES (70, 9999, '2026-10-01')" 2> salida.txt; then fallar 'aceptó la planta'; fi
cat salida.txt; grep -Fq 'FOREIGN KEY constraint failed' salida.txt || fallar 'otra restricción'
bash check.sh > /dev/null

# Lo que se perdería.
for tabla in plantas floraciones; do
    for base in restaurada orquideario; do py correr trabajo/$base.db "SELECT * FROM $tabla ORDER BY id" > $base-$tabla.txt; done
done
diff restaurada-floraciones.txt orquideario-floraciones.txt > salida.txt || true
cat salida.txt
igual 'diferencias en floraciones' '12 41 ' "$(sed -n 's/^[<>] \([0-9]*\)|.*/\1/p' salida.txt | tr '\n' ' ')"
igual 'filas de floraciones' "$(wc -l < restaurada-floraciones.txt)" "$(wc -l < orquideario-floraciones.txt)"

# Copias que no tienen que pasar, y otra buena.
cp trabajo/restaurada.db buena.db
cp trabajo/cp-2.db trabajo/restaurada.db; chmod 600 trabajo/restaurada.db; revisar_falla 'restaurada.db: mezcla rondas'
cp trabajo/cp-3.db trabajo/restaurada.db; revisar_falla 'restaurada.db: tiene la ronda 8'
cp buena.db trabajo/restaurada.db; py correr trabajo/restaurada.db 'DELETE FROM floraciones WHERE id = 3'; revisar_falla 'faltan 1 filas y sobran 0'
rm trabajo/restaurada.db; ln trabajo/copia-1.db trabajo/restaurada.db; revisar_falla 'otro nombre del mismo archivo'
rm trabajo/restaurada.db; : > trabajo/restaurada.db; revisar_falla 'restaurada.db: SQLite no la puede leer'
python3 - <<'S'
import sqlite3
a = sqlite3.connect("trabajo/copia-1.db"); b = sqlite3.connect("sin-reglas.db")
b.execute("CREATE TABLE plantas (id, genero, sala, ronda)"); b.execute("CREATE TABLE floraciones (id, planta, fecha)")
b.executemany("INSERT INTO plantas VALUES (?,?,?,?)", a.execute("SELECT * FROM plantas"))
b.executemany("INSERT INTO floraciones VALUES (?,?,?)", a.execute("SELECT * FROM floraciones")); b.commit()
S
cp sin-reglas.db trabajo/restaurada.db; chmod 600 trabajo/restaurada.db; revisar_falla 'no hace cumplir la clave de plantas, la sala permitida'
python3 -c 'import sqlite3; sqlite3.connect("trabajo/copia-1.db").backup(sqlite3.connect("otra.db"))'
cp otra.db trabajo/restaurada.db; chmod 600 trabajo/restaurada.db; bash check.sh > /dev/null || fallar 'rechazó una copia hecha con backup()'
cp $bd original.db; cp trabajo/copia-1.db $bd; revisar_falla 'orquideario.db: no está como la deja'; cp original.db $bd
bash check.sh

echo '== La sidrería'
sidra() { py correr "trabajo/sidreria/$1.db" "$2"; }
total='SELECT (SELECT SUM(litros) FROM tanques) + (SELECT SUM(litros) FROM barricas)'
for dia in lunes martes miercoles hoy; do
    echo "$dia: $(sidra $dia 'PRAGMA integrity_check'), $(sidra $dia "$total") litros, $(sidra $dia 'SELECT COUNT(DISTINCT manzana) FROM barricas') manzanas, $(sidra $dia 'SELECT COUNT(*) FROM mediciones') mediciones"
done | tee salida.txt
diff - salida.txt <<'S' || fallar 'la sidrería no da lo que dice la solución'
lunes: ok, 6000 litros, 3 manzanas, 40 mediciones
martes: ok, 5200 litros, 3 manzanas, 46 mediciones
miercoles: ok, 6000 litros, 1 manzanas, 49 mediciones
hoy: ok, 6000 litros, 1 manzanas, 52 mediciones
S

echo '== Parte de PostgreSQL'
if ! compgen -G '/usr/lib/postgresql/*/bin/initdb' > /dev/null && [[ -z "${PGBIN:-}" ]]; then
    [[ -z "${CI:-}" ]] || fallar 'la imagen del CI no trae PostgreSQL: esta parte quedaría sin probar'
    echo 'Sin PostgreSQL: esta parte no se probó.'
    exit 0
fi
bash postgres/servidor.sh iniciar
# shellcheck disable=SC1091
. trabajo/pg/entorno
igual 'puertos abiertos' '' "$(psql -X -At -h "$ORIGEN" -d postgres -c 'SHOW listen_addresses')"
bash postgres/resolver.sh > obtenida.txt 2>&1 || { cat obtenida.txt; fallar 'la resolución de PostgreSQL'; }
echo '--- salida de PostgreSQL'; cat obtenida.txt; echo '--- fin'
diff postgres/salidas.txt obtenida.txt || fallar 'postgres/salidas.txt no es lo que sale'
bash check.sh postgres
# Con ON_ERROR_STOP y -1, una restauración que falla no deja nada a medias.
sed 's/TO orq_app;/TO orq_nadie;/' trabajo/copia.sql > rota.sql
createdb -h "$NUEVO" -T template0 ensayo3
codigo=0; psql -X -q -v ON_ERROR_STOP=1 -1 -h "$NUEVO" -d ensayo3 < rota.sql > salida.txt 2>&1 || codigo=$?
cat salida.txt; grep -Fq 'role "orq_nadie" does not exist' salida.txt || fallar 'falló por otra cosa'
igual 'código con ON_ERROR_STOP' 3 "$codigo"
igual 'tablas después de fallar' 0 "$(psql -X -At -h "$NUEVO" -d ensayo3 -c "SELECT COUNT(*) FROM pg_tables WHERE schemaname = 'public'")"
# El archivo completo de roles choca con el administrador, que ya existe.
if psql -X -q -v ON_ERROR_STOP=1 -h "$NUEVO" -d postgres < trabajo/roles.sql > salida.txt 2>&1; then fallar 'entraron todos los roles'; fi
cat salida.txt
# La primera restauración, la que quedó sin roles, no tiene que pasar.
psql -X -q -h "$NUEVO" -d postgres -c 'ALTER DATABASE ensayo2 RENAME TO aparte' -c 'ALTER DATABASE ensayo RENAME TO ensayo2'
if bash check.sh postgres > salida.txt; then fallar 'aceptó la restauración sin roles'; fi
cat salida.txt
igual 'avisos sin roles' 2 "$(grep -c MAL salida.txt)"
psql -X -q -h "$NUEVO" -d postgres -c 'ALTER DATABASE ensayo2 RENAME TO ensayo' -c 'ALTER DATABASE aparte RENAME TO ensayo2'
# Parar y volver a iniciar conserva los datos.
bash postgres/servidor.sh parar; bash postgres/servidor.sh iniciar
bash check.sh postgres > /dev/null || fallar 'se perdió algo al reiniciar'
. trabajo/pg/entorno
psql -X -q -h "$NUEVO" -d ensayo2 -c 'REVOKE SELECT ON plantas FROM orq_lectura'
if bash check.sh postgres > salida.txt; then fallar 'aceptó un permiso de menos'; fi
cat salida.txt
igual 'avisos' 'MAL   permisos sobre las tablas' "$(grep MAL salida.txt | cut -d'(' -f1 | sed 's/ $//')"
psql -X -q -h "$NUEVO" -d ensayo2 -c 'GRANT SELECT ON plantas TO orq_lectura; ALTER TABLE floraciones DROP CONSTRAINT floraciones_planta_fkey'
if bash check.sh postgres > salida.txt; then fallar 'aceptó una restricción de menos'; fi
cat salida.txt
igual 'avisos' 'MAL   restricciones' "$(grep MAL salida.txt | cut -d'(' -f1 | sed 's/ $//')"
echo 'Pruebas completas.'
