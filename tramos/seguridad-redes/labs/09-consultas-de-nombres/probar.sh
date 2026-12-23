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
# acepta|rechaza PARTE QUE [TEXTO]: corre check.sh y mira cómo sale.
caso=caso
acepta() { bash check.sh "$1" > "$caso" 2>&1 || { cat "$caso"; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > "$caso" 2>&1; then falla "aceptó: $2"; fi; tiene "$caso" "$3"; }
# poner CLAVE RESPUESTA: escribe un renglón de respuestas.txt.
poner() {
    python3 - "$@" <<'PY'
import os
import sys
from pathlib import Path
clave, respuesta = sys.argv[1:]
archivo = Path(os.environ.get("TRABAJO", "trabajo")) / "respuestas.txt"
renglones = archivo.read_text(encoding="utf-8").splitlines()
lugares = [n for n, r in enumerate(renglones) if r.split() and r.split()[0].rstrip(":") == clave]
assert len(lugares) == 1, clave
renglones[lugares[0]] = f"{clave} {respuesta}"
archivo.write_text("\n".join(renglones) + "\n", encoding="utf-8")
PY
}
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version

echo '== las dos series salen de rondas.py'
mkdir "$tmp/series"
python3 rondas.py "$tmp/series"
for archivo in "$tmp"/series/*; do cmp "$archivo" "datos/${archivo##*/}"; done

cp -R datos registros.py rondas.py revisar.py preparar.sh check.sh "$tmp"
cd "$tmp"

echo '== lo que se lee'
for archivo in consultas prestamos flujos; do python3 registros.py mostrar "datos/$archivo.csv"; done
python3 registros.py mostrar datos/flujos.csv 10.7.1.34
if python3 registros.py mostrar datos/flujos.csv 10.7.1.3 2> caso; then falla 'una dirección a medias trajo renglones'; fi
for serie in rafaga largos; do python3 registros.py resumir "datos/$serie.csv"; done

echo '== parte 2: los siete cruces'
bash preparar.sh 3
rechaza todo 'una ronda sin responder' 'C05: falta.'
poner C05 'P3 203.0.113.80 F07 con'
poner C01 'P2 198.51.100.21 F01 con'
poner C07 'P1 203.0.113.80 ninguno'
poner C09 'P4 192.0.2.77 F19 sin'
poner C10 'P3 ninguna ninguno'
poner C11 'P6 192.0.2.44 F22 con'
poner C14 'P2 198.51.100.90 ninguno'
acepta cruces 'la solución'
cp trabajo/respuestas.txt solucion
# Otras maneras de escribir lo mismo.
poner C05 ': f7, p03, with, 203.0.113.80:443'; acepta cruces 'otro orden, en inglés, con puerto'
poner C05 'p3 -> 203.0.113.80 -> F07 -> con'; acepta cruces 'con flechas'
poner C01 'P2 198.51.100.20 F09 con'; acepta cruces 'una conexión posterior con la otra dirección'
poner C01 'P2 198.51.100.20 198.51.100.21 F01 con'; acepta cruces 'las dos direcciones recibidas'
poner C07 'P1 203.0.113.80 none sin'; acepta cruces 'sin flujo y sin vuelta'
poner C10 'P3 - -'; acepta cruces 'rayas en lugar de ninguna'
# no CLAVE RESPUESTA QUE TEXTO: esa respuesta no tiene que pasar.
no() { cp solucion trabajo/respuestas.txt; poner "$1" "$2"; rechaza cruces "$3" "$4"; }
no C05 'P6 203.0.113.80 F07 con' 'el equipo de la tarde' 'C05: revisá el préstamo'
no C05 'P3 203.0.113.80 F08 con' 'la vuelta en lugar de la ida' 'Ese es la vuelta'
no C05 'P3 203.0.113.80 F07 sin' 'la vuelta mal leída' 'C05: revisá la vuelta'
no C05 'P3 203.0.113.80 F07' 'sin decir si hay vuelta' 'C05: revisá la vuelta'
no C05 'P3 203.0.113.80 F11 con' 'el flujo de otro equipo' 'C05: revisá el flujo'
no C05 'P3 203.0.113.80 ninguno' 'negar un flujo que está' 'C05: revisá el flujo'
no C05 'P3 F07 con' 'sin la dirección' 'C05: revisá la dirección'
no C01 'P2 198.51.100.20 F01 con' 'la otra dirección de la respuesta' 'más de una'
no C07 'P1 203.0.113.80 F15 con' 'la conexión de otro equipo' 'C07: revisá el flujo'
no C07 'P1 203.0.113.80' 'no decir nada del flujo' 'escribí «ninguno»'
no C09 'P4 192.0.2.77 F19 con' 'una vuelta que no está' 'C09: revisá la vuelta'
no C10 'P6 ninguna ninguno' 'el equipo que tuvo la dirección después' 'C10: revisá el préstamo'
no C10 'P3 10.7.2.20 ninguno' 'una dirección que no se recibió' 'C10: revisá la dirección'
no C11 'P6 192.0.2.44 F03 con' 'un flujo anterior a la consulta' 'C11: revisá el flujo'
no C11 'P3 192.0.2.44 F22 con' 'el equipo de la mañana' 'C11: revisá el préstamo'
no C14 'P2 198.51.100.90 F26 con' 'la conexión de despacho' 'C14: revisá el flujo'
no C14 'P2 tal vez' 'algo que no se entiende' 'C14: no entiendo'
cp solucion trabajo/respuestas.txt

echo '== partes 4 y 5: flujos sueltos y series'
poner sueltos 'F13 F15 F20'; acepta sueltos 'la solución'
poner sueltos ': f15, F13, F20, F14, F16, F21'; acepta sueltos 'con las vueltas anotadas'
poner sueltos 'F13 F15'; rechaza sueltos 'uno de menos' 'hay 1 más'
poner sueltos 'F09 F13 F15 F20'; rechaza sueltos 'uno explicado por una consulta de antes' 'F09: ese equipo ya había recibido'
poner sueltos 'F13 F15 F20'
poner rafaga P6; poner largos P1; acepta series 'la solución'
poner rafaga P3; rechaza series 'el equipo de la mañana' 'rafaga: revisá'
poner rafaga P6

echo '== parte 3: la línea de tiempo'
cat > linea <<'CSV'
hora,registro,que_muestra
01:10:04,P1,agente tiene 10.7.1.40 hasta la noche
10:52:48,P3,"reparto recibe 10.7.1.34, y la tiene hasta las 15:31:05"
11:20:02,C05,"10.7.1.34, que es reparto, pregunta por premio-sifones.example"
11:20:03,F07,reparto le manda 18 paquetes a esa dirección
11:20:03,F08,vuelven 22 paquetes
12:40:15,C07,agente pregunta por el mismo nombre
16:10:12,P6,10.7.1.34 pasa a tablet-ventas
CSV
cp linea trabajo/linea.csv; acepta linea 'la solución'
bash check.sh linea
sed -e 's/^\([0-9:]*\),/2026-11-18T\1.500Z;/' -e 's/;\([A-Z0-9]*\),/;\1;/' linea > trabajo/linea.csv
sed -i.bak 's/\.500Z/Z/' trabajo/linea.csv; rm trabajo/linea.csv.bak
acepta linea 'con fecha y punto y coma'
{ sed -n 1,3p linea; echo '15:31:05,p03,termina el préstamo'; } > trabajo/linea.csv
rechaza linea 'faltan pasos' 'de quién era 10.7.1.34 cuando llegó el aviso'
{ sed '/P3/d;/P6/d' linea; echo '15:31:05,P3,termina el préstamo de reparto'; tail -1 linea; } > trabajo/linea.csv
acepta linea 'el préstamo citado por su final'
sed 's/^10:52:48/07:52:48/' linea > trabajo/linea.csv; rechaza linea 'la hora local' 'pasaste a UTC'
sed '/F08/d' linea > trabajo/linea.csv; rechaza linea 'sin la vuelta' 'volvió algo'
sed 's/^\(12:40:15,C07,\).*/\1/' linea > trabajo/linea.csv; rechaza linea 'un renglón sin explicar' 'falta escribir qué muestra'
{ sed -n 1p linea; sed -n 5p linea; sed -n 4p linea; sed -n 3p linea; } > trabajo/linea.csv; rechaza linea 'fuera de orden' 'fuera de orden'
cp linea trabajo/linea.csv

echo '== parte 2: las rondas'
# Resuelve cada ronda leyendo solo los archivos, por otro camino que revisar.py, y prueba que lo cambiado no pase.
resolver() {
    python3 - "$1" <<'PY'
import csv
import sys
from datetime import datetime, timedelta
from pathlib import Path
sys.path.insert(0, ".")
import rondas
carpeta = Path(sys.argv[1])
def abrir(n):
    return list(csv.DictReader(open(carpeta / "ronda" / f"{n}.csv", encoding="utf-8")))
consultas, prestamos, flujos = map(abrir, ("consultas", "prestamos", "flujos"))
def a_utc(local):  # suma tres horas a mano
    return (datetime.fromisoformat(local[:19]) + timedelta(hours=3)).isoformat()
situaciones = rondas.ronda(int((carpeta / "numero.txt").read_text()))[3]
assert len(situaciones) == 5 and "otro-turno" in situaciones.values()
salida = []
for c in consultas:
    if c["id"] not in situaciones:
        continue
    p, = [p for p in prestamos if p["direccion"] == c["cliente"] and a_utc(p["inicio"]) <= c["hora"][:19] < a_utc(p["fin"])]
    ida = [f for f in flujos if f["inicio"] >= c["hora"] and f["origen"] == c["cliente"] and f["destino"] in c["respuestas"].split()]
    situacion = situaciones[c["id"]]
    assert bool(ida) == (situacion in ("con", "sin", "varias")), (c, situacion)
    if ida:
        f, = ida
        vuelta = any(g["origen"] == f["destino"] and g["puerto_destino"] == f["puerto_origen"] for g in flujos)
        assert vuelta == (situacion != "sin")
        r = f"{p['id']} {f['destino']} {f['id']} {'con' if vuelta else 'sin'}"
    elif c["respuestas"]:
        r = f"{p['id']} {c['respuestas'].split()[0]} ninguno"
        assert any(f["destino"] == c["respuestas"] for f in flujos)  # la trampa: otro fue a esa dirección
    else:
        r = f"{p['id']} ninguna ninguno"
    salida.append(f"{c['id']} {r}")
texto = (carpeta / "respuestas.txt").read_text(encoding="utf-8").splitlines()
hechas = {s.split()[0]: s for s in salida}
(carpeta / "respuestas.txt").write_text("\n".join(hechas.get(r, r) for r in texto) + "\n", encoding="utf-8")
if carpeta.name == "ronda-3":
    print("ronda 3:", *(f"{s}   ({situaciones[s.split()[0]]})" for s in salida), sep="\n")
PY
}
mv trabajo ronda-3
probar_ronda() {
    export TRABAJO=ronda-$1
    caso=$TRABAJO/caso
    [[ -d $TRABAJO ]] || bash preparar.sh "$1" > /dev/null
    resolver "$TRABAJO"
    acepta ronda "la ronda $1"
    cp "$TRABAJO/respuestas.txt" "$TRABAJO/bien"
    # Con otro préstamo en una sola respuesta, no pasa.
    python3 - "$TRABAJO/respuestas.txt" <<'PY'
import re
import sys
texto = open(sys.argv[1], encoding="utf-8").read()
nuevo = re.sub(r"^(C1\d\d P)(\d+)", lambda m: m[1] + ("101" if m[2] == "109" else str(int(m[2]) + 1)), texto, count=1, flags=re.M)
assert nuevo != texto
open(sys.argv[1], "w", encoding="utf-8").write(nuevo)
PY
    rechaza ronda "otro préstamo en la ronda $1" 'revisá el préstamo'
    sed -e 's/ con$/ sin/;t' -e 's/^\(C1.*\) ninguno$/\1 F101 con/' "$TRABAJO/bien" > "$TRABAJO/respuestas.txt"
    rechaza ronda "vueltas y flujos cambiados en la ronda $1" 'todavía no coincide'
    cp "$TRABAJO/bien" "$TRABAJO/respuestas.txt"
}
# Cuatro tandas a la vez: cada ronda usa solo su carpeta.
tandas=()
for tanda in 0 1 2 3; do
    ( for numero in 3 $(seq 100 159); do
        if (( numero % 4 == tanda )); then probar_ronda "$numero"; fi
    done ) &
    tandas+=($!)
done
for tanda in "${tandas[@]}"; do wait "$tanda" || falla 'una tanda de rondas'; done
hechas=$(find . -path './ronda-*/bien' | wc -l | tr -d ' ')
[[ $hechas == 61 ]] || falla "se probaron $hechas rondas y son 61"
export TRABAJO=ronda-3
bash check.sh
echo '61 rondas resueltas; con una respuesta cambiada, ninguna pasa.'
if bash preparar.sh 3 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/09-consultas-de-nombres
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import subprocess
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(*args):
    return subprocess.run([sys.executable, "registros.py", *args], capture_output=True, text=True, check=True).stdout.strip()
for lengua in ("", ".en"):
    practica = (clase / f"practica{lengua}.md").read_text(encoding="utf-8")
    pedidos = [("mostrar", f"datos/{a}.csv") for a in ("consultas", "prestamos", "flujos")]
    pedidos += [("resumir", f"datos/{a}.csv") for a in ("rafaga", "largos")]
    pedidos += [("mostrar", f"ronda-3/ronda/{a}.csv") for a in ("consultas", "prestamos", "flujos")]
    for args in pedidos:
        assert sale(*args) in practica, (lengua, args)
    for a in ("rafaga", "largos"):
        assert "\n".join(sale("mostrar", f"datos/{a}.csv").splitlines()[:5]) in practica, (lengua, a)
    solucion = (clase / f"solucion-practica{lengua}.md").read_text(encoding="utf-8")
    for r in Path("ronda-3/respuestas.txt").read_text(encoding="utf-8").splitlines():
        if r and not r.startswith("#"):
            assert r in solucion, (lengua, r)
print("Las salidas de la práctica y de la solución coinciden, en los dos idiomas.")
PY
fi
echo 'Todo bien.'
