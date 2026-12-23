#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
# Con «guardar», rehace guardado/ antes de comparar.
set -euo pipefail
cd "$(dirname "$0")"
lab=$PWD
guardar=${1:-}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; }
# poner ARCHIVO CLAVE VALOR: completa un renglón «clave: valor».
poner() {
    python3 - "$@" <<'PY'
import sys
archivo, clave, valor = sys.argv[1:]
renglones = open(archivo, encoding="utf-8").read().splitlines()
lugares = [n for n, r in enumerate(renglones) if r.startswith(clave + ":")]
assert len(lugares) == 1, clave
renglones[lugares[0]] = f"{clave}: {valor}"
open(archivo, "w", encoding="utf-8").write("\n".join(renglones) + "\n")
PY
}
resp() { poner trabajo/respuestas.txt "$@"; }
# decidir QUE: completa muestra.csv con otra consulta, sin usar la lista de generar.py.
decidir() {
    python3 - "$1" <<'PY'
import csv
import sqlite3
import sys
que = sys.argv[1]
con = sqlite3.connect("trabajo/registros.db")
cubiertas = {f[0] for f in con.execute("""
    SELECT a.id FROM alertas a JOIN eventos e ON e.id = a.evento
    WHERE EXISTS (SELECT 1 FROM tareas t WHERE t.cuenta = e.actor AND t.equipo = e.equipo
                  AND t.desde <= e.hora AND e.hora < t.hasta AND t.anotada < e.hora)""")}
filas = list(csv.reader(open("trabajo/muestra.csv", encoding="utf-8")))
for n, f in enumerate(filas[1:]):
    f[1] = "no" if f[0] in cubiertas else "util"
    if que == "variado":
        f[1] = {"no": ["No", "inútil", "not useful"], "util": ["útil", "Sí", "useful"]}[f[1]][n % 3]
    if que == "dudas" and n < 3:
        f[1] = "duda"
    f[2] = "con coma, entre comillas"
csv.writer(open("trabajo/muestra.csv", "w", encoding="utf-8", newline="")).writerows(filas)
print(sum(f[0] not in cubiertas for f in filas[1:]))
PY
}
export PYTHONDONTWRITEBYTECODE=1
unset TRABAJO

uname -sm
python3 -c 'import sqlite3, sys; print("Python", sys.version.split()[0], "SQLite", sqlite3.sqlite_version)'
cp -R ./*.py ./*.sql preparar.sh check.sh "$tmp"
cd "$tmp"

echo '== partes 2 y 3'
bash preparar.sh 16
if bash preparar.sh 16 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi
rechaza todo 'una ronda sin responder' 'alertas_dia: falta.'
rechaza dia 'cuenta.py sin completar' 'revisá «inutiles»'
if bash check.sh abrir > caso 2>&1; then falla 'abrió la lista sin respuestas'; fi
tiene caso 'ya no podés predecir'
if grep -q 'lista completa' caso; then falla 'mostró la lista'; fi
sed -i.bak -e 's/utiles = 0  #/utiles = problemas * avisa_problema  #/' \
    -e 's/inutiles = 0  #/inutiles = normales * avisa_normal  #/' \
    -e 's/perdidos = 0  #/perdidos = problemas - utiles  #/' trabajo/cuenta.py
# El primer cambio alcanza también a «inutiles»: se escribe de nuevo.
sed -i.bak 's/^    inutiles = .*/    inutiles = normales * avisa_normal/' trabajo/cuenta.py
python3 trabajo/cuenta.py | tee cuenta.txt
resp prediccion_dia 'unas 90 de cada 100'
resp alertas_dia 403,5; resp utiles_dia 3.6; acepta dia 'la solución'
resp alertas_dia 404; resp utiles_dia 4; acepta dia 'redondeada'
resp alertas_dia 400; rechaza dia 'sin sumar las útiles' 'alertas_dia: revisalo'
resp alertas_dia 404; resp utiles_dia 90; rechaza dia 'las del ensayo' 'utiles_dia: revisalo'
resp alertas_dia '3,6 + 399,9 = 403,5'; resp utiles_dia '3,6 (unas 4)'; acepta dia 'con la cuenta a la vista'
resp utiles_dia '4 × 0,9 = 3,6'; acepta dia 'con la cuenta a la vista'
resp utiles_dia '100 × 0,9 = 90'; rechaza dia 'la cuenta del ensayo' 'utiles_dia: revisalo'
resp utiles_dia '90 (3,6)'; rechaza dia 'el dato bueno entre paréntesis' 'utiles_dia: revisalo'
resp alertas_dia 404
resp utiles_dia 4
cp trabajo/cuenta.py bien.py
sed -i.bak 's/^    inutiles = .*/    inutiles = eventos * avisa_normal/' trabajo/cuenta.py
rechaza dia 'cuenta los problemas como normales' 'revisá «inutiles»'
sed 's/^    inutiles = .*/    inutiles = round(normales * avisa_normal)/' bien.py > trabajo/cuenta.py; acepta dia 'con enteros'
echo 'dia = 3 +' > trabajo/cuenta.py; rechaza dia 'un programa roto' 'cuenta.py: no corre'
cp bien.py trabajo/cuenta.py

python3 consultar.py regla.sql > regla.txt; tiene regla.txt '(400 filas)'
python3 consultar.py "SELECT COUNT(*) AS cambios FROM eventos WHERE accion = 'cambiar' AND repite IS NULL" | tee cambios.txt
if python3 consultar.py 'DELETE FROM eventos' 2> /dev/null; then falla 'dejó borrar'; fi
if python3 consultar.py 'SELECT nada' 2> caso; then falla 'una consulta mala'; fi; tiene caso 'no aceptó'
n=0; for d in util no util util no; do n=$((n + 1)); resp "prueba$n" "$d"; done; acepta prueba 'la solución'
resp prueba4 not\ useful; rechaza prueba 'la tarea de otra cuenta' 'prueba4: mirá a qué cuenta'
resp prueba4 Useful.; acepta prueba 'en inglés'
resp prueba1 'no sé'; rechaza prueba 'algo que no se entiende' 'prueba1: falta'
resp prueba1 útil

echo '== parte 4'
if python3 muestra.py sortear 16 2> caso; then falla 'sorteó sin criterio'; fi; tiene caso 'escribí tu criterio'
rechaza muestra 'sin sorteo' 'Todavía no sorteaste'
poner trabajo/criterio.txt util 'ninguna tarea cumple todo'
poner trabajo/criterio.txt no 'una tarea cumple cuenta, equipo, hora y anotada antes'
poner trabajo/criterio.txt borde '«desde» entra y «hasta» no'
python3 muestra.py sortear 16
if python3 muestra.py sortear 8 2> caso; then falla 'dejó sortear dos veces'; fi; tiene caso 'Ya sorteaste'
python3 muestra.py ver > fichas.txt
python3 muestra.py ver "$(sed -n 2s/,.*//p trabajo/muestra.csv)" > una.txt; tiene fichas.txt "$(head -1 una.txt)"
if python3 muestra.py ver A401 2> /dev/null; then falla 'una alerta que no existe'; fi
cp trabajo/muestra.csv vacia.csv
resp prediccion_muestra 'la mitad'
rechaza muestra 'sin decidir' 'falta la decisión'
utiles=$(decidir bien); cp trabajo/muestra.csv decidida.csv
rechaza muestra 'sin rango' 'rango: falta'
python3 rango.py "$utiles" 40 400 | tee rango.txt
en_alertas=$(sed -n 's/^rango del 95 %: \(.*\) en las 400/\1/p' rango.txt)
en_pct=$(sed -n 's/^en porcentaje:  //p' rango.txt)
resp rango "$en_alertas"; acepta muestra 'el rango en alertas'
resp rango "$en_pct"; acepta muestra 'el rango en porcentaje'
resp rango "${en_pct//,/.}"; acepta muestra 'con punto decimal'
# El mismo rango por volver a muestrear, como en Probabilidad 13.
resp rango "$(python3 - "$utiles" <<'PY'
import random
import sys
k, r = int(sys.argv[1]), random.Random(1)
c = sorted(sum(r.randrange(40) < k for _ in range(40)) for _ in range(1000))
print(f"{c[25] / .4:.1f} % a {c[974] / .4:.1f} %")
PY
)"; acepta muestra 'volviendo a muestrear'
sed -n 's/^rango: //p' trabajo/respuestas.txt
resp rango "$((utiles * 10)) a $((utiles * 10))"; rechaza muestra 'sin rango, solo la proporción' 'no sale de tu muestra'
resp rango "$(python3 rango.py $((utiles * 10)) 400 | sed -n 's/.*%: //p')"; rechaza muestra 'como si se hubieran decidido las 400' 'no sale de tu muestra'
resp rango "$en_alertas en las 400"; acepta muestra 'como lo muestra rango.py'
resp rango "${en_alertas/ a / to } in the 400"; acepta muestra 'en inglés, con el total'
resp rango "$en_alertas ($en_pct)"; acepta muestra 'de las dos formas'
resp rango "$en_alertas = $en_pct"; acepta muestra 'de las dos formas, con igual'
resp rango "200 a 300 ($en_alertas)"; rechaza muestra 'el rango bueno entre paréntesis' 'no sale de tu muestra'
resp rango "$en_alertas"
sed 5d decidida.csv > trabajo/muestra.csv; rechaza muestra 'una difícil afuera' 'hay 39 alertas'
{ cat decidida.csv; sed -n 2p decidida.csv; } > trabajo/muestra.csv; rechaza muestra 'una repetida' 'está dos veces'
cp vacia.csv trabajo/muestra.csv; decidir variado > /dev/null; acepta muestra 'otras palabras'
sed -e 's/"con coma, entre comillas"/x/' -e 's/,/;/g' decidida.csv > trabajo/muestra.csv; acepta muestra 'con punto y coma'
cp vacia.csv trabajo/muestra.csv; decidir dudas > /dev/null
python3 - <<'PY'
import csv
import sys
sys.path.insert(0, ".")
import rango
d = [f[1] for f in csv.reader(open("trabajo/muestra.csv", encoding="utf-8"))][1:]
u, q = d.count("util"), d.count("duda")
assert q == 3
texto = open("trabajo/respuestas.txt", encoding="utf-8").read().splitlines()
nuevo = f"rango: {rango.rango(u, 40, 400)[0]} a {rango.rango(u + q, 40, 400)[1]}"
open("trabajo/respuestas.txt", "w", encoding="utf-8").write("\n".join(nuevo if r.startswith("rango:") else r for r in texto) + "\n")
PY
acepta muestra 'con tres dudas'
cp decidida.csv trabajo/muestra.csv; resp rango "$en_alertas"

echo '== parte 5'
python3 consultar.py regla.sql ensayo > puestos.txt; tiene puestos.txt '(30 filas)'
python3 rango.py 0 30 | tee tope.txt
resp prediccion_puestos 'uno o dos'; resp puestos_avisados '30 de 30'
for tope in '9,5 %' '10%' '0.095' '3/30' '1 de cada 10' '9.5' '3 ÷ 30' '3 ÷ 30 = 10 %' '3/30 = 10 %' '3/30 = 0,1 = 10%' '3 ÷ 30 ≈ 10 %' '10 % (3 ÷ 30)' '10 % = 3/30' '(9,5 %)'; do resp tope "$tope"; acepta puestos "tope $tope"; done
for tope in '0 %' '3 %' '30' '100 %' '3 ÷ 30 = 1 %' '3/30 = 100 %' '3 ÷ 30 = 30 %' '0 % (el tope es 10 %)'; do resp tope "$tope"; rechaza puestos "tope $tope" 'tope: es el porcentaje'; done
resp tope '10 %'; resp puestos_avisados 29; rechaza puestos 'uno de menos' 'puestos_avisados'
resp puestos_avisados '30 (el 100 %)'; acepta puestos 'con una aclaración'
resp puestos_avisados '29 (de 30)'; rechaza puestos 'uno de menos, con el total' 'puestos_avisados'
resp puestos_avisados 30

echo '== parte 6'
bash check.sh
bash check.sh abrir | tee abrir.txt
tiene abrir.txt 'Tus 40 decisiones coinciden'
{ sed '$d' abrir.txt | sed '$d'; echo; echo '== Las 40 de la muestra, con su motivo'
  python3 - <<'PY'
import csv
lista = {f["alerta"]: f for f in csv.DictReader(open("trabajo/lista-completa.csv", encoding="utf-8"))}
assert len(lista) == 400
for f in list(csv.reader(open("trabajo/muestra.csv", encoding="utf-8")))[1:]:
    print(f"{f[0]}  {lista[f[0]]['decision']:<4}  {lista[f[0]]['motivo']}")
PY
} > final.txt
python3 - <<'PY'
texto = open("trabajo/muestra.csv", encoding="utf-8").read()
open("trabajo/muestra.csv", "w", encoding="utf-8").write(texto.replace(",no,", ",util,", 1))
PY
resp rango "$(python3 rango.py $((utiles + 1)) 40 400 | sed -n 's/^rango del 95 %: \(.*\) en las 400/\1/p')"
bash check.sh abrir > caso; tiene caso 'pusiste «util», y en la lista es «no»'; tiene caso 'Con las decisiones de la lista'

echo '== 30 rondas: la lista, contra otra consulta'
python3 - <<'PY'
import shutil
import sqlite3
import sys
from pathlib import Path
sys.path.insert(0, ".")
import generar
import rango
contiene = 0
for numero in range(30):
    carpeta = Path(f"ronda-{numero}")
    carpeta.mkdir()
    generar.armar(numero, carpeta)
    lista, problemas = generar.verdad(numero)
    con = sqlite3.connect(carpeta / "registros.db")
    sin_tarea = """NOT EXISTS (SELECT 1 FROM tareas t WHERE t.cuenta = e.actor AND t.equipo = e.equipo
                   AND t.desde <= e.hora AND e.hora < t.hasta AND t.anotada < e.hora)"""
    utiles = {f[0] for f in con.execute(f"SELECT a.id FROM alertas a JOIN eventos e ON e.id = a.evento WHERE {sin_tarea}")}
    assert len(lista) == 400 == con.execute("SELECT COUNT(*) FROM alertas").fetchone()[0], numero
    assert utiles == {a for a, (_, util, _) in lista.items() if util}, numero
    assert dict(con.execute("SELECT id, evento FROM alertas")) == {a: e["id"] for a, (e, _, _) in lista.items()}, numero
    noche = {f[0] for f in con.execute(f"""SELECT id FROM eventos e WHERE accion = 'cambiar' AND repite IS NULL
             AND (substr(hora, 12, 2) < '11' OR substr(hora, 12, 2) >= '23') AND {sin_tarea}""")}
    dia = {f[0] for f in con.execute("""SELECT id FROM eventos WHERE accion = 'cambiar' AND repite IS NULL
           AND substr(hora, 12, 2) BETWEEN '11' AND '22'
           AND ((actor = 'asistente-catalogo' AND objeto NOT LIKE 'libros/%') OR actor = 'copias')""")}
    for clase, ids in (("noche", noche), ("dia", dia)):
        assert ids == {e["id"] for e, _ in problemas if e["problema"] == clase}, (numero, clase)
    perdidos = len(noche) - len(utiles)
    assert 48 <= len(utiles) <= 108 and 1 <= perdidos <= 5 and perdidos / len(noche) < 0.095, numero
    ensayo = sqlite3.connect(carpeta / "ensayo.db")
    assert ensayo.execute(f"SELECT COUNT(*) FROM alertas a JOIN eventos e ON e.id = a.evento WHERE {sin_tarea}").fetchone()[0] == 30, numero
    con.close(); ensayo.close(); shutil.rmtree(carpeta)

# Cuántas veces acierta el rango, contado exacto para cada total posible de la clase.
rangos = [rango.rango(k, 40, 400) for k in range(41)]
acierta = [sum(rango.de_un_total(k, 40, 400, K) for k in range(41) if rangos[k][0] <= K <= rangos[k][1]) for K in range(48, 109)]
assert min(acierta) >= 0.95
print(f"Las 30 listas coinciden. El rango contiene el valor real entre el {100 * min(acierta):.1f} % y el {100 * max(acierta):.1f} % de los sorteos.")
PY

echo '== lo que publica la clase es lo que sale'
if [[ $guardar == guardar ]]; then mkdir -p "$lab/guardado"; cp fichas.txt puestos.txt final.txt "$lab/guardado"; fi
for archivo in fichas puestos final; do cmp "$archivo.txt" "$lab/guardado/$archivo.txt" || falla "guardado/$archivo.txt"; done
clase=$lab/../../clases/07-medir-una-deteccion
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import re
import subprocess
import sys
from pathlib import Path
clase = Path(sys.argv[1])
textos = {a.name: a.read_text(encoding="utf-8") for a in clase.glob("*.md")}
for lengua in ("", ".en"):
    for archivo in ("cuenta.txt", "cambios.txt", "rango.txt", "tope.txt"):
        assert Path(archivo).read_text(encoding="utf-8").strip() in textos[f"solucion-practica{lengua}.md"], (lengua, archivo)
    assert Path("abrir.txt").read_text(encoding="utf-8").split("\n\nLas 400")[0] in textos[f"solucion-practica{lengua}.md"], lengua
# Cada «$ python3 rango.py …» de la clase muestra justo lo que sale.
vistos = 0
for nombre, texto in textos.items():
    for args, salida in re.findall(r"^\$ python3 rango\.py ([\d ]+)\n((?:[^$`\n].*\n)+)", texto, re.M):
        sale = subprocess.run([sys.executable, "rango.py", *args.split()], capture_output=True, text=True, check=True).stdout
        assert sale == salida, (nombre, args)
        vistos += 1
assert vistos >= 6, vistos
print(f"Las salidas de la clase coinciden, en los dos idiomas ({vistos} de rango.py).")
PY
fi
echo 'Todo bien.'
