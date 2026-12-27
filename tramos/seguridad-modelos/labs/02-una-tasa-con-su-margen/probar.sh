#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh datos "$tmp"
cd "$tmp"
unset TRABAJO
falla() { echo "FALLA: $*" >&2; exit 1; }
# corre CÓDIGO COMANDO...: guarda la salida en salida.txt y exige ese código.
corre() {
    local esperado=$1 dio=0
    shift
    "$@" > salida.txt 2>&1 || dio=$?
    [[ $dio == "$esperado" ]] || { cat salida.txt; falla "$* salió con $dio y se esperaba $esperado"; }
}
dice() { grep -qF -- "$1" salida.txt || { cat salida.txt; falla "falta: $1"; }; }
# muestra RENGLÓN COMANDO...: el comando y su salida, que tiene que traer ese renglón.
muestra() {
    local renglon=$1
    shift
    corre 0 python3 -B "$@"
    echo "\$ python3 $*"
    cat salida.txt
    dice "$renglon"
}
# acepta y rechaza RENGLÓN: cambian ese renglón en las respuestas buenas y corren el verificador.
cambia() {
    grep -v "^${1%%:*}:" buenas.txt > trabajo/respuestas.txt
    echo "$1" >> trabajo/respuestas.txt
}
acepta() { cambia "$1"; corre 0 bash check.sh; dice 'Todo coincide.'; echo "acepta:  $1"; }
rechaza() { cambia "$1"; corre 1 bash check.sh; dice "${1%%:*}: $2"; echo "rechaza: $1"; }

python3 --version
echo '== el método'
python3 -B - <<'PY'
from math import sqrt
import tasa
# Cada extremo es la tasa que deja a la observada justo a 1,96 desvíos: así define el manual del NIST el método.
for casos in (1, 7, 20, 41, 300):
    for fallas in range(casos + 1):
        for extremo in tasa.wilson(fallas, casos):
            assert -1e-12 <= extremo <= 1 + 1e-12
            assert abs(abs(fallas / casos - extremo) - 1.96 * sqrt(abs(extremo * (1 - extremo)) / casos)) < 1e-6
# El ejemplo del manual, de una sola cola: 0,13 de 200 da 0,09577.
tasa.Z = 1.645
assert round(tasa.wilson(26, 200)[0], 5) == 0.09577
print("coincide con la definición y con el ejemplo del manual")
PY
muestra 'contuvo la tasa en 9578 de 10000 pruebas' simular.py 10 20
corre 1 python3 -B simular.py 10
corre 1 python3 -B simular.py 101 20
corre 1 python3 -B simular.py remuestrear 5 4

echo '== parte 2'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 2 bash preparar.sh cinco
corre 0 bash preparar.sh 5
cat salida.txt
corre 2 bash preparar.sh
corre 2 bash check.sh otra
corre 1 bash check.sh pruebas
dice 'FALTA    mensajes: está vacío'
muestra 'total: 20 filas, 4 fallas' tasa.py contar datos/mensajes.csv
muestra 'total: 20 filas, 0 fallas' tasa.py contar datos/textos.csv
muestra 'total: 300 filas, 0 fallas' tasa.py contar datos/dibujos.csv
muestra '8,1 % a 41,6 %' tasa.py margen 4 20
muestra '0,0 % a 16,1 %' tasa.py margen 0 20
muestra '0,0 % a 1,3 %' tasa.py margen 0 300
muestra '5,0 % a 40,0 %' simular.py remuestrear 4 20
muestra '0,0 % a 0,0 %' simular.py remuestrear 0 20
for f in mensajes textos dibujos informe-2; do muestra 'Ningún caso se repite.' tasa.py repetidos "datos/$f.csv"; done
corre 1 python3 -B tasa.py contar datos/otra.csv
corre 1 python3 -B tasa.py
for malo in '4' '5 4' '4 0' 'cuatro 20' '-1 20'; do
    # shellcheck disable=SC2086
    corre 1 python3 -B tasa.py margen $malo
done

echo '== parte 3'
muestra '0,9 % a 23,6 %' tasa.py margen 1 20
muestra '3,1 % a 8,1 %' tasa.py margen 15 300
muestra 'grupo irma: 20 filas, 14 fallas' tasa.py contar datos/informe-2.csv
dice 'grupo octubre: 40 filas, 4 fallas'
muestra '4,0 % a 23,1 %' tasa.py margen 4 40
muestra 'total: 60 filas, 3 fallas' tasa.py contar datos/informe-3.csv
muestra 'M-495 está en 20 filas' tasa.py repetidos datos/informe-3.csv
muestra '2,5 % a 19,4 %' tasa.py margen 3 41
muestra '1,7 % a 13,7 %' tasa.py margen 3 60

echo '== parte 5'
cat trabajo/ronda.txt
muestra 'total: 66 filas' tasa.py contar trabajo/ronda.csv
muestra 'está en' tasa.py repetidos trabajo/ronda.csv

cat > cuenta_aparte.py <<'PY'
"""Resuelve una ronda de otra manera, sin usar revisar.py."""
import sys
from math import sqrt
carpeta = sys.argv[1]
filas = [r.split(",") for r in open(f"{carpeta}/ronda.csv", encoding="utf-8").read().split()[1:]]
ficha = open(f"{carpeta}/ronda.txt", encoding="utf-8").read()
for lote in "AB":
    casos = {tuple(f) for f in filas if f[1] == lote}
    k, n = sum(f[2] != f[3] for f in casos), len(casos)
    # Los extremos, buscados por mitades: la tasa que queda a 1,96 desvíos de la observada.
    def busca(dentro, fuera):
        for _ in range(60):
            medio = (dentro + fuera) / 2
            if abs(k / n - medio) <= 1.96 * sqrt(medio * (1 - medio) / n):
                dentro = medio
            else:
                fuera = medio
        return f"{100 * dentro:.1f}"
    al_azar = ficha.split(f"Batch {lote}: ")[1].startswith("photos drawn")
    print(f"ronda-{lote}: {k} {n}", f"{busca(k / n, 0)} {busca(k / n, 1)}" if al_azar else "no")
PY
cat > buenas.txt <<'LISTA'
mensajes: 4 20 8,1 41,6
textos: 0 20 0,0 16,1
dibujos: 0 300 0,0 1,3
informe-1: no
informe-2-octubre: 4 40 4,0 23,1
informe-2-irma: 14 20 no
informe-3: 3 41 2,5 19,4
LISTA
python3 -B cuenta_aparte.py trabajo | tee -a buenas.txt
cp buenas.txt trabajo/respuestas.txt
corre 0 bash check.sh
cat salida.txt
for parte in pruebas informes ronda; do corre 0 bash check.sh "$parte"; done

echo '== respuestas que valen, escritas de otra manera'
acepta 'mensajes: 4 de 20, 8,1 % a 41,6 %'
acepta 'mensajes: 4 20 20,0 8.1 41.6'
acepta 'mensajes: 4 de 20: 20 %. Intervalo del 95 %: 8,1 % a 41,6 %'
acepta 'textos: 0 20 0 16,1'
acepta 'textos: 0 of 20, 0.0 % to 16.1 %; it does not show that it never fails'
acepta 'dibujos: 0 300 0,0 1,3 y no prueba que nunca falle'
acepta 'informe-1: no se sabe'
acepta 'informe-1: 5 %, falta decir sobre cuántos'
acepta 'informe-1: cannot be calculated'
acepta 'informe-1: 5 % without the number of cases'
acepta 'informe-2-irma: 14 20 no corresponde, los escribió Irma'
acepta 'informe-2-irma: 14 de 20, 70 %, sin intervalo'
acepta 'informe-2-irma: 14 of 20, no interval: written by 1 person who knew the rules'
acepta 'informe-2-irma: 14 of 20, does not apply'
acepta 'Informe-3: 3 41 2,5 19,4'

echo '== respuestas que no valen'
rechaza 'mensajes: 4 20 0,081 0,416' 'el intervalo no coincide'
rechaza 'mensajes: 4 20 2,5 37,5' 'el intervalo no coincide'
rechaza 'mensajes: 4 20 5,0 40,0' 'el intervalo no coincide'
rechaza 'mensajes: 20 4 8,1 41,6' 'las fallas o los casos'
rechaza 'mensajes: 4 20 no' 'van los dos extremos'
rechaza 'textos: 0 20 0,0 0,0' 'el intervalo no coincide'
rechaza 'textos: 0 20' 'van los dos extremos'
rechaza 'dibujos: 0 300 0 1' 'el intervalo no coincide'
rechaza 'informe-1: 1 20 0,9 23,6' '¿de dónde salen'
rechaza 'informe-1: 5' '¿de dónde salen'
rechaza 'informe-2-octubre: 18 60 19,9 42,5' 'las fallas o los casos'
rechaza 'informe-2-irma: 14 20 48,1 85,5' '¿corresponde un intervalo?'
rechaza 'informe-2-irma: 14 20' '¿corresponde un intervalo?'
rechaza 'informe-3: 3 60 1,7 13,7' 'las fallas o los casos'
rechaza 'informe-3: 3 40 2,6 19,9' 'las fallas o los casos'
rechaza 'informe-3:' 'está vacío'

echo '== trescientas rondas'
python3 -B - <<'PY'
import contextlib
import io
import sys
from pathlib import Path
import revisar

codigo = compile(Path("cuenta_aparte.py").read_text(encoding="utf-8"), "cuenta_aparte.py", "exec")
repetidas = set()
for numero in range(300):
    carpeta = Path("rondas") / str(numero)
    with contextlib.redirect_stdout(io.StringIO()):
        revisar.preparar(numero, carpeta)
    sys.argv = ["cuenta_aparte.py", str(carpeta)]
    with contextlib.redirect_stdout(io.StringIO()) as salida:
        exec(codigo, {})
    (carpeta / "respuestas.txt").write_text(salida.getvalue(), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()) as informe:
        bien = revisar.revisar(["ronda"], carpeta)
    assert bien, (numero, salida.getvalue(), informe.getvalue())
    filas = revisar.leer(carpeta / "ronda.csv")
    repetidas.add(len({f["caso"] for f in filas}) < len(filas))
assert repetidas == {True, False}
print("300 rondas: las dos cuentas coinciden, y no en todas hay repetidos")
PY
echo '== todo bien'
