#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
lab=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# tiene ARCHIVO TEXTO: el archivo contiene ese texto, tal cual.
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
# acepta|rechaza QUE POR_QUE [TEXTO]: corre check.sh y mira cómo sale.
caso=caso
acepta() { bash check.sh "$1" > "$caso" 2>&1 || { cat "$caso"; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > "$caso" 2>&1; then falla "aceptó: $2"; fi; tiene "$caso" "$3"; }
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "SQLite", sqlite3.sqlite_version)'

cp -R consultas consultar.py semana.py revisar.py plantilla.txt preparar.sh check.sh "$tmp"
cd "$tmp"
if bash check.sh > caso 2>&1; then falla 'check.sh corrió sin trabajo/'; fi
tiene caso 'Empezá con: bash preparar.sh'
if bash preparar.sh tres 2> /dev/null; then falla 'aceptó una ronda que no es un número'; fi
bash preparar.sh 3
if bash preparar.sh 3 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi

echo '== la base se abre solo para leer, y los errores se explican'
if python3 consultar.py trabajo/semana.db 'DELETE FROM eventos' > caso 2>&1; then falla 'dejó borrar'; fi
tiene caso 'readonly'
if python3 consultar.py trabajo/semana.db trabajo/huecos.sql > caso 2>&1; then falla 'corrió sin completar'; fi
tiene caso 'no such column: ____'
if python3 consultar.py no-esta.db 'SELECT 1' > caso 2>&1; then falla 'creó una base'; fi
[[ ! -e no-esta.db ]] || falla 'creó una base'

echo '== partes 3 y 4: las consultas de la solución'
# completar HAVING: huecos.sql con los tres lugares completos.
completar() {
    python3 - "$1" <<'PY'
import sys
texto = open("consultas/huecos.sql", encoding="utf-8").read()
for de, a in ("h.hora >= ____", "h.hora >= e.desde"), ("= ____", "= h.hora"), ("HAVING ____", "HAVING " + sys.argv[1]):
    assert texto.count(de) == 1, de
    texto = texto.replace(de, a)
print(texto, end="")
PY
}
completar "senales = 0 AND e.equipo <> 'bibliobus'" > huecos.sql
completar "senales > 0 AND eventos = 0 AND e.equipo = 'archivos'" > tranquilas.sql
sed "s/e.desde/'2026-11-09T00'/" huecos.sql > sin-desde.sql
sed -e "s/h.hora >= e.desde/& AND h.hora < '2026-11-13T18'/" \
    -e "s/AND v.repite IS NULL/& AND v.hora_llegada <= '2026-11-13T18:30:00Z'/" huecos.sql > viernes.sql
for par in 'consultas/cuenta.sql 7' 'huecos.sql 5' 'tranquilas.sql 5' 'sin-desde.sql 53' 'viernes.sql 9' 'consultas/demora.sql 7'; do
    read -r consulta filas <<< "$par"
    echo "-- $consulta"
    python3 consultar.py trabajo/semana.db "$consulta" > salida
    [[ $consulta == sin-desde.sql ]] || cat salida
    tiene salida "($filas filas)"
done

echo '== check.sh acepta y rechaza'
rechaza semana 'respuestas sin escribir' 'Semana, nunca: falta.'
bien='nunca ingresos bibliobus
sin-datos ingresos archivos 2026-11-12T02 2026-11-12T07
tranquilas ingresos archivos 2026-11-11T02 2026-11-11T07
tarde ingresos puesto-2 2026-11-13T14 2026-11-13T18
repetido flujos router 2026-11-13T15 5'
# con DE A: las respuestas correctas con un cambio.
con() {
    BIEN=$bien python3 - "$1" "$2" > trabajo/respuestas.txt <<'PY'
import os
import sys
de, a = sys.argv[1:]
assert de in os.environ["BIEN"], de
print(os.environ["BIEN"].replace(de, a))
PY
}
con nunca nunca; acepta semana 'las respuestas de la solución'
con T ' '; acepta semana 'la hora con un espacio'
con T02 T02:00:00Z; acepta semana 'la hora completa'
con T07 't07:00'; acepta semana 'la hora en minúscula'
con 'nunca ' 'Nunca: '; acepta semana 'dos puntos y mayúscula'
con ' 2026' ', 2026'; acepta semana 'comas'
con '15 5' '15 5 líneas'; acepta semana 'la unidad'
{ cat plantilla.txt | grep '^#'; echo "$bien" | sort -r | sed 's/$/  # visto/'; } > trabajo/respuestas.txt
acepta semana 'otro orden, con comentarios'
con T07 T06; rechaza semana 'la última hora en lugar de la siguiente' 'primera hora que ya no tiene'
con 'sin-datos ingresos archivos 2026-11-12' 'sin-datos ingresos archivos 2026-11-11'
rechaza semana 'las horas tranquilas como hueco' 'Semana, sin-datos: revisá desde.'
con 'tranquilas ingresos archivos 2026-11-11T02 2026-11-11T07' 'tranquilas ingresos archivos 2026-11-12T02 2026-11-12T07'
rechaza semana 'el hueco como horas tranquilas' 'Semana, tranquilas: revisá desde, hasta.'
con bibliobus puesto-1; rechaza semana 'otro equipo' 'revisá equipo.'
con '15 5' '15 4'; rechaza semana 'las repetidas sin la señal' 'revisá lineas.'
con 'nunca ingresos bibliobus' 'nunca ninguno'; rechaza semana 'que no falte ningún equipo' 'hay uno'
con 'tarde ingresos puesto-2' 'tarde puesto-2'; rechaza semana 'un dato de menos' 'tiene que llevar'
con 'nunca ingresos bibliobus' 'nunca ingresos bibliobus
nunca ingresos bibliobus'; rechaza semana 'una clave repetida' 'está dos veces'
con T07 T02:30; rechaza semana 'una hora con minutos' 'revisá hasta'
con nunca nunca; acepta semana 'las respuestas de la solución, otra vez'

echo '== parte 6: treinta y una rondas, resueltas con las consultas de la clase'
mv trabajo ronda-3
# En un solo proceso, para no tardar: arma cada ronda, la resuelve con SQL y la pasa por revisar.py.
python3 - <<'PY'
import contextlib
import io
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, ".")
import revisar
import semana
huecos = Path("huecos.sql").read_text(encoding="utf-8").replace(" AND e.equipo <> 'bibliobus'", "")
quietas = Path("tranquilas.sql").read_text(encoding="utf-8")
def tramo(filas):
    if not filas:
        return ["ninguno"]
    fin = datetime.strptime(filas[-1][2], "%Y-%m-%dT%H") + timedelta(hours=1)
    return [*filas[0][:3], f"{fin:%Y-%m-%dT%H}"]
def resolver(base):
    con = sqlite3.connect(base)
    def leer(sql):
        return con.execute(sql).fetchall()
    nunca = leer("SELECT fuente, equipo FROM esperados EXCEPT SELECT fuente, equipo FROM eventos")
    tarde = leer("""SELECT DISTINCT fuente, equipo, substr(hora, 1, 13) FROM eventos WHERE repite IS NULL
                    AND (julianday(hora_llegada) - julianday(hora)) * 24 > 2 ORDER BY 3""")
    repetido = leer("""SELECT fuente, equipo, substr(hora, 1, 13), COUNT(*) FROM eventos
                       WHERE repite IS NOT NULL GROUP BY 1, 2, 3""")
    datos = {"nunca": nunca[0] if nunca else ["ninguno"], "sin-datos": tramo([f for f in leer(huecos) if f[:2] not in nunca]),
             "tranquilas": tramo(leer(quietas)), "tarde": tramo(tarde), "repetido": repetido[0] if repetido else ["ninguno"]}
    con.close()
    return datos
def pasa(carpeta, datos):
    renglones = (" ".join(map(str, (clave, *valor))) + "\n" for clave, valor in datos.items())
    (carpeta / "otra.txt").write_text("".join(renglones), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()) as salida:
        bien = revisar.revisar("Otra semana", carpeta / "otra.txt", carpeta / "otra.db")
    return bien, salida.getvalue()
ausentes = 0
for ronda in [*range(100, 130), 3]:
    carpeta = Path(f"ronda-{ronda}")
    if ronda != 3:
        carpeta.mkdir()
        semana.guardar(carpeta / "otra.db", ronda)
    datos = resolver(carpeta / "otra.db")
    ausentes += ["ninguno"] in datos.values()
    for clave, valor in datos.items():  # con cualquiera de las cinco cambiada, no pasa
        otro = ["ninguno"] if valor != ["ninguno"] else ["ingresos", "archivos", "2026-11-09T02", "2026-11-09T07"][:len(revisar.CAMPOS[clave])]
        bien, salida = pasa(carpeta, {**datos, clave: otro})
        assert not bien and salida.startswith(f"Otra semana, {clave}:") and salida.count("\n") == 1, (ronda, clave, salida)
    bien, salida = pasa(carpeta, datos)
    assert bien, (ronda, salida)
assert 5 < ausentes < 31, ausentes
print("31 rondas resueltas,", ausentes, "con un problema de menos; con una respuesta cambiada, ninguna pasa.")
PY
cat ronda-3/otra.txt
TRABAJO=ronda-3 bash check.sh > caso 2>&1 || { cat caso; falla 'no aceptó las dos semanas juntas'; }

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/01-que-puede-contestar
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import re
import subprocess
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(base, consulta):
    return subprocess.run([sys.executable, "consultar.py", f"ronda-3/{base}.db", consulta],
                          capture_output=True, text=True, check=True).stdout.strip()
Path("o.sql").write_text(Path("huecos.sql").read_text(encoding="utf-8").replace("bibliobus", "puesto-1"), encoding="utf-8")
esperadas = [sale("semana", c) for c in ("consultas/cuenta.sql", "huecos.sql", "tranquilas.sql", "consultas/demora.sql", "viernes.sql")]
esperadas += [sale("otra", c) for c in ("consultas/cuenta.sql", "o.sql", "tranquilas.sql", "consultas/demora.sql")]
otra = Path("ronda-3/otra.txt").read_text(encoding="utf-8").strip()
for lengua in ("", ".en"):
    practica, solucion = ((clase / f"{n}{lengua}.md").read_text(encoding="utf-8") for n in ("practica", "solucion-practica"))
    # Cada consulta escrita en la consigna se corre tal cual: su salida tiene que estar entre las publicadas.
    escritas = re.findall(r'python3 consultar\.py trabajo/semana\.db "(SELECT [^"]+)"', practica)
    assert len(escritas) == 3, (lengua, len(escritas))
    for texto in esperadas + [sale("semana", c) for c in escritas]:
        assert texto in practica, (lengua, texto)
    # La consulta completa de la solución es la que corrió arriba.
    sql = re.search(r"```sql\n(   SELECT e\.fuente.*?)```", solucion, re.S)[1]
    assert sale("semana", sql) == esperadas[1], lengua
    tardias = re.search(r"```sql\n(  SELECT substr.*?)```", solucion, re.S)[1]
    assert sale("semana", tardias) in practica, lengua
    assert otra in solucion, lengua
    # Las cuentas de las seis respuestas.
    for consulta, valor in (
        ("SELECT COUNT(*) FROM eventos WHERE fuente='agente' AND accion='señal' AND hora LIKE '2026-11-10%'", "24"),
        ("SELECT COUNT(*) FROM eventos WHERE accion='sudo' AND equipo IN ('puesto-1','puesto-2','bibliobus')", "3"),
        ("SELECT COUNT(*) FROM eventos WHERE objeto='libros/1482' AND hora < '2026-11-13'", "2"),
        ("SELECT COUNT(*) FROM eventos WHERE objeto='198.51.100.7:443' AND hora LIKE '2026-11-13%' AND repite IS NULL", "7"),
        ("SELECT COUNT(*) FROM eventos WHERE equipo='puesto-2' AND accion='ingreso' AND hora BETWEEN '2026-11-13T14' AND '2026-11-13T18'", "3")):
        assert sale("semana", consulta).split()[1] == valor, consulta
print("Las consultas y las salidas de la práctica y la solución coinciden, en los dos idiomas.")
PY
fi
echo 'Todo bien.'
