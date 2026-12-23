#!/usr/bin/env bash
# Prueba el laboratorio de punta a punta en una carpeta temporal, sin tocar trabajo/.
# Los planes se comparan por SCAN y SEARCH, no por el texto exacto: cambia entre versiones.
# Los tiempos no se comprueban: dependen de la máquina.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp "$lab"/*.py "$lab"/*.sh "$lab"/*.sql "$tmp"
cd "$tmp"

falla() { echo "FALLA: $*" >&2; exit 1; }
p() { python3 -I pasadas.py "$@"; }
verbos() { p sql "$@" | grep -oE 'SCAN|SEARCH' | tr '\n' ' '; }
# pasos BASE SQL: solo la columna de pasos, en una línea
pasos() { p pasos "$@" | awk 'NR > 1 {print $3}' | tr '\n' ' '; }
indice='CREATE INDEX pasadas_pase_momento ON pasadas (pase, momento)'
base=trabajo/pasadas.db

python3 -I -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "con SQLite", sqlite3.sqlite_version)'
if command -v sqlite3 > /dev/null; then echo "consola: $(sqlite3 --version | cut -d' ' -f1)"; else echo 'sin consola de SQLite'; fi

echo '== las ocho filas de las lecturas'
[[ $(verbos :memory: mini.sql) == 'SCAN SEARCH SEARCH SEARCH SEARCH SCAN ' ]] || falla "mini.sql: $(p sql :memory: mini.sql)"
[[ $(p sql :memory: mini.sql | grep -c '^8|09:08|M12$') == 2 ]] || falla 'mini.sql: faltan filas'

echo '== la base se arma siempre igual, y no se pisa'
if bash check.sh 2> /dev/null; then falla 'check.sh pasa sin haber preparado nada'; fi
bash preparar.sh
if bash preparar.sh 2> /dev/null; then falla 'preparar.sh pisó trabajo/'; fi
if p sql trabajo/no-existe.db 'SELECT 1' 2> /dev/null; then falla 'aceptó una base que no existe'; fi
[[ ! -e trabajo/no-existe.db ]] || falla 'creó una base vacía'
[[ $(p sql $base 'SELECT count(*), count(DISTINCT pase), min(momento), max(momento) FROM pasadas') \
    == '300000|20000|2026-06-01 09:00:00|2026-09-28 17:59:58' ]] || falla "otra base: $(p sql $base 'SELECT count(*), count(DISTINCT pase), min(momento), max(momento) FROM pasadas')"
[[ $(p sql $base "SELECT resultado, count(*) FROM pasadas GROUP BY resultado ORDER BY resultado" | tr '\n' ' ') == 'paso|291146 rechazado|8854 ' ]] || falla 'cambió la cuenta por resultado'

echo '== antes del índice'
cuatro="SELECT id FROM pasadas WHERE pase = 'P15582' LIMIT 4"
[[ $(p sql $base "$cuatro" | tr '\n' ' ') == '9324 30725 32068 75196 ' ]] || falla 'LIMIT antes: otras filas'
[[ $(verbos $base planes.sql) == 'SCAN SCAN SCAN SEARCH SCAN ' ]] || falla "antes: $(p sql $base planes.sql)"
p sql $base consultas.sql > antes.txt
[[ $(wc -l < antes.txt | tr -d ' ') == 37 && $(tail -n 1 antes.txt) == 711 ]] || falla 'cambiaron las filas de las cinco consultas'
pasos_antes=$(pasos $base consultas.sql)
sed -e 's/^\([A-E]\) antes =/\1 antes = scan/' -e 's/^\([A-E]\) despues =/\1 despues = search/' \
    -e 's/^D antes = scan/D antes = SEARCH/' -e 's/^\([CE]\) despues = search/\1 después = SCAN/' trabajo/respuestas.txt > buenas
cp buenas trabajo/respuestas.txt
if bash check.sh > /dev/null; then falla 'check.sh pasa sin el índice'; fi

echo '== después del índice'
p sql $base "$indice"
[[ $(verbos $base planes.sql) == 'SEARCH SEARCH SCAN SEARCH SCAN ' ]] || falla "después: $(p sql $base planes.sql)"
p sql $base consultas.sql > despues.txt
if cmp -s antes.txt despues.txt; then falla 'el orden no cambió: la práctica dice que cambia'; fi
cmp <(sort antes.txt) <(sort despues.txt) || falla 'no son las mismas filas'
[[ $(p sql $base "$cuatro" | tr '\n' ' ') == '9324 30725 32068 77281 ' ]] || falla 'LIMIT después: la lectura 3 dice que cambian'
pasos_despues=$(pasos $base consultas.sql)
echo "pasos antes:   $pasos_antes"
echo "pasos después: $pasos_despues"
read -r a1 b1 c1 d1 e1 <<< "$pasos_antes"
read -r a2 b2 c2 d2 e2 <<< "$pasos_despues"
(( a1 > 1000 * a2 && b1 > 1000 * b2 && c1 == c2 && d1 == d2 && e1 == e2 )) || falla 'los pasos no se comportan como dice la clase'
bash check.sh

echo '== check.sh no acepta otra cosa'
for cambio in 's/^C despu.*/C despues = SEARCH/' 's/^D antes.*/D antes = SCAN/' '/^E antes/d' 's/^A antes.*/A antes =/'; do
    sed "$cambio" buenas > trabajo/respuestas.txt
    if bash check.sh > /dev/null; then falla "aceptó $cambio"; fi
done
sed -e 's/antes/before/; s/despues/after/; s/después/After/' buenas > trabajo/respuestas.txt
bash check.sh > /dev/null || falla "no aceptó las palabras en inglés: $(bash check.sh)"
cp buenas trabajo/respuestas.txt
cp $base buena.db
con() { # con «qué» SQL: cambia la base y check.sh tiene que fallar
    cp buena.db $base
    p sql $base "$2" > /dev/null
    if bash check.sh > /dev/null; then falla "aceptó una base con $1"; fi
    cp buena.db $base
}
con 'las columnas al revés' 'DROP INDEX pasadas_pase_momento; CREATE INDEX otro ON pasadas (momento, pase);'
con 'un índice de más' 'CREATE INDEX otro ON pasadas (momento);'
con 'estadísticas' 'ANALYZE;'
con 'una fila menos' 'DELETE FROM pasadas WHERE id = 5;'
bash check.sh > /dev/null

echo '== lo que dicen la lectura 3 y el error plantado'
p sql buena.db 'CREATE INDEX pasadas_resultado ON pasadas (resultado);'
[[ $(verbos buena.db "EXPLAIN QUERY PLAN SELECT count(*), min(molinete) FROM pasadas WHERE resultado = 'paso'") == 'SEARCH ' ]] || falla 'resultado: no busca'
read -r sin_paso con_paso sin_rech con_rech <<< "$(pasos buena.db resultado.sql)"
echo "paso: $sin_paso sin índice, $con_paso con índice; rechazado: $sin_rech y $con_rech"
(( con_paso * 10 > sin_paso * 9 && con_rech * 10 < sin_rech )) || falla 'los pasos por resultado no son los que dice la clase'
sql="SELECT count(*) FROM pasadas WHERE momento >= '2026-09-01 00:00:00'"
grep -qE 'SCAN .*pasadas_pase_momento' <<< "$(p sql $base "EXPLAIN QUERY PLAN $sql")" || falla 'la cuenta desde septiembre no recorre el índice'
(( $(pasos $base "$sql") > 300000 )) || falla 'la cuenta desde septiembre no lee todo'

una_pasada="SELECT momento FROM pasadas WHERE pase = 'P15582'"
alreves="PRAGMA reverse_unordered_selects = ON;"
[[ $(p sql $base "$alreves $una_pasada" | head -n 1) == '2026-09-20 '* ]] || falla 'el ajuste no da vuelta el listado'
[[ $(verbos $base "$alreves EXPLAIN QUERY PLAN $una_pasada") == 'SEARCH ' ]] || falla 'el ajuste cambió el plan'
[[ $(p sql $base "$alreves $una_pasada ORDER BY momento" | head -n 1) == '2026-06-04 '* ]] || falla 'ORDER BY no manda sobre el ajuste'

echo '== el costo'
p costo | tee costo.txt
awk '/^sin/ {s = $3} /^con/ {c = $3} END {exit !(c > 1.5 * s)}' costo.txt || falla 'el espacio no crece como dice la clase'

echo '== la parte 5: el banco de semillas'
p semillas
if p semillas 2> /dev/null; then falla 'pisó semillas.db'; fi
una="SELECT id, momento, camara FROM aperturas WHERE tarjeta = 'T17' AND momento BETWEEN '2026-03-01 00:00:00' AND '2026-03-15 23:59:59';"
dia="SELECT id, momento, camara, tarjeta FROM aperturas WHERE momento BETWEEN '2026-03-09 00:00:00' AND '2026-03-09 23:59:59';"
printf '%s\n' "$una" "$dia" > trabajo/semillas.sql
sed 's/^/EXPLAIN QUERY PLAN /' trabajo/semillas.sql > trabajo/planes-semillas.sql
medir() { # medir COLUMNAS PLANES: deja los pasos en «m1» y «m2»
    cp trabajo/semillas.db s.db
    p sql s.db "CREATE INDEX i ON aperturas ($1)"
    [[ $(verbos s.db trabajo/planes-semillas.sql) == "$2 " ]] || falla "semillas ($1): otros planes"
    read -r m1 m2 <<< "$(pasos s.db trabajo/semillas.sql)"
    echo "($1): $m1 y $m2 pasos"
}
[[ $(p pasos trabajo/semillas.db "$una $dia" | awk 'NR > 1 {print $2}' | tr '\n' ' ') == '176 479 ' ]] || falla 'semillas: otras filas'
medir 'momento, tarjeta' 'SEARCH SEARCH'; f1=$m1
medir 'tarjeta, momento' 'SEARCH SCAN'; f2=$m1
medir 'tarjeta' 'SEARCH SCAN'; f3=$m1
(( f2 * 5 < f3 && f3 * 3 < f1 )) || falla 'semillas: los pasos no se ordenan como dice la solución'

echo '== lo que dice la autoevaluación de IF NOT EXISTS'
p sql s.db 'DROP INDEX i; CREATE INDEX i ON aperturas (momento, tarjeta); CREATE INDEX IF NOT EXISTS i ON aperturas (tarjeta, momento);'
[[ $(p sql s.db "SELECT sql FROM sqlite_master WHERE name = 'i'") == *'(momento, tarjeta)' ]] || falla 'IF NOT EXISTS reemplazó el índice'

if command -v sqlite3 > /dev/null; then
    echo '== la consola y pasadas.py muestran lo mismo'
    diff <(sqlite3 :memory: '.read mini.sql') <(p sql :memory: mini.sql) || falla 'mini.sql se ve distinto'
    diff <(sqlite3 $base '.read planes.sql') <(p sql $base planes.sql) || falla 'los planes se ven distinto'
    diff <(sqlite3 $base '.read consultas.sql') <(p sql $base consultas.sql) || falla 'las filas se ven distinto'
fi

echo '== órdenes mal escritas'
for mala in 'nada' 'sql' "pasos $base" 'costo 3'; do
    read -ra partes <<< "$mala"
    if p "${partes[@]}" > /dev/null 2>&1; then falla "aceptó «${mala}»"; fi
done
if p pasos $base 'DELETE FROM pasadas' > /dev/null 2>&1; then falla '«pasos» aceptó un DELETE'; fi
echo 'Todo bien.'
