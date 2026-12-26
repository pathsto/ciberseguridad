#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
lab=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
# acepta|rechaza PARTE QUE [TEXTO]: corre check.sh y mira cómo sale.
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; }
# muestra SALIDA ARGUMENTOS...: guarda el comando y lo que da, como los publica la clase.
muestra() {
    local a=$1 x linea='$ python3 guardia.py'
    shift
    for x in "$@"; do if [[ $x == *' '* ]]; then linea+=" \"$x\""; else linea+=" $x"; fi; done
    [[ ! -s sale-$a ]] || echo >> "sale-$a"
    { echo "$linea"; python3 guardia.py "$@"; } >> "sale-$a"
}
export PYTHONDONTWRITEBYTECODE=1
unset TRABAJO

uname -sm
python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "- SQLite", sqlite3.sqlite_version)'
cp -R datos ./*.py ./*.sql preparar.sh check.sh "$tmp"
cd "$tmp"

echo '== lo que trae el laboratorio'
if bash check.sh > caso 2>&1; then falla 'revisó sin trabajo/'; fi
tiene caso 'bash preparar.sh'
bash preparar.sh
if bash preparar.sh > caso 2>&1; then falla 'pisó un trabajo que ya estaba'; fi
rechaza todo 'nada resuelto' '2026-11-10 noche, interrupciones: falta'
muestra A mostrar datos/reglas.csv
muestra A mostrar datos/alertas.csv 2026-11-10T23:00:00Z 2026-11-12T23:00:00Z

echo '== parte 2: a mano'
cat > mano <<'CSV'
dia,turno,interrupciones,repetidas,sin_accion
2026-11-12,día,3,2,3
2026-11-10,noche,1,0,1
2026-11-11,día,0,0,0
2026-11-11,noche,9,3,9
CSV
m=trabajo/mano.csv
cp mano $m; acepta mano 'la solución'
sed -e 's/,/;/g' -e 's/día/Dia/' -e 's/$/\r/' mano > $m; acepta mano 'con punto y coma, sin tilde y con fin de línea de Windows'
nom() { sed "$1" mano > $m; cmp -s mano $m && falla "no cambió nada: $2"; rechaza mano "$2" "$3"; }
nom 's/noche,9,3,9/noche,2,0,2/' 'contar por fecha' '2026-11-11 noche, interrupciones: revisá'
nom 's/noche,9,3,9/noche,9,6,9/' 'los casos en lugar de las repetidas' '2026-11-11 noche, repetidas: revisá'
nom 's/noche,9,3,9/noche,9,5,9/' 'todas las que comparten caso' 'repetidas: revisá'
nom 's/día,0,0,0/día,,,/' 'un turno sin contestar' 'Si no hubo ninguna, escribí 0'
nom 's/noche,1,0,1/noche,una,0,1/' 'una palabra' 'escribí un número entero'
cp mano $m

echo '== parte 3: la consulta'
u=trabajo/por_turno.sql
{ echo '$ python3 guardia.py ver | tail -n 1'; python3 guardia.py ver | tail -n 1; } | tee sale-B
tiene sale-B '(47 turnos, 110 interrupciones)'
python3 guardia.py ver | grep '^2026-11-11  noche' | tee caso; tiene caso 'Rocío Vera  2 '
rechaza turnos 'la consulta sin corregir' 'falta ese turno'
cat > consulta <<'SQL'
SELECT
    t.dia,
    t.turno,
    t.persona,
    COUNT(a.id) AS interrupciones,
    COUNT(a.id) - COUNT(DISTINCT a.caso) AS repetidas,
    COUNT(CASE WHEN a.cierre = 'sin acción' THEN 1 END) AS sin_accion
FROM turnos AS t
LEFT JOIN alertas AS a
    ON a.hora >= t.desde
    AND a.hora < t.hasta
GROUP BY t.dia, t.turno, t.persona
ORDER BY t.desde;
SQL
cp consulta $u; acepta turnos 'la solución'
python3 guardia.py ver | tail -n 1 | tee caso; tiene caso '(56 turnos, 112 interrupciones)'
sed -e "s/COUNT(CASE WHEN a.cierre = 'sin acción' THEN 1 END)/COALESCE(SUM(a.cierre = 'sin acción'), 0)/" -e 's/^ORDER BY t.desde;//' consulta > $u; acepta turnos 'con SUM y sin orden'
sed 's/^    t.persona,/    t.persona, t.desde, MAX(a.minutos) AS lenta,/' consulta > $u; acepta turnos 'con más columnas'
cat > $u <<'SQL'
WITH suyas AS (
    SELECT t.desde AS turno_desde, a.* FROM alertas a JOIN turnos t ON t.desde <= a.hora AND t.hasta > a.hora
)
SELECT dia, turno, persona,
    (SELECT COUNT(*) FROM suyas WHERE turno_desde = t.desde) AS interrupciones,
    (SELECT COUNT(*) - COUNT(DISTINCT caso) FROM suyas WHERE turno_desde = t.desde) AS repetidas,
    (SELECT COUNT(*) FROM suyas WHERE turno_desde = t.desde AND cierre <> 'con acción') AS sin_accion
FROM turnos t
SQL
acepta turnos 'con WITH y subconsultas'
no() { sed "$1" consulta > $u; cmp -s consulta $u && falla "no cambió nada: $2"; rechaza turnos "$2" "$3"; }
no 's/^LEFT JOIN/JOIN/' 'sin los turnos vacíos' 'falta ese turno'
no 's/COUNT(a.id) AS/COUNT(*) AS/' 'un turno vacío que dice 1' 'revisá interrupciones'
no 's/a.hora < t.hasta/a.hora <= t.hasta/' 'con «hasta» incluido' 'otros turnos inventados no'
no 's/a.hora >= t.desde/a.hora > t.desde/' 'con «desde» afuera' 'otros turnos inventados no'
no 's/COUNT(a.id) - COUNT(DISTINCT a.caso)/COUNT(DISTINCT a.caso)/' 'los casos en lugar de las repetidas' 'revisá repetidas'
no "s/COUNT(CASE WHEN a.cierre = 'sin acción' THEN 1 END)/SUM(a.cierre = 'sin acción')/" 'un NULL en el turno vacío' 'sin_accion quedó vacío'
no 's/sin acción/con acción/' 'los cierres al revés' 'revisá sin_accion'
no 's/AS repetidas/AS repes/' 'sin una columna' 'se llame repetidas'
no 's/^SELECT/SELEC/' 'mal escrita' 'SQLite no pudo'
no 's/t.persona, *$/MIN(a.id) AS persona,/' 'otra persona' 'revisá persona'
echo 'DELETE FROM alertas;' > $u; rechaza turnos 'algo que no es una consulta' 'Todavía no (turnos)'
cp consulta $u

echo '== parte 4: el promedio y el límite'
muestra C1 consultar 'SELECT SUM(interrupciones) AS total, AVG(interrupciones) AS promedio, MAX(interrupciones) AS maximo FROM por_turno'
muestra C1 consultar 'SELECT interrupciones, COUNT(*) AS turnos FROM por_turno GROUP BY interrupciones'
muestra C1 consultar 'SELECT turno, SUM(interrupciones) AS interrupciones, SUM(repetidas) AS repetidas, SUM(sin_accion) AS sin_accion FROM por_turno GROUP BY turno'
muestra C1 consultar 'SELECT persona, SUM(interrupciones) AS interrupciones, MAX(interrupciones) AS peor_turno FROM por_turno GROUP BY persona'
muestra C2 consultar 'SELECT dia, turno, persona, interrupciones, repetidas, sin_accion FROM por_turno WHERE interrupciones > 2 ORDER BY interrupciones DESC, dia'
cat sale-C1 sale-C2
l=trabajo/limite.txt
rechaza limite 'sin número' 'falta el número'
echo 3 > $l; rechaza limite 'tres casos en tres horas' 'no entran en las 3 horas'
echo 0 > $l; rechaza limite 'nadie interrumpe' 'con 0 no se puede'
echo '2 por turno' > $l; rechaza limite 'con palabras' 'un número entero y nada más'
echo 1 > $l; rechaza limite 'menos de lo que entra' 'sobra tiempo para otro caso'
printf '# comentario\n\n2\n' > $l; acepta limite 'la solución'

echo '== parte 5: las decisiones'
muestra D1 consultar "SELECT a.regla, c.real, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, SUM(a.cierre = 'sin acción') AS sin_accion, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM alertas AS a JOIN casos AS c ON c.caso = a.caso GROUP BY a.regla, c.real"
muestra D1 consultar "SELECT a.caso, a.regla, a.hora, a.valor, a.cierre, c.espera_horas, c.que_paso FROM alertas AS a JOIN casos AS c ON c.caso = a.caso WHERE c.real = 'sí' ORDER BY a.hora"
muestra D2 consultar 'SELECT h.dia, h.turno, a.regla, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM por_turno AS t JOIN turnos AS h ON h.dia = t.dia AND h.turno = t.turno JOIN alertas AS a ON a.hora >= h.desde AND a.hora < h.hasta WHERE t.interrupciones > 2 GROUP BY h.desde, a.regla'
cat sale-D1 sale-D2
d=trabajo/decisiones.csv
rechaza decisiones 'sin decisiones' 'falta la decisión'
cat > decisiones <<'CSV'
regla,decision,umbral,motivo,responsable,revision
ingreso tras fallos,interrumpir,,x,Irene Paz,2026-12-29
permiso nuevo,interrumpir,,x,Irene Paz,2026-12-29
muchas lecturas,agrupar,,x,Tomás Luna,2026-12-15
copia demorada,corregir,120,x,Irene Paz,2026-12-15
equipo sin señal,agrupar,,x,Rocío Vera,2026-12-15
dirección nueva,horario,,x,Tomás Luna,2026-12-29
poco espacio,horario,,x,Irene Paz,2026-12-15
cinco fallos,retirar,,x,Tomás Luna,2026-12-29
CSV
cp decisiones $d; acepta decisiones 'la solución'
muestra pasar pasar; cat sale-pasar
sed -e 's/,/;/g' -e 's/Tomás Luna/tomas/' -e 's/2026-12-15/15\/12\/2026/' -e 's/interrumpir/Interrumpir/' -e 's/$/\r/' decisiones > $d; acepta decisiones 'con punto y coma, sin tilde y con otra fecha'
sed -e 's/interrumpir/interrupt/' -e 's/agrupar/group/' -e 's/corregir/fix/' -e 's/horario/working hours/' -e 's/retirar/retire/' -e 's/,x,/,"one, two",/' decisiones > $d; acepta decisiones 'en inglés y con una coma en el motivo'
# cambia REGLA DECISION UMBRAL: la solución con otra decisión para esa regla.
cambia() { sed "s/^$1,[a-z]*,[0-9]*,/$1,$2,$3,/" decisiones > $d; cmp -s decisiones $d && falla "no cambió nada: $1 $2"; return 0; }
otra() { cambia "$@"; acepta decisiones "$*"; }
mala() { local texto=$1; shift; cambia "$@"; rechaza decisiones "$*" "$texto"; }
otra 'cinco fallos' horario ''
otra 'equipo sin señal' corregir 5
otra 'poco espacio' corregir 85
otra 'dirección nueva' corregir 2
otra 'copia demorada' corregir 79
otra 'permiso nuevo' agrupar ''
mala 'C33 era real, podía esperar 20 h y se ve 51 h 24 min más tarde' 'copia demorada' horario ''
mala 'C33 era real y se queda sin ningún aviso' 'copia demorada' retirar ''
mala 'C33 era real y se queda sin ningún aviso' 'copia demorada' corregir 216
mala 'C19 era real y se queda sin ningún aviso' 'muchas lecturas' corregir 401
mala 'C19 era real, podía esperar 4 h' 'muchas lecturas' horario ''
mala '2026-11-24 noche: quedan 3 interrupciones' 'equipo sin señal' corregir 4
mala '2026-11-24 noche: quedan 6 interrupciones' 'equipo sin señal' interrumpir ''
mala 'C40 era real, podía esperar 8 h' 'equipo sin señal' horario ''
mala 'C44 era real, podía esperar 2 h y se ve 15 h 29 min más tarde' 'permiso nuevo' horario ''
mala 'C31 era real y se queda' 'dirección nueva' retirar ''
mala 'quedan 3 interrupciones' 'dirección nueva' agrupar ''
mala '2026-11-11 noche: quedan 3 interrupciones' 'cinco fallos' interrumpir ''
mala 'C36 era real y se queda' 'poco espacio' retirar ''
mala 'C36 era real, podía esperar 100 h' 'poco espacio' corregir 88
mala 'el umbral ya es 60' 'copia demorada' corregir 50
mala 'escribí en umbral un número' 'copia demorada' corregir ''
mala 'el umbral se completa solo si' 'cinco fallos' retirar 9
mala 'no es una decisión' 'cinco fallos' apagar ''
sed 's/^ingreso tras fallos,[a-z]*,/ingreso tras fallos,retirar,/' decisiones > $d; rechaza decisiones 'retirar las dos que ven C12' 'C12 era real y se queda sin ningún aviso'
nod() { sed "$1" decisiones > $d; cmp -s decisiones $d && falla "no cambió nada: $2"; rechaza decisiones "$2" "$3"; }
for x in interrumpir horario agrupar retirar; do
    sed "2,\$s/^\([^,]*\),[a-z]*,[0-9]*,/\1,$x,,/" decisiones > $d; rechaza decisiones "todo $x" 'Todavía no (decisiones)'
done
nod 's/^cinco.*//' 'siete reglas' 'cinco fallos: falta en decisiones.csv'
nod 's/^cinco fallos/seis fallos/' 'una regla que no existe' 'no es una de las ocho'
nod 's/^\(cinco.*\),x,/\1,,/' 'sin motivo' 'falta el motivo'
nod 's/^\(cinco.*\)Tomás Luna/\1Beto/' 'otra persona' 'el responsable tiene que ser'
nod 's/^\(cinco.*\)2026-12-29/\12026-11-29/' 'una fecha que ya pasó' 'tiene que ser después de hoy'
nod 's/^\(cinco.*\)2026-12-29/\1pronto/' 'sin fecha' 'escribí la fecha de revisión'
cp decisiones $d
echo 1 > $l; rechaza decisiones 'un límite más bajo que el que entra' 'sobra tiempo para otro caso'
echo 2 > $l
bash check.sh

echo '== parte 6: el cartel'
muestra E consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
cat sale-E

echo '== avisos de las herramientas'
avisa() { if python3 guardia.py "${@:2}" > caso 2>&1; then falla "aceptó: ${*:2}"; fi; tiene caso "$1"; }
avisa 'no pudo correr' consultar 'DELETE FROM alertas'
avisa 'no pudo correr' consultar 'SELECT 1; SELECT 2'
avisa 'No puedo abrir' mostrar nada.csv
avisa 'no tiene la columna hora' mostrar datos/casos.csv 1 2
avisa 'mostrar ARCHIVO.csv' consultar

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/11-turnos-y-alertas
[[ -f $clase/practica.md ]] || falla 'no encuentro la clase'
python3 - "$clase" <<'PY'
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(nombre):
    return Path(nombre).read_text(encoding="utf-8").strip()
pub = {"practica": ["sale-A", "sale-B", "sale-C1", "sale-C2", "sale-D1", "sale-D2", "sale-E"],
       "solucion-practica": ["consulta", "sale-C1", "sale-C2", "sale-pasar", "sale-E"]}
consulta = sale("por_turno.sql")
for lengua in ("", ".en"):
    for archivo, salidas in pub.items():
        texto = (clase / f"{archivo}{lengua}.md").read_text(encoding="utf-8")
        for s in salidas:
            assert sale(s) in texto, (archivo + lengua, s)
    texto = (clase / f"practica{lengua}.md").read_text(encoding="utf-8")
    assert consulta[consulta.index("SELECT"):] in texto, ("consulta", lengua)
    # Cada comando que se pide correr es el que produjo una salida publicada.
    for s in ("sale-A", "sale-C1", "sale-D1", "sale-E"):
        for renglon in sale(s).splitlines():
            if renglon.startswith("$ "):
                assert texto.count(renglon[2:]) == 2, (lengua, renglon)
print("Las salidas de la práctica y de la solución coinciden, en los dos idiomas.")
PY
echo 'Todo bien.'
