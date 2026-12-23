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
# acepta|rechaza QUE [TEXTO]: corre check.sh y mira cómo sale.
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; }
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version

echo '== los datos salen de capturas.py'
mkdir "$tmp/datos"
python3 capturas.py "$tmp/datos"
for archivo in "$tmp"/datos/*; do cmp "$archivo" "datos/${archivo##*/}"; done

cp -R datos flujos.py capturas.py revisar.py preparar.sh check.sh "$tmp"
cd "$tmp"

echo '== lectura 1 y parte 2: mostrar y agrupar'
python3 flujos.py mostrar datos/ejemplo.pcap
python3 flujos.py agrupar datos/ejemplo.pcap 60
python3 flujos.py mostrar datos/captura.pcap
for silencio in 10 30 60 120; do
    echo "-- silencio $silencio"
    python3 flujos.py agrupar datos/captura.pcap "$silencio" 2>&1 | tee "con-$silencio"
done
tiene con-10 '18 flujos, 30 paquetes, 6820 bytes'
tiene con-30 '12 flujos, 30 paquetes, 6820 bytes'
tiene con-60 '10 flujos, 30 paquetes, 6820 bytes'
tiene con-120 '9 flujos, 30 paquetes, 6820 bytes'
if python3 flujos.py agrupar datos/captura.pcap 0 2> caso; then falla 'aceptó un silencio de 0'; fi

echo '== parte 4: el conn.log que escribió Zeek'
# Cada renglón de Zeek junta la ida y la vuelta: tiene que sumar lo mismo que nuestros flujos con 60 segundos.
python3 - <<'PY'
import csv
import json
flujos = list(csv.DictReader(linea for linea in open("con-60", encoding="utf-8") if "," in linea and "paquetes," not in linea
                             or linea.startswith("inicio")))
assert len(flujos) == 10
ida = {(f["origen"], f["puerto_origen"], f["destino"], f["puerto_destino"], f["inicio"][:23]): f for f in flujos}
usados = 0
renglones = [json.loads(linea) for linea in open("datos/conn.log", encoding="utf-8")]
assert len(renglones) == 6
for r in renglones:
    a, b = (r["id.orig_h"], str(r["id.orig_p"])), (r["id.resp_h"], str(r["id.resp_p"]))
    f = ida[a + b + (r["ts"][:23],)]
    assert (int(f["paquetes"]), int(f["bytes"])) == (r["orig_pkts"], r["orig_ip_bytes"]), r
    usados += 1
    vuelta = [v for clave, v in ida.items() if clave[:4] == b + a]
    assert sum(int(v["bytes"]) for v in vuelta) == r["resp_ip_bytes"], r
    assert sum(int(v["paquetes"]) for v in vuelta) == r["resp_pkts"], r
    usados += len(vuelta)
    print(r["ts"], *a, *b, r["proto"], round(r["duration"], 3), r["conn_state"], r["orig_pkts"], r["orig_ip_bytes"],
          r["resp_pkts"], r["resp_ip_bytes"])
assert usados == 10
PY

echo '== partes 2 y 3: lo que check.sh acepta y rechaza'
bash preparar.sh 3
rechaza todo 'una ronda sin responder' 'Falta el silencio'
# responder SILENCIO: escribe los flujos con ese silencio, como los da flujos.py.
responder() {
    sed "s/^silencio.*/silencio $1/" trabajo/respuestas.txt > nuevas && mv nuevas trabajo/respuestas.txt
    python3 flujos.py agrupar datos/captura.pcap "$1" > trabajo/flujos.csv 2> /dev/null
}
for silencio in 0,5 5 10 20 30 45 60 90 120 300 3600; do
    responder "$silencio"
    acepta flujos "los flujos con $silencio segundos"
done
# cambiar DE A: reemplaza un texto en flujos.csv, y falla si no estaba.
cambiar() {
    python3 - "$1" "$2" <<'PY'
import sys
de, a = sys.argv[1:]
texto = open("trabajo/flujos.csv", encoding="utf-8").read()
assert de in texto, f"no está {de}"
open("trabajo/flujos.csv", "w", encoding="utf-8").write(texto.replace(de, a))
PY
}
responder 60
cambiar 2026-11-04T ''; cambiar Z, ,; cambiar udp UDP
acepta flujos 'la hora sola, sin fecha ni Z, y el protocolo en mayúsculas'
cambiar .110, .11,; cambiar , ' ; '
acepta flujos 'punto y coma con espacios, y sin el cero final'
responder 60
{ head -1 trabajo/flujos.csv; tail -n +2 trabajo/flujos.csv | sort -t, -k3; echo; } > otro && mv otro trabajo/flujos.csv
acepta flujos 'otro orden y un renglón en blanco'
sed 's/^silencio.*/silencio: 60 segundos/' trabajo/respuestas.txt > nuevas && mv nuevas trabajo/respuestas.txt
acepta flujos 'el silencio con la unidad'
responder 60; cambiar 7,3668 7,3296
rechaza flujos 'los bytes de datos en lugar de los de IP' 'revisá bytes.'
responder 60; cambiar T13: T10:
rechaza flujos 'la hora de Argentina' 'revisá inicio, fin.'
responder 30; sed 's/^silencio.*/silencio 60/' trabajo/respuestas.txt > nuevas && mv nuevas trabajo/respuestas.txt
rechaza flujos 'los flujos de 30 segundos con un silencio de 60' 'todavía no coincide'
responder 60; tail -1 trabajo/flujos.csv >> trabajo/flujos.csv
rechaza flujos 'un flujo repetido' 'Flujo 11: sobra'
responder 60; sed '$d' trabajo/flujos.csv > otro && mv otro trabajo/flujos.csv
rechaza flujos 'un flujo de menos' 'escribiste 9'
responder 60; cambiar '10.8.2.10,8443,10.8.1.11,50112,tcp,5,388' '10.8.1.11,50112,10.8.2.10,8443,tcp,5,388'
rechaza flujos 'la vuelta escrita con el sentido de la ida' 'sobra'
responder 60; cambiar 3668 3.668
rechaza flujos 'un punto de miles' 'sin puntos'
responder 60

echo '== parte 5: las dos series y las rondas'
for n in 1 2; do python3 flujos.py contar "datos/serie-$n.csv" | tee "cuenta-$n"; done
rechaza series 'series sin responder' 'Serie A: falta.'
mv trabajo ronda-3
# Resuelve cada ronda contando en los archivos, sin mirar cómo se armaron, y prueba que lo cambiado no pase.
for ronda in 3 $(seq 100 139); do
    export TRABAJO=ronda-$ronda
    [[ -d $TRABAJO ]] || bash preparar.sh "$ronda" > /dev/null
    python3 - "$TRABAJO" <<'PY'
import csv
import sys
from pathlib import Path
carpeta, salida = Path(sys.argv[1]), []
for letra in "ABCD":
    filas = list(csv.DictReader(open(carpeta / f"serie-{letra}.csv", encoding="utf-8")))
    ida = [f for f in filas if f["destino"].startswith("10.8.2.")]
    o, d, p = (len({f[c] for f in ida}) for c in ("origen", "destino", "puerto_destino"))
    forma = {(True, False, False): "muchos-a-uno", (False, True, False): "uno-a-equipos",
             (False, False, True): "uno-a-puertos", (False, False, False): "uno-a-uno"}[o > 1, d > 1, p > 1]
    salida.append(f"{letra} {forma} {'con' if len(filas) > len(ida) else 'sin'}\n")
texto = (carpeta / "respuestas.txt").read_text(encoding="utf-8")
(carpeta / "respuestas.txt").write_text(texto.split("\nA\n")[0] + "\n" + "".join(salida), encoding="utf-8")
if carpeta.name == "ronda-3":
    print("ronda 3:", *salida, sep="", end="")
PY
    acepta series "la ronda $ronda"
    sed -e 's/^\(A .*\) con$/\1 SIN/;t' -e 's/^\(A .*\) sin$/\1 con/' "$TRABAJO/respuestas.txt" > otra
    cp "$TRABAJO/respuestas.txt" bien && cp otra "$TRABAJO/respuestas.txt"
    rechaza series "la vuelta cambiada en la ronda $ronda" 'Serie A: revisá la vuelta'
    sed -e 's/^B uno-a-uno/B uno-a-puertos/;t' -e 's/^B [^ ]*/B uno-a-uno/' bien > "$TRABAJO/respuestas.txt"
    rechaza series "la forma cambiada en la ronda $ronda" 'Serie B: revisá la forma'
    cp bien "$TRABAJO/respuestas.txt"
done
export TRABAJO=ronda-3
sed -e 's/uno-a-equipos/one-to-hosts/;s/uno-a-puertos/one to ports/;s/muchos-a-uno/Many-to-one/;s/ con$/ with/;s/ sin$/ - without/' \
    "$TRABAJO/respuestas.txt" > otra && mv otra "$TRABAJO/respuestas.txt"
acepta series 'las respuestas en inglés, con espacios o con raya'
bash check.sh
echo '41 rondas resueltas; con una respuesta cambiada, ninguna pasa.'
if bash preparar.sh 3 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/08-flujos
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import subprocess
import sys
from pathlib import Path
clase = Path(sys.argv[1])
def sale(*args):
    return subprocess.run([sys.executable, "flujos.py", *args], capture_output=True, text=True, check=True).stdout.strip()
for lengua in ("", ".en"):
    lectura, practica, solucion = ((clase / f"{n}{lengua}.md").read_text(encoding="utf-8")
                                   for n in ("lectura-1", "practica", "solucion-practica"))
    for texto, *args in ((lectura, "mostrar", "datos/ejemplo.pcap"), (lectura, "agrupar", "datos/ejemplo.pcap", "60"),
                         (practica, "mostrar", "datos/captura.pcap"), (practica, "contar", "datos/serie-1.csv"),
                         (practica, "contar", "datos/serie-2.csv"), (solucion, "agrupar", "datos/captura.pcap", "60")):
        assert sale(*args) in texto, (lengua, args)
print("Las salidas de la lectura, la práctica y la solución coinciden, en los dos idiomas.")
PY
fi
echo 'Todo bien.'
