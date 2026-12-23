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
rechaza todo 'nada resuelto' 'AL-01: falta completarla'
for papel in alertas inventario cuentas cambios sospechosas fuentes; do
    python3 amancay.py mostrar "datos/$papel.csv" > "sale-$papel"
done
python3 - <<'PY'
# Dos cambios del mismo equipo que se pisen darían dos filas por alerta: la clase dice que acá no hay.
from revisar import base_amancay, como_dicts, esperado
esperado(como_dicts(base_amancay()))
PY

echo '== parte 2: las filas a mano'
cat > filas <<'CSV'
alerta,inventario,cuentas,cambios,sospechosas
AL-02,I1,K6,C1,ninguna
AL-01,I4,K5,ninguna,ninguna
AL-05,I7,ninguna,ninguna,S2
AL-06,I5,K2,ninguna,ninguna
AL-07,I1,K1,ninguna,ninguna
AL-09,I6,K3,C3,ninguna
AL-10,ninguna,ninguna,ninguna,S4
CSV
t=trabajo/filas.csv
cp filas $t; acepta filas 'la solución'
sed -e 's/,/;/g' -e 's/ninguna/Ninguna/' filas > $t; acepta filas 'con punto y coma y mayúsculas'
sed -e 's/I/i/g' -e 's/ninguna/none/g' -e 's/$/\r/' filas > $t; acepta filas 'en minúsculas, en inglés y con fin de línea de Windows'
nof() { sed "$1" filas > $t; cmp -s filas $t && falla "no cambió nada: $2"; rechaza filas "$2" "$3"; }
nof 's/^AL-06,I5/AL-06,I6/' 'el dueño de hoy' 'AL-06, inventario: revisá el equipo'
nof 's/^AL-06,I5,K2/AL-06,I5,K3/' 'el rol de hoy' 'AL-06, cuentas: revisá la cuenta'
nof 's/^\(AL-01,.*\),ninguna$/\1,S1/' 'el indicador vencido' 'AL-01, sospechosas: revisá la dirección'
nof 's/^\(AL-07,I1,K1\),ninguna/\1,C2/' 'el cambio de otro equipo' 'AL-07, cambios: revisá el equipo'
nof 's/^AL-09,I6/AL-09,I5/' 'el borde al revés' 'AL-09, inventario: revisá'
nof 's/^\(AL-10.*\),S4/\1,S3/' 'el indicador viejo de la misma dirección' 'AL-10, sospechosas: revisá'
nof 's/^\(AL-05,.*\),S2/\1,ninguna/' 'callar que está señalada' 'AL-05, sospechosas: revisá'
nof 's/^AL-05,I7/AL-05,/' 'una celda sin contestar' 'AL-05, inventario: falta'
nof 's/^AL-05,I7/AL-05,I9/' 'una fila que no existe' 'no es una fila de ese papel'
cp filas $t

echo '== parte 3: la consulta'
u=trabajo/contexto.sql
python3 amancay.py ver | tee sale-heredada
rechaza contexto 'la consulta heredada' 'AL-06: sale 2 veces'
python3 amancay.py ver AL-06 > sale-heredada-06
python3 - > contexto <<'PY'
from pathlib import Path
t = Path("contexto.sql").read_text(encoding="utf-8")
for viejo, nuevo in (
    ("COALESCE(i.importancia, 'baja')", "COALESCE(i.importancia, 'sin dato')"),
    ("    ON i.equipo = a.equipo\n", "    ON i.equipo = a.equipo\n    AND i.desde <= a.hora\n    AND (i.hasta IS NULL OR a.hora < i.hasta)\n"),
    ("    ON c.desde <= a.hora\n", "    ON c.equipo = a.equipo\n    AND c.desde <= a.hora\n"),
    ("    ON s.direccion = a.direccion\n", "    ON s.direccion = a.direccion\n    AND s.desde <= a.hora\n    AND a.hora < s.vence\n"),
):
    assert t.count(viejo) == 1, viejo
    t = t.replace(viejo, nuevo)
print(t, end="")
PY
cp contexto $u; acepta contexto 'la solución'
python3 amancay.py ver | tee sale-contexto
for a in 04 10; do python3 amancay.py ver "AL-$a" | tee "sale-$a"; done
# Otras consultas correctas.
sed "s/(\(.\).hasta IS NULL OR a.hora < .\.hasta)/a.hora < COALESCE(\1.hasta, '9999')/" contexto > $u; tiene $u "'9999'"; acepta contexto 'con COALESCE'
sed 's/SELECT a.id,/SELECT a.*, a.id,/' contexto > $u; rechaza contexto 'dos columnas con el mismo nombre' 'y una sola'
sed -e 's/ORDER BY a.id;//' -e 's/ a.regla,/ a.regla, a.actor, a.evento,/' contexto > $u; acepta contexto 'con más columnas y sin orden'
sed "s/, 'sin dato') AS importancia/, 'Sin dato') AS importancia/" contexto > $u; acepta contexto 'con mayúscula'
python3 - > $u <<'PY'
# Las mismas uniones, con cada papel filtrado antes en una subconsulta.
import re
t = open("contexto", encoding="utf-8").read()
for tabla, letra, clave, fin in (("inventario", "i", "equipo", "hasta"), ("cambios", "c", "equipo", "hasta"), ("sospechosas", "s", "direccion", "vence")):
    nuevo = (f"LEFT JOIN {tabla} AS {letra}\n    ON {letra}.id = (SELECT x.id FROM {tabla} AS x WHERE x.{clave} = a.{clave}\n"
             f"        AND a.hora >= x.desde AND (x.{fin} > a.hora OR x.{fin} IS NULL))\n")
    t, n = re.subn(rf"LEFT JOIN {tabla} AS {letra}\n    ON .*\n(    AND .*\n)+", lambda m: nuevo, t)
    assert n == 1, tabla
print(t, end="")
PY
acepta contexto 'con subconsultas'
# Consultas equivocadas.
no() { sed "$1" contexto > $u; cmp -s contexto $u && falla "no cambió nada: $2"; rechaza contexto "$2" "$3"; }
no '/i.desde <= a.hora/d;s/(i.hasta IS NULL OR a.hora < i.hasta)/i.hasta IS NULL/' 'el inventario de hoy' 'AL-06: revisá dueno'
python3 amancay.py ver | tail -n 1 | tee caso; tiene caso '(12 filas, 12'
python3 amancay.py ver AL-06 | tee sale-hoy-06
no 's/    ON c.equipo = a.equipo/    ON 1 = 1/' 'un cambio de otro equipo' 'AL-07: revisá cambio'
python3 amancay.py ver | tail -n 1 | tee caso; tiene caso '(12 filas, 12'
no 's/a.hora < s.vence/1 = 1/' 'los vencidos' 'AL-01: revisá direccion'
python3 amancay.py ver | tail -n 1 | tee sale-vencidos
no 's/a.hora < i.hasta/a.hora <= i.hasta/' 'con «hasta» incluido' 'AL-09: sale 2 veces'
no 's/i.desde <= a.hora/i.desde < a.hora/' 'con «desde» afuera' 'AL-09: revisá dueno'
no 's/a.hora < c.hasta/a.hora <= c.hasta/' 'un cambio que ya terminó' 'un cambio que termina justo'
no 's/a.hora < s.vence/a.hora <= s.vence/' 'un indicador que vence a esa hora' 'un indicador que vence justo'
no 's/s.desde <= a.hora/s.desde < a.hora/' 'un indicador que empieza a esa hora' 'otros datos inventados no'
no 's/(i.hasta IS NULL OR a.hora < i.hasta)/a.hora < i.hasta/' 'sin lo vigente' 'AL-01: revisá dueno'
no "s/'sin dato') AS importancia/'baja') AS importancia/" 'lo que falta como poco importante' 'AL-05: revisá importancia'
no "s/COALESCE(i.importancia, 'sin dato')/i.importancia/" 'la importancia vacía' 'importancia quedó vacío'
no 's/LEFT JOIN inventario/JOIN inventario/' 'con INNER JOIN' 'AL-10: se perdió'
no 's/LEFT JOIN cambios/JOIN cambios/' 'solo las que tienen un cambio' 'AL-01: se perdió'
no "s/THEN 'señalada, pero compartida'/THEN 'señalada'/" 'sin avisar que es compartida' 'AL-05: revisá direccion'
no 's/s.anotado/s.desde/' 'otra fecha' 'revisá la fuente y la fecha de direccion'
no "s/COALESCE(c.id, 'cambios')/c.id/" 'sin decir dónde se buscó' 'le falta la fuente'
no 's/AS dueno/AS responsable/' 'sin una columna' 'se llame dueno'
no 's/^SELECT/SELEC/' 'mal escrita' 'SQLite no pudo'
sed 's/^ORDER BY a.id;/GROUP BY a.id;/' contexto.sql > $u; rechaza contexto 'tapar las repetidas con GROUP BY' 'AL-07: revisá cambio'
python3 amancay.py ver | tail -n 1 > caso; tiene caso '(12 filas, 12 alertas distintas)'
echo 'DELETE FROM alertas;' > $u; rechaza contexto 'algo que no es una consulta' 'Todavía no (contexto)'
cp contexto $u
python3 amancay.py consultar "SELECT id FROM contexto WHERE importancia = 'sin dato' OR cuenta = 'sin dato'" | tee sale-faltan

echo '== parte 5: lo que no se pregunta afuera'
cat > afuera <<'CSV'
pedido,se_puede,motivo
Q1,no,x
Q2,no,x
Q3,si,x
Q4,no,x
Q5,si,x
Q6,no,x
Q7,si,x
Q8,no,x
CSV
a=trabajo/afuera.csv
cp afuera $a; acepta afuera 'la solución'
sed -e 's/,si,x/,Sí,"no sale nada, está acá"/' -e 's/,no,/,NO,/' afuera > $a; acepta afuera 'con tilde, mayúsculas y comas en el motivo'
sed 's/,si,/,yes,/' afuera > $a; acepta afuera 'en inglés'
for q in 1 2 3 4 5 6 7 8; do
    sed -e "/^Q$q,no/{s/no/si/;b" -e '}' -e "/^Q$q,si/s/si/no/" afuera > $a
    cmp -s afuera $a && falla "no cambió nada: Q$q"
    rechaza afuera "Q$q al revés" "Q$q: revisalo"
done
sed 's/^Q4,no,x/Q4,no,/' afuera > $a; rechaza afuera 'sin motivo' 'Q4: falta el motivo'
sed 's/^Q4,no/Q4,quizás/' afuera > $a; rechaza afuera 'ni sí ni no' 'Q4: escribí si o no'
cp afuera $a
bash check.sh | tee sale-check

echo '== avisos de las herramientas'
avisa() { if python3 amancay.py "${@:2}" > caso 2>&1; then falla "aceptó: ${*:2}"; fi; tiene caso "$1"; }
avisa 'no pudo correr' consultar 'DELETE FROM alertas'
avisa 'no pudo correr' consultar 'SELECT 1; SELECT 2'
avisa 'No puedo abrir' mostrar nada.csv
avisa 'no sale en la consulta' ver AL-99
avisa 'mostrar ARCHIVO.csv' consultar

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/09-enriquecer
[[ -f $clase/practica.md ]] || falla 'no encuentro la clase'
python3 - "$clase" <<'PY'
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(nombre):
    return Path(nombre).read_text(encoding="utf-8").strip()
pub = {"practica": ["alertas", "inventario", "cuentas", "cambios", "sospechosas", "fuentes", "heredada"],
       "solucion-practica": ["contexto", "04", "10", "hoy-06", "check", "faltan", "vencidos"]}
for lengua in ("", ".en"):
    for archivo, salidas in pub.items():
        texto = (clase / f"{archivo}{lengua}.md").read_text(encoding="utf-8")
        for s in salidas:
            # Adentro de una lista, la salida va con dos espacios adelante.
            assert sale(f"sale-{s}") in texto.replace("\n  ", "\n") or sale(f"sale-{s}") in texto, (archivo + lengua, s)
    solucion = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
    sql = sale("contexto")
    assert sql[sql.index("LEFT JOIN inventario"):sql.index("ORDER BY")].strip() in solucion, ("consulta", lengua)
    for renglon in sale("filas").splitlines()[2:]:
        i, *ids = renglon.split(",")
        celdas = " | ".join("—" if x == "ninguna" else x for x in ids)
        assert f"| {i} | {celdas} |" in solucion, (i, lengua)
print("Las salidas de la práctica y de la solución coinciden, en los dos idiomas.")
PY
echo 'Todo bien.'
