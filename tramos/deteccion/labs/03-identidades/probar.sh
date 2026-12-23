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
consulta() { python3 amancay.py consultar "$1"; }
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
rechaza todo 'nada resuelto' 'ingresos tluna: falta'
for papel in altas prestamos permisos; do python3 amancay.py mostrar "datos/$papel.csv" > "sale-$papel"; done
consulta "SELECT id, hora, fuente, equipo, actor, en_nombre_de, origen, accion, objeto FROM eventos WHERE accion <> 'señal' ORDER BY hora, id" > sale-eventos
consulta "SELECT accion = 'señal' AS es_señal, COUNT(*) AS filas FROM eventos GROUP BY es_señal" > sale-senales
consulta "SELECT original FROM eventos WHERE id = 'agente.jsonl:16'" > sale-original
cat sale-eventos sale-senales

echo '== parte 2: la tabla'
cat > tabla <<'CSV'
identidad,fuente,nombre,desde,hasta
irene-paz,ingresos,ipaz,2026-03-02T12:00:00Z,
tomas-luna,ingresos,tluna,2026-03-02T12:00:00Z,
mostrador (compartida),ingresos,mostrador,2026-03-02T12:00:00Z,
copias,ingresos,copias,2026-03-02T12:00:00Z,
rocio-vera,ingresos,fichas,2026-08-03T12:00:00Z,2026-12-02T13:00:00Z
tomas-luna,ingresos,fichas,2026-12-02T13:00:00Z,
irene-paz,base,irene,2026-03-02T12:00:00Z,
rocio-vera,base,rocio,2026-03-02T12:00:00Z,2026-12-02T21:00:00Z
asistente-catalogo,base,fichas,2026-10-01T12:00:00Z,
puesto-1,flujos,10.6.1.20,2026-11-30T11:00:00Z,2026-12-01T21:00:00Z
bibliobus,flujos,10.6.1.20,2026-12-01T22:30:00Z,2026-12-03T15:00:00Z
puesto-1,flujos,10.6.1.21,2026-12-01T22:40:00Z,
bibliobus,flujos,10.6.1.22,2026-12-03T15:05:00Z,
asistente-catalogo,agente,asistente-catalogo,2026-10-01T12:00:00Z,
irene-paz,agente,P-21,2026-12-01T13:00:00Z,2026-12-01T15:00:00Z
tomas-luna,agente,P-22,2026-12-03T13:00:00Z,2026-12-03T14:00:00Z
mostrador (compartida),agente,P-23,2026-12-02T17:00:00Z,2026-12-02T18:00:00Z
CSV
t=trabajo/identidades.csv
cp tabla $t; acepta tabla 'la solución'
# Otras maneras de escribir lo mismo.
{ sed -n 1p tabla; sed 1d tabla | sort -r; } > $t; acepta tabla 'en otro orden'
sed -e 's/rocio-vera/Rocío Vera/' -e 's/mostrador (compartida)/Mostrador, compartida/;s/^Mostrador, compartida/"&"/' tabla > $t
acepta tabla 'con los nombres completos'
sed 's/compartida/shared/' tabla > $t; acepta tabla 'la marca en inglés'
sed 's/,2026-12-02T13:00:00Z/,2026-12-02T10:00:00-03:00/' tabla > $t; acepta tabla 'con la zona escrita'
sed -e 's/,$/,NULL/' -e 's/T\([0-9:]*\):00Z/ \1Z/g' tabla > $t; acepta tabla 'NULL, espacio y sin segundos'
sed 's/,/;/g' tabla > $t; acepta tabla 'con punto y coma'
sed 's/$/\r/' tabla > $t; acepta tabla 'con fin de línea de Windows'
{ sed '/ingresos,copias/d' tabla; printf 'copias,ingresos,copias,2026-03-02T12:00:00Z,2026-06-01T00:00:00Z\ncopias,ingresos,copias,2026-06-01T00:00:00Z,\n'; } > $t
acepta tabla 'un período partido en dos seguidos'
# no EXPRESION QUE TEXTO: con ese cambio, la tabla no tiene que pasar.
no() { sed "$1" tabla > $t; cmp -s tabla $t && falla "no cambió nada: $2"; rechaza tabla "$2" "$3"; }
no 's/2026-12-02T13:00:00Z/2026-12-02T10:00:00Z/' 'la hora local como si fuera UTC' 'ingresos fichas: revisá «'
no 's/^\(rocio-vera,ingresos.*,\)2026.*/\1/' 'una baja sin anotar' 'ingresos fichas: hay períodos que se pisan'
no '/^rocio-vera,ingresos/d' 'sin la dueña anterior' 'ingresos fichas: revisá cuántos'
no 's/^\(rocio-vera,base.*,\)2026.*/\1/' 'una cuenta que sigue vigente' 'base rocio: revisá «hasta»'
no 's/^asistente-catalogo,base/rocio-vera,base/' 'el mismo nombre en otra fuente' 'base fichas: revisá la identidad'
no 's/^mostrador (compartida),ingresos/mostrador,ingresos/' 'la cuenta compartida sin marcar' 'ingresos mostrador: revisá la identidad'
no 's/^mostrador (compartida),agente/rocio-vera,agente/' 'elegir a una persona' 'agente P-23: revisá la identidad'
no 's/^puesto-1,flujos,10.6.1.21/tomas-luna,flujos,10.6.1.21/' 'una persona en lugar de un equipo' 'flujos 10.6.1.21: revisá la identidad'
no 's/T15:05:00Z/T15:05:00/' 'una hora sin zona' 'no entiendo la hora'
no 's/T15:05:00Z/T25:05:00Z/' 'una hora que no existe' 'no existe'
no 's/^copias,ingresos,copias,.*/copias,ingresos,copias/' 'una fila corta' 'van cinco datos'
no 's/^\(rocio-vera,base,rocio\),\(.*\),\(.*\)/\1,\3,\2/' 'desde y hasta al revés' 'posterior'
no 's/^\(copias.*\)/\1\nirene-paz,base,ipaz,2026-03-02T12:00:00Z,/' 'un nombre que no está en los papeles' 'base ipaz: ese nombre no está'
{ grep -v ingresos,mostrador tabla; for p in irene-paz tomas-luna rocio-vera; do echo "$p,ingresos,mostrador,2026-03-02T12:00:00Z,"; done; } > $t
rechaza tabla 'una fila por persona para la cuenta compartida' 'va en una sola fila'
cp tabla $t; python3 amancay.py cargar $t | tee sale-cargar

echo '== parte 3: la predicción'
cat > prediccion <<'CSV'
id,quien,a_pedido_de
ingresos.log:41,irene-paz,
base.csv:15,irene-paz,
ingresos.log:48,mostrador (compartida),
agente.jsonl:16,asistente-catalogo,irene-paz
base.csv:17,asistente-catalogo,
flujos.csv:22,puesto-1,
flujos.csv:24,ninguna,
ingresos.log:115,rocio-vera,
ingresos.log:119,tomas-luna,
flujos.csv:42,bibliobus,
agente.jsonl:44,asistente-catalogo,mostrador (compartida)
base.csv:64,ninguna,
CSV
p=trabajo/prediccion.csv
cp prediccion $p; acepta prediccion 'la solución'
sed -e 's/mostrador (compartida)/dudoso/' -e 's/,$/,ninguna/' -e 's/tomas-luna/Tomás Luna/' prediccion > $p; acepta prediccion 'dicho de otra manera'
nop() { sed "$1" prediccion > $p; rechaza prediccion "$2" "$3"; }
nop 's/^\(base.csv:64\),ninguna/\1,rocio-vera/' 'la última dueña' 'base.csv:64: revisá quién actuó'
nop 's/^\(agente.jsonl:16\),.*/\1,irene-paz,/' 'la persona en lugar del agente' 'agente.jsonl:16: revisá quién actuó'
nop 's/^\(agente.jsonl:16,.*\),irene-paz/\1,/' 'sin quien lo pidió' 'agente.jsonl:16: revisá a pedido de quién'
nop 's/^\(base.csv:17,.*\),/\1,irene-paz/' 'lo que esa fuente no dice' 'base.csv:17: revisá a pedido de quién'
nop 's/^\(ingresos.log:119\),tomas-luna/\1,rocio-vera/' 'el borde al revés' 'ingresos.log:119: revisá'
nop 's/^\(flujos.csv:24\),ninguna/\1,/' 'sin contestar' 'flujos.csv:24: falta'
cp prediccion $p

echo '== parte 4: la unión'
u=trabajo/union.sql
python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" | tee sale-plantilla
rechaza union 'la plantilla' 'veces'
python3 - > union <<'PY'
from pathlib import Path
t = Path("union.sql").read_text(encoding="utf-8")
t = t.replace("    -- Acá faltan el nombre (actor o, si está vacío, origen), «desde» y «hasta».\n", """\
    AND a.nombre = COALESCE(e.actor, e.origen)
    AND a.desde <= e.hora
    AND (a.hasta IS NULL OR e.hora < a.hasta)
""")
t = t.replace("""    ON 1 = 0
    -- Reemplazá 1 = 0 por las condiciones de quien lo pidió.
""", """\
    ON p.fuente = e.fuente
    AND p.nombre = e.en_nombre_de
    AND p.desde <= e.hora
    AND (p.hasta IS NULL OR e.hora < p.hasta)
""")
print(t, end="")
PY
cp union $u; acepta union 'la solución'
bash check.sh | tee sale-check
consulta $u | tee sale-union
consulta "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" | tee sale-control
consulta "SELECT grupo, COUNT(*) AS eventos FROM unidos GROUP BY grupo" | tee sale-grupos
consulta "SELECT COUNT(*) AS eventos FROM eventos WHERE accion <> 'señal'" | tee sale-total
consulta "SELECT u.id, e.hora, e.fuente, e.actor, u.a_pedido_de FROM unidos AS u JOIN eventos AS e ON e.id = u.id WHERE u.quien = 'irene-paz' OR u.a_pedido_de = 'irene-paz' ORDER BY e.hora" | tee sale-irene
consulta pisados.sql | tee sale-pisados
# Otras uniones correctas.
sed "s/(\(.\).hasta IS NULL OR e.hora < .\.hasta)/e.hora < COALESCE(\1.hasta, '9999')/" union > $u; tiene $u COALESCE; acepta union 'con COALESCE'
sed 's/e.id,/e.*,/;s/ORDER BY.*/;/' union > $u; acepta union 'con más columnas y sin orden'
cat > $u <<'SQL'
WITH v AS (SELECT * FROM identidades)
SELECT id, quien, a_pedido_de,
       CASE WHEN quien IS NULL THEN 'sin identidad' WHEN quien LIKE '%compartida%' THEN 'dudoso' ELSE 'una identidad' END AS grupo
FROM (SELECT e.id,
             (SELECT identidad FROM v WHERE fuente = e.fuente AND nombre = COALESCE(e.actor, e.origen) AND desde <= e.hora AND (hasta > e.hora OR hasta IS NULL)) AS quien,
             (SELECT identidad FROM v WHERE fuente = e.fuente AND nombre = e.en_nombre_de AND desde <= e.hora AND (hasta > e.hora OR hasta IS NULL)) AS a_pedido_de
      FROM eventos AS e WHERE accion != 'señal')
SQL
acepta union 'con subconsultas'
# Uniones equivocadas.
nou() { sed "$1" union > $u; cmp -s union $u && falla "no cambió nada: $2"; rechaza union "$2" "$3"; }
nou 's/e.hora < a.hasta/e.hora <= a.hasta/' 'con «hasta» incluido' 'ingresos.log:119: sale 2 veces'
consulta "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" | tee sale-incluido
nou 's/(a.hasta IS NULL OR e.hora < a.hasta)/e.hora < a.hasta/' 'sin lo vigente' 'ingresos.log:41: revisá quien'
consulta "SELECT grupo, COUNT(*) AS eventos FROM unidos GROUP BY grupo" | tee sale-vigente
nou 's/a.fuente = e.fuente/1 = 1/' 'sin la fuente' 'base.csv:17: sale 2 veces'
consulta "SELECT id, quien FROM unidos WHERE id = 'base.csv:17' ORDER BY quien" | tee sale-fuente
consulta "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" | tee sale-sinfuente
consulta "SELECT id, COUNT(*) AS veces FROM unidos GROUP BY id HAVING COUNT(*) > 1 ORDER BY id" | tee sale-veces
nou 's/a.desde <= e.hora/a.desde < e.hora/' 'con «desde» afuera' 'ingresos.log:119: revisá quien'
nou 's/LEFT JOIN identidades AS a/JOIN identidades AS a/' 'con INNER JOIN' 'base.csv:61: se perdió'
nou 's/e.hora < p.hasta/e.hora <= p.hasta/' 'un permiso que ya terminó' 'agente.jsonl:66: revisá a_pedido_de'
nou 's/p.desde <= e.hora/1 = 1/' 'un permiso que no había empezado' 'revisá a_pedido_de'
nou 's/p.fuente = e.fuente/1 = 1/' 'el permiso sin la fuente' 'sale 2 veces'
nou "s/WHERE e.accion <> 'señal'//" 'con las señales' 'no tendría que salir'
nou "s/WHERE e.accion <> 'señal'/WHERE e.actor IS NOT NULL/" 'sin los que no tienen actor' 'base.csv:61: se perdió'
nou 's/COALESCE(e.actor, e.origen)/e.actor/' 'sin usar la dirección' 'flujos.csv:22: revisá quien'
nou 's/COALESCE(e.actor, e.origen)/COALESCE(e.origen, e.actor)/' 'la dirección antes que la cuenta' 'ingresos.log:115: revisá quien'
sed 's/a.nombre = COALESCE(e.actor, e.origen)/(a.nombre = e.actor OR a.nombre = e.origen)/' union > $u; acepta union 'con OR'
nou "s/WHERE e.accion <> 'señal'/WHERE e.accion <> 'señal' AND e.repite IS NULL/" 'sin las repetidas' 'ingresos.log:169: se perdió'
nou "s/ 'dudoso'/ 'una identidad'/" 'lo dudoso como seguro' 'revisá grupo'
nou 's/AS quien/AS nombre/' 'sin una columna' 'se llame quien'
nou 's/SELECT/SELEC/' 'mal escrita' 'SQLite no pudo'
echo 'DELETE FROM identidades;' > $u; rechaza union 'algo que no es una consulta' 'Todavía no (union)'
python3 - > $u <<'PY'
import re
filas = [re.split(r" {2,}", r.rstrip()) for r in open("sale-union", encoding="utf-8")][1:-1]
v = lambda t: "NULL" if t == "NULL" else f"'{t}'"
print(" UNION ALL ".join(f"SELECT {v(i)} AS id, {v(q)} AS quien, {v(p)} AS a_pedido_de, {v(g)} AS grupo" for i, q, p, g in filas))
PY
rechaza union 'las respuestas de Amancay copiadas' 'con otros datos inventados no'
cp union $u

echo '== parte 5: romper la tabla'
sed 's/2026-12-02T13:00:00Z/2026-12-02T10:00:00Z/' tabla > trabajo/otra.csv
python3 amancay.py cargar trabajo/otra.csv
consulta "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" > otro; cmp otro sale-control
consulta "SELECT id, quien FROM unidos WHERE id IN ('ingresos.log:115', 'ingresos.log:119') ORDER BY id, quien" | tee sale-corrida
[[ -z $(consulta pisados.sql | grep -F fichas) ]] || falla 'no hay períodos pisados en esa tabla'
sed 's/^\(rocio-vera,ingresos.*,\)2026.*/\1/' tabla > trabajo/otra.csv
python3 amancay.py cargar trabajo/otra.csv
consulta "SELECT id, quien FROM unidos WHERE id IN ('ingresos.log:115', 'ingresos.log:119') ORDER BY id, quien" | tee sale-sinbaja
consulta "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" > otro; cmp otro sale-incluido
consulta pisados.sql | tee sale-pisados-si
# Un período pisado sin ningún evento adentro: la cuenta cierra igual.
sed 's/^\(bibliobus,flujos,10.6.1.20,\)2026-12-01T22:30:00Z/\12026-12-01T20:55:00Z/' tabla > trabajo/otra.csv
python3 amancay.py cargar trabajo/otra.csv
consulta "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos" > otro; cmp otro sale-control
consulta pisados.sql | tee otro; tiene otro '10.6.1.20'
python3 amancay.py cargar $t
bash check.sh

echo '== avisos de las herramientas'
avisa() { if python3 amancay.py "${@:2}" > caso 2>&1; then falla "aceptó: ${*:2}"; fi; tiene caso "$1"; }
avisa 'no pudo correr' consultar 'DELETE FROM eventos'
avisa 'no pudo correr' consultar 'SELECT 1; SELECT 2'
avisa 'No puedo abrir' consultar nada.sql
avisa 'No puedo abrir' cargar nada.csv
avisa 'mostrar ARCHIVO.csv' consultar

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/03-quien-esta-detras
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(nombre):
    return Path(nombre).read_text(encoding="utf-8").strip()
pub = {"practica": ["altas", "prestamos", "permisos", "eventos", "senales", "original"],
       "solucion-practica": ["union", "control", "grupos", "total", "irene", "pisados", "incluido", "vigente",
                             "fuente", "sinfuente", "veces", "corrida", "sinbaja", "pisados-si", "plantilla", "check"]}
for lengua in ("", ".en"):
    for archivo, salidas in pub.items():
        texto = (clase / f"{archivo}{lengua}.md").read_text(encoding="utf-8")
        for s in salidas:
            assert sale(f"sale-{s}") in texto, (archivo + lengua, s)
    solucion = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
    assert sale("tabla") in solucion, ("tabla", lengua)
    sql = sale("union")
    assert sql[sql.index("LEFT JOIN"):sql.index("WHERE")].strip() in solucion, ("union", lengua)
    for renglon in sale("prediccion").splitlines()[1:]:
        i, quien, _ = renglon.split(",")
        assert f"| `{i}` | " in solucion, (i, lengua)
print("Las salidas de la práctica y de la solución coinciden, en los dos idiomas.")
PY
else
    falla 'no encuentro la clase'
fi
echo 'Todo bien.'
