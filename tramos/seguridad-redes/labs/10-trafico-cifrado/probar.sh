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
# acepta|rechaza QUE CASO [TEXTO]: corre check.sh y mira cómo sale.
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; echo "acepta: $2"; }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; echo "rechaza: $2"; }
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version
cp -R datos registros.py revisar.py rondas.py preparar.sh check.sh "$tmp"
cd "$tmp"

echo '== parte 1: los registros'
for archivo in flujos dns tls proxy equipo; do python3 registros.py mostrar "datos/$archivo.csv"; done
python3 registros.py buscar datos 10.12.1.22 | tee caso
[[ $(grep -c 10.12.1.22 caso) == 3 ]] || falla 'buscar tenía que traer F03, F04 y T02'
if python3 registros.py mostrar datos/no-esta.csv 2> caso; then falla 'mostró un archivo que no está'; fi
tiene caso 'No puedo abrir'

echo '== los registros son coherentes entre sí'
python3 - <<'PY'
import csv
from pathlib import Path
def leer(n): return list(csv.DictReader(open(f"datos/{n}.csv", encoding="utf-8")))
flujos = leer("flujos")
conexion = {(f["origen"], f["puerto_origen"], f["destino"], f["puerto_destino"]): f for f in flujos}
for f in flujos:  # cada ida tiene su vuelta, y ningún paquete pasa de 1500 bytes
    assert (f["destino"], f["puerto_destino"], f["origen"], f["puerto_origen"]) in conexion, f
    assert 52 <= int(f["bytes"]) / int(f["paquetes"]) <= 1500, f
    assert f["inicio"] < f["fin"], f
for t in leer("tls"):
    f = conexion[t["origen"], t["puerto_origen"], t["destino"], t["puerto_destino"]]
    assert f["inicio"] < t["hora"] < f["fin"], t
for d in leer("dns"):
    f = next(f for f in flujos if f["origen"] == d["cliente"] and f["destino"] == d["respuestas"])
    assert d["hora"] < f["inicio"], d
datos = int(flujos[8]["bytes"]) - 52 * int(flujos[8]["paquetes"])
print("F09: datos sin cabeceras de IP y TCP:", datos, "| el archivo:", 2340112, "| diferencia:", datos - 2340112)
assert 3000 < datos - 2340112 < 10000
assert int(flujos[0]["bytes"]) > 4 * 1024 * 1024
PY

echo '== parte 2: lo que check.sh acepta y rechaza'
bash preparar.sh 3
rechaza todo 'una hoja sin responder' 'Afirmación 1: falta.'
cat > solucion.txt <<'TXT'
1 | probada | T02 |
2 | compatible | F01 | qué programa mandó eso y qué mandó
3 | compatible | X01 | quién estaba frente al equipo
4 | probada | E02 |
5 | sin evidencia | | qué contenía lo que se mandó
6 | probada | X01 |
7 | compatible | T02 | el nombre que va cifrado
8 | sin evidencia | | el nombre que va cifrado
9 | probada | F01 |
10 | sin evidencia | | la ruta que se pidió
11 | probada | D03 |
12 | compatible | F09 E02 | qué más mandaron los programas del equipo
TXT
# cambiar DE A: la solución con un renglón cambiado. El renglón tiene que estar.
poner() { cp "$1" trabajo/respuestas.txt; }
cambiar() {
    grep -qxF -- "$1" solucion.txt || falla "la solución no tiene «$1»"
    python3 - "$1" "$2" <<'PY'
import sys
de, a = sys.argv[1:]
texto = open("solucion.txt", encoding="utf-8").read().splitlines()
open("trabajo/respuestas.txt", "w", encoding="utf-8").write("\n".join(a if r == de else r for r in texto) + "\n")
PY
}
poner solucion.txt
acepta doce 'la solución'
for linea in F03 F04 'F03 F04' 'T02, F03' 'f3 y f4'; do
    cambiar '1 | probada | T02 |' "1 | probada | $linea |"
    acepta doce "la 1 con «${linea}»"
done
for linea in F09 E01 E02 'D03 T04 F09 F10'; do
    cambiar '12 | compatible | F09 E02 | qué más mandaron los programas del equipo' "12 | compatible | $linea | otra cosa"
    acepta doce "la 12 con «${linea}»"
done
cambiar '2 | compatible | F01 | qué programa mandó eso y qué mandó' '2 | compatible | D01 T01 F01 | un log del equipo'
acepta doce 'la 2 con toda su conexión'
cambiar '8 | sin evidencia | | el nombre que va cifrado' '8 | Sin-evidencia | - | nombre'
acepta doce 'un guion en las líneas y la categoría con guion'
cambiar '8 | sin evidencia | | el nombre que va cifrado' '8 | sin evidencia | T02 | T02 no trae el nombre de adentro'
acepta doce 'una sin evidencia que anota la línea que se miró'
sed 's/sin evidencia/without evidence/;s/probada/Proven/' solucion.txt | sed '1!G;h;$!d' | sed -n '1,12p' > ingles
poner ingles
acepta doce 'en inglés y en otro orden'
sed 's/^/| /' solucion.txt > tabla; poner tabla
acepta doce 'escrita como una tabla'

for caso in '1 | compatible | T02 | algo' '1 | sin evidencia | | algo'; do
    cambiar '1 | probada | T02 |' "$caso"; rechaza doce "$caso" 'Afirmación 1: revisá la categoría'
done
cambiar '1 | probada | T02 |' '1 | probada | |'; rechaza doce 'una probada sin línea' 'falta la línea que la sostiene'
cambiar '1 | probada | T02 |' '1 | probada | F99 |'; rechaza doce 'un registro que no existe' 'no hay ningún registro F99'
cambiar '1 | probada | T02 |' '1 | probada | T02 F01 |'; rechaza doce 'una línea de otra conexión de más' 'F01 es de otra conexión'
cambiar '2 | compatible | F01 | qué programa mandó eso y qué mandó' '2 | probada | F01 |'
rechaza doce 'subir un archivo, probado por el tamaño' 'Afirmación 2: revisá la categoría'
cambiar '2 | compatible | F01 | qué programa mandó eso y qué mandó' '2 | compatible | F02 | algo'
rechaza doce 'la vuelta en lugar de la ida' 'esa línea no alcanza'
cambiar '2 | compatible | F01 | qué programa mandó eso y qué mandó' '2 | compatible | F01 | -'
rechaza doce 'una compatible sin el dato que falta' 'falta escribir qué dato'
cambiar '3 | compatible | X01 | quién estaba frente al equipo' '3 | probada | X01 |'
rechaza doce 'la cuenta tomada por la persona' 'Afirmación 3: revisá la categoría'
cambiar '4 | probada | E02 |' '4 | probada | E01 |'; rechaza doce 'el comienzo de la subida' 'esa línea no alcanza'
cambiar '4 | probada | E02 |' '4 | probada | F09 T04 |'; rechaza doce 'el archivo, probado por el tamaño' 'esa línea no alcanza'
cambiar '5 | sin evidencia | | qué contenía lo que se mandó' '5 | compatible | F01 | qué contenía'
rechaza doce 'el contenido, compatible porque nada lo niega' 'Afirmación 5: revisá la categoría'
cambiar '6 | probada | X01 |' '6 | probada | T03 |'; rechaza doce 'la línea del proxy tomada por la del equipo' 'esa línea no alcanza'
cambiar '7 | compatible | T02 | el nombre que va cifrado' '7 | probada | T02 |'
rechaza doce 'el nombre de afuera tomado por el sitio' 'Afirmación 7: revisá la categoría'
cambiar '9 | probada | F01 |' '9 | probada | F02 |'; rechaza doce 'los bytes de la vuelta' 'esa línea no alcanza'
cambiar '10 | sin evidencia | | la ruta que se pidió' '10 | compatible | X01 | la ruta'
rechaza doce 'una página, compatible con el nombre' 'Afirmación 10: revisá la categoría'
cambiar '12 | compatible | F09 E02 | qué más mandaron los programas del equipo' '12 | probada | F09 E02 |'
rechaza doce 'nada más que ese archivo, probado por el tamaño' 'Afirmación 12: revisá la categoría'
cambiar '9 | probada | F01 |' '1 | probada | T02 |'; rechaza doce 'una afirmación repetida' 'está dos veces'
cambiar '9 | probada | F01 |' '9 probada F01'; rechaza doce 'un renglón sin barras' 'No entiendo este renglón'
cambiar '9 | probada | F01 |' '9 | segura | F01 |'; rechaza doce 'una categoría inventada' 'no entiendo «segura»'

echo '== parte 4: las rondas, resueltas leyendo solo los archivos'
cat > resolver.py <<'PY'
"""Resuelve una ronda con lo que dicen los archivos y las afirmaciones, sin usar rondas.py."""
import csv
import re
import sys
from pathlib import Path
carpeta, modo = Path(sys.argv[1]), sys.argv[2]
t = {n: list(csv.DictReader(open(carpeta / "ronda" / f"{n}.csv", encoding="utf-8")))
     for n in ("flujos", "dns", "tls", "proxy", "equipo")}
sin_tilde = lambda s: s.lower().replace("é", "e")
primeras = [f for f in t["flujos"] if f["origen"].startswith("10.12.1.")]
salida = []
for renglon in (carpeta / "ronda" / "afirmaciones.txt").read_text(encoding="utf-8").splitlines():
    clave, texto = renglon.split(". ", 1)
    entre = re.findall(r"`([^`]+)`", texto)
    terminadas = [e for e in t["equipo"] if e["evento"] == "subida-terminada" and e["equipo"] == entre[0]]
    ip = next(l.split()[0] for l in (carpeta / "ronda" / "equipos.txt").read_text(encoding="utf-8").splitlines()
              if l.split()[1:] == [entre[0]])
    ida = next(f for f in primeras if f["origen"] == ip)
    if "subió un archivo" in texto or "Entre lo que mandó" in texto:
        bien = [e for e in terminadas if len(entre) == 1 or f"archivo={entre[1]} " in e["detalle"]]
        if bien:
            r = "probada", bien[0]["id"]
        else:
            r = ("compatible", ida["id"]) if len(entre) == 1 else ("sin evidencia", "")
    elif "se conectó a" in texto:
        r = "probada", next(f["id"] for f in t["flujos"] if f["origen"] == ip and f["destino"] == entre[1])
    elif "ningún otro sitio" in texto:
        r = "compatible", next(x["id"] for x in t["tls"] if x["origen"] == ip and x["ech"] == "si")
    elif "abrió la página" in texto:
        r = "sin evidencia", ""
    elif "un túnel" in texto:
        r = "probada", next(x["id"] for x in t["proxy"] if x["cliente"] == ip and x["pedido"] == f"{entre[1]}:443")
    else:
        x = [x["id"] for x in t["proxy"] if x["cliente"] == ip and x["cuenta"] == sin_tilde(texto.split()[0])]
        r = ("compatible", x[0]) if x else ("sin evidencia", "")
    salida.append([clave, *r, "" if r[0] == "probada" else "el dato que falta"])
if modo != "bien":  # cambia la categoría de una sola
    n = int(modo)
    salida[n][1:3] = {"probada": ("compatible", salida[n][2]), "compatible": ("probada", salida[n][2]),
                      "sin evidencia": ("compatible", ida["id"])}[salida[n][1]]
    salida[n][3] = "algo"
(carpeta / "respuestas.txt").write_text("\n".join(" | ".join(r) for r in salida) + "\n", encoding="utf-8")
PY
for ronda in 3 $(seq 100 139); do
    export TRABAJO=ronda-$ronda
    bash preparar.sh "$ronda" > /dev/null
    python3 resolver.py "$TRABAJO" bien
    bash check.sh ronda > caso || { cat "$TRABAJO"/ronda/afirmaciones.txt "$TRABAJO/respuestas.txt" caso; falla "no aceptó la ronda $ronda"; }
    if [[ $ronda == 3 ]]; then cp "$TRABAJO/respuestas.txt" ronda3.txt; cat ronda3.txt; fi
    cambiada=$((ronda % 6))
    python3 resolver.py "$TRABAJO" "$cambiada"
    if bash check.sh ronda > caso; then falla "aceptó la ronda $ronda con R$((cambiada + 1)) cambiada"; fi
    tiene caso "Afirmación R$((cambiada + 1)): revisá la categoría"
done
unset TRABAJO
echo '41 rondas resueltas; con una categoría cambiada, ninguna pasa.'
cat solucion.txt ronda3.txt > trabajo/respuestas.txt
bash check.sh
if bash preparar.sh 3 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/10-trafico-cifrado
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import subprocess
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(*args):
    return subprocess.run([sys.executable, "registros.py", *args], capture_output=True, text=True, check=True).stdout.strip()
for lengua in ("", ".en"):
    practica, solucion = ((clase / f"{n}{lengua}.md").read_text(encoding="utf-8") for n in ("practica", "solucion-practica"))
    for carpeta in ("datos", "trabajo/ronda"):
        for nombre in ("flujos", "dns", "tls", "proxy", "equipo"):
            assert sale("mostrar", f"{carpeta}/{nombre}.csv") in practica, (lengua, carpeta, nombre)
    for renglon in Path(f"trabajo/ronda/afirmaciones{lengua}.txt").read_text(encoding="utf-8").splitlines():
        assert renglon in practica, (lengua, renglon)
    # La solución publicada, leída de sus tablas, tiene que pasar.
    traducir = {"proven": "probada", "without evidence": "sin evidencia"}
    filas = [[c.strip() for c in r.strip("|").split("|")] for r in solucion.splitlines() if r.startswith("| ")]
    filas = [f for f in filas if len(f) == 4 and f[0].strip("R").isdigit()]
    assert len(filas) == 18, (lengua, len(filas))
    Path("trabajo/respuestas.txt").write_text(
        "\n".join(" | ".join((f[0], traducir.get(f[1], f[1]), f[2].replace("`", ""), f[3])) for f in filas) + "\n", encoding="utf-8")
    hecho = subprocess.run(["bash", "check.sh"], capture_output=True, text=True)
    assert hecho.returncode == 0, (lengua, hecho.stdout, hecho.stderr)
print("Las tablas de la práctica salen del laboratorio y la solución publicada pasa, en los dos idiomas.")
PY
fi
echo 'Todo bien.'
