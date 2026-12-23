#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh datos cambios "$tmp"
cd "$tmp"
falla() { echo "FALLA: $*" >&2; exit 1; }
# corre CÓDIGO COMANDO...: guarda la salida en salida.txt y exige ese código.
corre() {
    local esperado=$1 dio=0
    shift
    "$@" > salida.txt 2>&1 || dio=$?
    [[ $dio == "$esperado" ]] || { cat salida.txt; falla "$* salió con $dio y se esperaba $esperado"; }
}
dice() { grep -qF -- "$1" salida.txt || { cat salida.txt; falla "falta: $1"; }; }
contar() { python3 -B contar.py "$@"; }
# mide CAMBIO SEMANA RENGLÓN: el renglón «después» tiene que ser ese.
mide() {
    corre 0 contar aplicar "cambios/$1.txt" "datos/semana-$2.csv"
    echo "\$ python3 contar.py aplicar cambios/$1.txt datos/semana-$2.csv"
    cat salida.txt
    [[ $(awk '$1 == "después" {$1 = ""; print}' salida.txt) == " $3" ]] || falla "$1 en la semana $2"
}

python3 --version
echo '== partes 2 y 3: la semana 1'
corre 0 contar ver datos/semana-1.csv
cat salida.txt
[[ $(wc -l < salida.txt) -eq 45 ]] || falla 'tenían que ser 44 avisos'
mide a-precisa 1 '6 25 2 P4 P5'
mide b-limite 1 '3 34 2 P2 P5'
mide c-excepto 1 '7 17 1 P5'
mide d-apagar 1 '0 0 5 P1 P2 P3 P4 P5'
corre 2 contar aplicar cambios/a-precisa.txt datos/no-existe.csv
corre 2 contar

echo '== parte 4: la ronda'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 2 bash preparar.sh tres
corre 0 bash preparar.sh 5
cat salida.txt
corre 2 bash preparar.sh
corre 1 bash check.sh ronda
dice 'FALTA    antes'
contar ver trabajo/ronda.csv
cat trabajo/ronda-problemas.csv
corre 2 bash check.sh otra
cat > cuenta_aparte.py <<'PY'
"""Rehace la cuenta de la ronda de otra manera, sin usar contar.py ni revisar.py."""
import csv
import sys

carpeta, separador = sys.argv[1], sys.argv[2]
filas = list(csv.DictReader(open(f"{carpeta}/ronda.csv", encoding="utf-8")))
casos = [f["caso"] for f in csv.DictReader(open(f"{carpeta}/ronda-problemas.csv", encoding="utf-8"))]
for f in filas:
    f["minuto"] = int(f["hora"][11:13]) * 60 + int(f["hora"][14:16])
limite, ultimo = [], {}
for f in filas:
    if f["minuto"] - ultimo.get(f["origen"], -9999) >= 60:
        ultimo[f["origen"]] = f["minuto"]
        limite.append(f)
grupos = {
    "antes": filas,
    "A": [f for f in filas if f["ruta"].split("/")[1] == "admin"],
    "B": limite,
    "C": [f for f in filas if f["origen"] != "10.13.1.9"],
    "D": [],
}
for clave, g in grupos.items():
    utiles = sum(1 for f in g if f["caso"])
    perdidos = len(set(casos) - {f["caso"] for f in g})
    print(f"{clave}: {separador.join(map(str, (utiles, len(g) - utiles, perdidos)))}")
print("equivocada:", separador.join(f["n"] for f in filas if "admin" not in f["ruta"].split("/")))
PY
python3 -B cuenta_aparte.py trabajo ' ' | tee trabajo/respuestas.txt
corre 0 bash check.sh ronda
dice 'Ronda: todo coincide.'
python3 -B cuenta_aparte.py trabajo ', ' | tr 'A' 'a' > trabajo/respuestas.txt
corre 0 bash check.sh ronda
# Un número cambiado en cada renglón tiene que notarse.
python3 -B cuenta_aparte.py trabajo ' ' > buenas.txt
for clave in antes A B C D equivocada; do
    sed "s/^$clave: [0-9]*/$clave: 77/" buenas.txt > trabajo/respuestas.txt
    corre 1 bash check.sh ronda
    dice "REVISAR  $clave"
done
grep -v equivocada buenas.txt > trabajo/respuestas.txt
corre 1 bash check.sh ronda
dice 'FALTA    equivocada'
python3 -B - <<'PY'
# Trescientas rondas: las dos cuentas coinciden y cada cambio pierde algo en unas y en otras no.
import sys
from pathlib import Path
import contextlib
import io
import revisar

pierde = {k: set() for k in "ABC"}
codigo = compile(Path("cuenta_aparte.py").read_text(encoding="utf-8"), "cuenta_aparte.py", "exec")
for numero in range(300):
    carpeta = Path("rondas") / str(numero)
    salida = io.StringIO()
    sys.argv = ["cuenta_aparte.py", str(carpeta), " "]
    with contextlib.redirect_stdout(salida):
        revisar.preparar(numero, carpeta)
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        exec(codigo, {})
    (carpeta / "respuestas.txt").write_text(salida.getvalue(), encoding="utf-8")
    informe = io.StringIO()
    with contextlib.redirect_stdout(informe):
        bien = revisar.revisar_ronda(carpeta)
    assert bien, (numero, informe.getvalue())
    cuentas, _ = revisar.esperado(carpeta)
    for k in "ABC":
        pierde[k].add(cuentas[k][2] > cuentas["antes"][2])
assert all(v == {True, False} for v in pierde.values()), pierde
print("300 rondas: las dos cuentas coinciden")
PY

echo '== parte 5: la semana 2'
corre 0 contar ver datos/semana-2.csv
cat salida.txt
mide a-precisa 2 '3 24 0 -'
mide b-limite 2 '1 32 1 P6'
mide c-excepto 2 '1 12 1 P6'
mide d-apagar 2 '0 0 2 P6 P7'

echo '== parte 5: cambios que cumplen'
# ficha CÓDIGO NOMBRE DESPUÉS: los renglones «cambio:» llegan por la entrada.
ficha() {
    { cat; echo "motivo: ${motivo-sacar lo que se equivoca y lo permitido}"; echo "alcance: ${alcance-solo la regla 1000013}"
      echo "revisar: ${fecha-2027-02-01}"; echo "antes: ${antes-7 37 1}"; echo "despues: $3"; echo 'no ve: lo que va por HTTPS'; } > trabajo/cambio.txt
    corre "$1" bash check.sh cambio
    echo "bien: $2"
}
buena='cambio: ruta contiene /admin/
cambio: excepto respaldos ruta /admin/respaldo'
corre 1 bash check.sh cambio
dice 'FALTA    cambio'
ficha 0 'el de la solución' '7 5 1' <<< "$buena"
cat salida.txt
cp trabajo/cambio.txt solucion.txt
echo '$ python3 contar.py aplicar trabajo/cambio.txt datos/semana-1.csv'
contar aplicar trabajo/cambio.txt datos/semana-1.csv
echo '$ python3 contar.py aplicar trabajo/cambio.txt datos/semana-2.csv'
contar aplicar trabajo/cambio.txt datos/semana-2.csv
ficha 0 'con el horario de gestion' '7 0 1' <<< "$buena
cambio: excepto gestion desde 11:00 hasta 20:00"
ficha 0 'con un límite además' '4 4 1' <<< "$buena
cambio: limite 1 cada 60"
ficha 0 'por dirección, en otro orden' '7 útiles, 5 inútiles y 1 perdido (P5)' <<'LISTA'
Cambio:   excepto 10.13.1.9 ruta /admin/respaldo
cambio: Ruta Contiene /admin/   # las ayudas afuera
cambio:
LISTA
alcance=respaldos ficha 0 'un alcance de una palabra' '7 5 1' <<< "$buena"
fecha=2027-05-23 ficha 0 'la última fecha' '7 5 1' <<< "$buena"

echo '== parte 5: cambios que no cumplen'
ficha 1 'exceptuar todo el equipo' '7 5 1' <<< $'cambio: ruta contiene /admin/\ncambio: excepto respaldos'
dice 'semana 2: se deja de ver P6'
ficha 1 'la ruta desde el comienzo' '6 5 2' <<< "${buena/contiene/empieza}"
dice 'semana 1: se deja de ver P4'
ficha 1 'solo la excepción' '7 17 1' <<< 'cambio: excepto respaldos ruta /admin/respaldo'
dice 'semana 1: quedan 24 avisos'
ficha 1 'exceptuar a gestion entero' '5 0 2' <<< "$buena
cambio: excepto gestion"
dice 'semana 1: se deja de ver P3'
ficha 1 'apagar' '0 0 5' <<< 'cambio: apagar'
for ejemplo in 'ruta contiene /precios' 'excepto gestion ruta /admin/usuarios' 'excepto ventas desde 12:00 hasta 14:00'; do
    ficha 1 "un ejemplo de la consigna solo: $ejemplo" '7 5 1' <<< "cambio: $ejemplo"
    dice 'REVISAR  semana 1'
done
ficha 1 'los tres ejemplos juntos' '7 5 1' <<< $'cambio: ruta contiene /precios\ncambio: excepto gestion ruta /admin/usuarios\ncambio: excepto ventas desde 12:00 hasta 14:00'
dice 'REVISAR  semana 1'
ficha 1 'los números de antes, mal' '7 5 0' <<< "$buena"
dice 'REVISAR  despues'
antes='7 37 0' ficha 1 'sin contar el caso que ya se perdía' '7 5 1' <<< "$buena"
dice 'REVISAR  antes'
fecha=2026-11-23 ficha 1 'una fecha que ya pasó' '7 5 1' <<< "$buena"
fecha=2027-05-24 ficha 1 'una fecha lejana' '7 5 1' <<< "$buena"
fecha='en febrero' ficha 1 'sin fecha' '7 5 1' <<< "$buena"
dice 'va una fecha como 2027-02-01'
motivo='' ficha 1 'sin motivo' '7 5 1' <<< "$buena"
for malo in 'ruta /admin/' 'excepto panel' 'excepto gestion desde 11:00' 'excepto gestion desde 11 hasta 20' \
    'limite 2 cada 60' 'limite 1 cada 0' 'excepto respaldos ruta' 'apagar todo'; do
    ficha 2 "no se entiende: $malo" '7 5 1' <<< "cambio: $malo"
done
echo 'motivo sin dos puntos' > trabajo/cambio.txt
corre 2 bash check.sh cambio
cp buenas.txt trabajo/respuestas.txt
cp solucion.txt trabajo/cambio.txt
corre 0 bash check.sh
echo '== todo bien'
