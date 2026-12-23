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
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; }
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version

echo '== los datos salen de datos.py'
mkdir "$tmp/datos"
python3 datos.py "$tmp/datos"
for archivo in "$tmp"/datos/*; do cmp "$archivo" "datos/${archivo##*/}"; done
cp -R registros linea.py datos.py revisar.py preparar.sh check.sh "$tmp"
cd "$tmp"

echo '== partes 1 a 4: lo que muestra linea.py'
H=datos/historia.csv D=datos/dia-15.csv
# mostrar NOMBRE ARGUMENTOS: guarda la salida, para compararla después con lo que publica la clase.
mkdir salidas
mostrar() { echo "\$ python3 linea.py ${*:2}"; python3 linea.py "${@:2}" | tee "salidas/$1"; }
mostrar dias-oficina dias $H oficina
mostrar dias-grabadora dias $H grabadora
mostrar linea linea $H
mostrar habiles linea $H --habiles
mostrar comparar comparar $H $D
mostrar destinos-mostrador destinos $H mostrador
mostrar destinos-grabadora destinos $D grabadora
mostrar destinos-oficina destinos $D oficina
mostrar destinos-agente destinos $D agente
if python3 linea.py dias $H agente 2> caso; then falla 'mostró días de un equipo sin historia'; fi
tiene caso 'agente no aparece'

echo '== las mismas cuentas, por otro camino, y las tres trampas'
python3 - <<'PY'
import csv
import statistics
from collections import defaultdict
def cargar(archivo):
    dias = defaultdict(lambda: [0, set(), set()])
    with open(archivo, encoding="utf-8") as abierto:
        for f in csv.DictReader(abierto):
            d = dias[f["origen"], f["inicio"][:10]]
            d[0] += int(f["bytes"]); d[1].add(f["destino"]); d[2].add(f["inicio"][11:13])
            assert int(f["bytes"]) % 2 == 0 and f["inicio"] <= f["fin"]
            assert 28 * int(f["paquetes"]) <= int(f["bytes"]) <= 1500 * int(f["paquetes"]), f
    return dias
historia, hoy = cargar("datos/historia.csv"), cargar("datos/dia-15.csv")
nombres = {"10.9.1.11": "mostrador", "10.9.1.12": "oficina", "10.9.1.21": "grabadora", "10.9.1.31": "secado"}
publicado = open("salidas/linea", encoding="utf-8").read().split("\n")
fuera = {}
for ip, nombre in nombres.items():
    suyos = [d for (o, _), d in sorted(historia.items()) if o == ip]
    assert len(suyos) == 14
    d15 = hoy[ip, "2026-12-01"]
    fuera[nombre] = []
    for medida, valores, valor in (("bytes", [d[0] for d in suyos], d15[0]), ("destinos", [len(d[1]) for d in suyos], len(d15[1]))):
        va = [nombre, medida, "14"] + [f"{n:g}" if n < 1e5 else str(int(n)) for n in (statistics.median(valores), min(valores), max(valores))]
        assert va in [r.split() for r in publicado], va
        if not min(valores) <= valor <= max(valores):
            fuera[nombre].append(medida)
    if any(sum(h in d[2] for d in suyos) < 7 for h in d15[2]):
        fuera[nombre].append("horas")
assert fuera == {"mostrador": [], "oficina": ["destinos"], "grabadora": ["bytes", "destinos", "horas"], "secado": ["bytes"]}, fuera
# La copia mensual no cae en la ventana, la conexión no deseada está todos los días y el agente no tiene historia.
flujos = list(csv.DictReader(open("datos/historia.csv", encoding="utf-8")))
assert not [f for f in flujos if f["origen"] == "10.9.1.21" and f["destino"] == "10.9.2.30"]
assert len({f["inicio"][:10] for f in flujos if f["destino"] == "198.51.100.77"}) == 14
assert not [f for f in flujos if f["origen"] == "10.9.1.40"]
# Lo que dicen los registros se cruza con los flujos.
previstos, bajas = open("registros/destinos.txt", encoding="utf-8").read().split("# Dados de baja")
previstos = {tuple(c.strip() for c in r.split("|")[:2]) for r in previstos.splitlines() if "|" in r}
flujos += csv.DictReader(open("datos/dia-15.csv", encoding="utf-8"))
nombres["10.9.1.40"] = "agente"
sobran = {(nombres[f["origen"]], f["destino"] + ":" + f["puerto_destino"]) for f in flujos} - previstos
assert ("mostrador", "198.51.100.77:443") in sobran and "198.51.100.77:443" in bajas
assert ("agente", "10.9.2.30:445") in sobran
assert len([s for s in sobran if s[0] == "oficina"]) == 12 and len(sobran) == 14, sobran
print("Fuera de lo habitual:", fuera)
PY

echo '== parte 2: lo que check.sh acepta y rechaza'
bash preparar.sh 5
rechaza mano 'nada escrito' 'oficina bytes: falta.'
# poner RENGLONES: deja en respuestas.txt esos renglones, separados por |, y nada más.
poner() { tr '|' '\n' <<< "$1" > trabajo/respuestas.txt; }
bien='oficina bytes 2430906 7172 2914946|oficina destinos 4 1 5|oficina horas 12-20|grabadora bytes 206183754 193133726 223487264|grabadora destinos 2 2 2|grabadora horas 13-20'
poner "$bien"; acepta mano 'la solución'
poner 'Oficina bytes: 2.430.906, 7.172, 2.914.946|oficina destinos = 4,0 ; 1 ; 5|oficina horas 12 13 14 15 16 17 18 19 20|grabadora bytes 206,183,754 193,133,726 223,487,264|grabadora destinos 2.0 2 2|grabadora horas 13:00 a 20:00'
acepta mano 'puntos o comas de miles, decimales y otras formas de anotar las horas'
poner 'grabadora hours 13 – 20|grabadora destinations 2 / 2 / 2|grabadora bytes 206_183_754 193_133_726 223_487_264|oficina hours 12h-20h|oficina destinations 4 1 5|oficina bytes 2430906.0 7172 2914946'
acepta mano 'en inglés y en otro orden'
# cambiar DE A: la solución con un cambio.
cambiar() { [[ $bien == *"$1"* ]] || falla "no está $1"; poner "${bien/"$1"/$2}"; }
cambiar 2430906 2445118; rechaza mano 'el octavo dato en lugar de la mediana' 'oficina bytes: revisá mediana.'
cambiar 2430906 1866531; rechaza mano 'el promedio en lugar de la mediana' 'oficina bytes: revisá mediana.'
cambiar 2430906 2614245; rechaza mano 'solo los días hábiles' 'oficina bytes: revisá mediana.'
cambiar '7172 2914946' '2914946 7172'; rechaza mano 'mínimo y máximo cambiados' 'revisá mínimo, máximo.'
cambiar 'destinos 4 1 5' 'destinos 4 4 5'; rechaza mano 'el mínimo sin el fin de semana' 'oficina destinos: revisá mínimo.'
cambiar 'horas 12-20' 'horas 12'; rechaza mano 'solo la hora de todos los días' 'oficina horas: revisá'
cambiar 'horas 13-20' 'horas 10-17'; rechaza mano 'las horas de Argentina' 'grabadora horas: revisá'
cambiar 'horas 13-20' 'horas 25'; rechaza mano 'una hora que no existe' 'no entiendo'
cambiar 'destinos 2 2 2' 'destinos 2 2'; rechaza mano 'dos números' 'van tres números'
cambiar 193133726 '193 133 726'; rechaza mano 'espacios adentro de un número' 'van tres números'
poner "$bien|oficina horas 12-20"; rechaza mano 'un renglón repetido' 'está dos veces'

echo '== parte 5: las rondas'
mv trabajo ronda-5
# Resuelve cada ronda con los archivos, sin mirar cómo se armaron, y prueba que lo cambiado no pase.
resolver() {
    python3 - "$1" <<'PY'
import csv
import statistics
import sys
from collections import defaultdict
from pathlib import Path
carpeta, salida = Path(sys.argv[1]), []
def dias(archivo, ip):
    todos = defaultdict(list)
    for f in csv.DictReader(open(carpeta / archivo, encoding="utf-8")):
        if f["origen"] == ip:
            todos[f["inicio"][:10]].append(f)
    return [(sum(int(f["bytes"]) for f in fs), len({f["destino"] for f in fs}), {f["inicio"][11:13] for f in fs}) for fs in todos.values()]
for letra, ip in zip("ABCD", ("10.9.1.101", "10.9.1.102", "10.9.1.103", "10.9.1.104")):
    antes, (hoy,) = dias("historia.csv", ip), dias("dia-15.csv", ip)
    if not antes:
        salida.append(f"{letra} sin-historia\n")
        continue
    assert len(antes) == 14
    fuera = [m for i, m in enumerate(("bytes", "destinos")) if not min(d[i] for d in antes) <= hoy[i] <= max(d[i] for d in antes)]
    fuera += ["horas"] if any(sum(h in d[2] for d in antes) < 7 for h in hoy[2]) else []
    salida.append(f"{letra} {' '.join(fuera) or 'dentro'}\n")
(carpeta / "respuestas.txt").write_text("".join(salida), encoding="utf-8")
PY
}
for ronda in 5 $(seq 100 139); do
    export TRABAJO=ronda-$ronda
    [[ -d $TRABAJO ]] || bash preparar.sh "$ronda" > /dev/null
    resolver "$TRABAJO"
    cat "$TRABAJO/respuestas.txt" >> todas
    acepta ronda "la ronda $ronda"
    cp "$TRABAJO/respuestas.txt" bien
    sed -e 's/^A dentro$/A horas/;t' -e 's/^A .*/A dentro/' bien > "$TRABAJO/respuestas.txt"
    rechaza ronda "A cambiada en la ronda $ronda" 'A: revisá'
    sed -e 's/^B sin-historia$/B bytes/;t' -e 's/^B .*/B sin-historia/' bien > "$TRABAJO/respuestas.txt"
    rechaza ronda "B cambiada en la ronda $ronda" 'B: revisá'
    cp bien "$TRABAJO/respuestas.txt"
done
cut -c3- todas | sort | uniq -c
[[ $(cut -c3- todas | sort -u | wc -l) -eq 8 ]] || falla 'en 41 rondas no salieron las ocho respuestas posibles'
export TRABAJO=ronda-5
for letra in A B C D; do
    if [[ $letra == A ]]; then
        if python3 linea.py dias ronda-5/historia.csv A 2> caso; then falla 'A tenía que venir sin historia'; fi
        tiene caso 'A no aparece'
    else
        mostrar "ronda-$letra" dias ronda-5/historia.csv $letra
    fi
    python3 linea.py dias ronda-5/dia-15.csv $letra | tail -1 | tee "salidas/hoy-$letra"
done
cat ronda-5/respuestas.txt
printf 'A No history\nB horas y bytes\nC Within\nD fuera destinations, bytes\n' > ronda-5/respuestas.txt
acepta ronda 'otro orden, con coma, con «y» y en inglés'
printf 'A dentro bytes\nB horas bytes\nC cosa\nD\n' > ronda-5/respuestas.txt
rechaza ronda 'respuestas que no se entienden' 'van solas'
tiene caso 'C: no entiendo'; tiene caso 'D: falta.'
if bash preparar.sh 5 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi
echo '41 rondas resueltas; con una respuesta cambiada, ninguna pasa.'

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/11-linea-de-base
if [[ -f $clase/practica.md ]]; then
    python3 - "$clase" <<'PY'
import sys
from pathlib import Path
clase, salidas = Path(sys.argv[1]), Path("salidas")
for lengua in "", ".en":
    practica = (clase / f"practica{lengua}.md").read_text(encoding="utf-8")
    for salida in sorted(salidas.iterdir()):
        texto = salida.read_text(encoding="utf-8").strip()
        if salida.name.startswith("ronda"):  # la clase muestra los catorce días en el mismo bloque que el día 15
            texto = "\n".join(texto.splitlines()[1:])
        assert texto in practica, (lengua, salida.name)
print("Las salidas de la práctica coinciden, en los dos idiomas.")
PY
fi
echo 'Todo bien.'
