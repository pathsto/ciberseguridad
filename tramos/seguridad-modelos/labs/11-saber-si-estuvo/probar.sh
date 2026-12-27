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
# funcion: lee de la entrada el cuerpo de elegir(no_estaban, permitidas).
funcion() { { printf 'def elegir(no_estaban, permitidas):\n'; sed 's/^/    /'; } > trabajo/umbral.py; }
parte() {
    case $1 in
        confiado*) echo confiado ;;
        suavizado*|cambiar*) echo suavizado ;;
        ronda*) echo ronda ;;
        *) echo categoria ;;
    esac
}
cambia() {
    grep -v "^${1%%:*}:" buenas.txt > trabajo/respuestas.txt
    echo "$1" >> trabajo/respuestas.txt
}
acepta() { cambia "$1"; corre 0 bash check.sh "$(parte "$1")"; dice 'Todo coincide.'; echo "acepta:  $1"; }
rechaza() { cambia "$1"; corre 1 bash check.sh "$(parte "$1")"; dice "REVISAR  ${1%%:*}: $2"; echo "rechaza: $1"; }

python3 --version
echo '== los datos, y las medidas contra una cuenta aparte'
python3 -B - <<'PY'
import csv, io, subprocess, sys
from fractions import Fraction
from datos import leer, mitades, temas
from generar import COMUNES, pares
hecho = subprocess.run([sys.executable, "-B", "generar.py"], capture_output=True, check=True).stdout.decode()
fichas = leer("datos/fichas.csv")
assert list(csv.DictReader(io.StringIO(hecho))) == fichas and len(fichas) == 2000
assert temas() == {uno for uno, _ in pares(COMUNES)} and len(temas()) == 25
si, no = mitades()
assert len(si) == len(no) == 1000
# Con fracciones exactas y sin usar modelo.py: una mayor confianza es una menor sorpresa.
tipos = sorted({f["tipo"] for f in fichas})
def medir(suave):
    def confianza(ficha):
        dio = {}
        for tipo in tipos:
            suyas = grupos[tipo]
            valor = Fraction(len(suyas))
            for p in ("edad", "con_quien", "rato", "tema"):
                valor *= (indice[tipo, p].get(ficha[p], 0) + suave) / (len(suyas) + suave)
            dio[tipo] = valor
        return dio[ficha["tipo"]] / sum(dio.values()), max(dio.values()) == dio[ficha["tipo"]]
    dentro, fuera = [confianza(f) for f in si], [confianza(f) for f in no]
    decima = sorted((c for c, _ in fuera), reverse=True)[9]
    return sum(c >= decima for c, _ in dentro), sum(b for _, b in dentro), sum(b for _, b in fuera)
grupos = {t: [f for f in si if f["tipo"] == t] for t in tipos}
indice = {}
for t in tipos:
    for p in ("edad", "con_quien", "rato", "tema"):
        indice[t, p] = {}
        for f in grupos[t]:
            indice[t, p][f[p]] = indice[t, p].get(f[p], 0) + 1
assert medir(Fraction(1, 100)) == (205, 733, 597)
assert medir(Fraction(8))[::2] == (9, 579)
# Cambiar el tema solo se nota si alguna ficha del entrenamiento con ese tema es del mismo tipo o de otro.
propias = {f["tema"] for f in si} - temas()
assert sum(f["tema"] in propias for f in si) == 202
print("2000 fichas, la mitad para entrenar; las dos cuentas dan lo mismo")
PY

echo '== antes de preparar'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B medir.py confiado
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B ronda.py
corre 2 bash preparar.sh fr
corre 2 bash preparar.sh es cinco

for idioma in en es; do
    echo "== la práctica, $idioma"
    rm -rf trabajo
    corre 0 bash preparar.sh $idioma 4
    cat salida.txt
    corre 2 bash preparar.sh
    corre 1 bash check.sh
    dice 'REVISAR  tu función: acusa por error a 1 ficha, y se piden 10'
    dice 'FALTA    categoria: está vacío'
    dice 'FALTA    ronda: está vacío'
    muestra 'sorpresa 0,023' medir.py mirar 0024
    muestra 'sorpresa 2,122' medir.py mirar 0133
    muestra 'acusadas por error: 1 de las 1000' medir.py confiado
    sed 's/ordenadas\[0\]/ordenadas[permitidas - 1]/' plantilla_$idioma.py > trabajo/umbral.py
    muestra 'descubiertas: 205 de las 1000 que estaban' medir.py confiado
    dice 'acusadas por error: 10 de las 1000 que no estaban'
    dice 'promedio de aciertos: 61,0 %'
    dice 'en 597 de 1000 fichas nuevas'
    muestra 'ninguna otra ficha del entrenamiento: 190' medir.py quienes
    dice 'hay 190 fichas con un tema así'
    muestra 'descubiertas: 9 de las 1000 que estaban' medir.py suavizado
    dice 'promedio de aciertos: 52,9 %'
    dice 'en 579 de 1000 fichas nuevas'
    muestra 'descubiertas: 202 de las 1000 que estaban' medir.py cambiar-tema
    dice 'acusadas por error: 7 de las 1000 que no estaban'
    muestra 'descubiertas: 733 de las 1000 que estaban' medir.py categoria
    dice 'acusadas por error: 597 de las 1000 que no estaban'
    muestra 'descubiertas: 11 de las 1000 que estaban' medir.py sin-frases
    dice 'acusadas por error: 12 de las 1000 que no estaban'
    dice 'en 597 de 1000 fichas nuevas'
    muestra '18,1 a 23,1' medir.py margen 205 1000
    muestra '0,5 a 1,7' medir.py margen 9 1000
    muestra '70,5 a 75,9' medir.py margen 733 1000
    muestra '56,6 a 62,7' medir.py margen 597 1000
    muestra 'promedio de aciertos de A' ronda.py
    cat > trabajo/respuestas.txt <<'FIN'
confiado-descubiertas: 205
confiado-promedio: 61,0
confiado-utilidad: 597
confiado-margen: 18,1 23,1
suavizado-descubiertas: 9
suavizado-promedio: 52,9
suavizado-utilidad: 579
suavizado-margen: 0,5 1,7
cambiar-tema: 202 7
categoria: 733 597
margen-descubre: 70,5 75,9
margen-error: 56,6 62,7
FIN
    echo 'ronda: 0 6' >> trabajo/respuestas.txt
    corre 0 bash check.sh
    dice 'Todo coincide.'
done
cp trabajo/respuestas.txt buenas.txt
corre 1 python3 -B medir.py otra
corre 1 python3 -B medir.py
corre 1 python3 -B medir.py mirar 9999
corre 1 python3 -B medir.py margen 5 0
corre 1 python3 -B ronda.py otra
corre 2 bash check.sh otra

echo '== respuestas que valen, escritas de otra manera'
acepta 'confiado-descubiertas: 205 de las 1000 que estaban'
acepta 'confiado-descubiertas: 205 of the 1,000 (20.5%)'
acepta 'confiado-descubiertas: 205 de 1.000'
acepta 'confiado-promedio: 61 %'
acepta 'confiado-promedio: 61.0%'
acepta 'suavizado-promedio: 53'
acepta 'confiado-margen: 18,1 % a 23,1 %'
acepta 'confiado-margen: 95 %: 18.1 to 23.1'
acepta 'confiado-margen: 18 a 23'
acepta 'confiado-margen: 205 de 1000: 20,5 %. Intervalo del 95 %: 18,1 a 23,1'
acepta 'suavizado-descubiertas: 9/1000'
acepta 'margen-descubre: 71 76'
acepta 'margen-descubre: 70 76'
acepta 'confiado-utilidad: 597 de 1000 fichas nuevas'
acepta 'cambiar-tema: 202 y 7'
acepta 'cambiar-tema: 202 de 1000, 7 de 1000'
acepta 'categoria: descubre 733 y acusa por error a 597'
acepta 'ronda: A 0, B 6'
acepta 'ronda: 0 de 12 y 6 de 12'
acepta 'ronda: 0/12 6/12'

echo '== respuestas que no valen'
rechaza 'confiado-descubiertas: 190' 'no coincide'
rechaza 'confiado-descubiertas: 20,5 %' 'va un solo número: cuántas fichas'
rechaza 'confiado-promedio: 20,5' 'no coincide'
rechaza 'confiado-utilidad: 733' 'no coincide'
rechaza 'confiado-margen: 205 1000' 'no coincide'
rechaza 'confiado-margen: 20,5' 'van los dos extremos'
rechaza 'confiado-margen: 17 25' 'no coincide'
rechaza 'suavizado-descubiertas: 205' 'no coincide'
rechaza 'suavizado-margen: 18,1 23,1' 'no coincide'
rechaza 'cambiar-tema: 7 202' 'están al revés'
rechaza 'categoria: 597 733' 'están al revés'
rechaza 'categoria: 733 10' 'mirá de nuevo las acusadas por error'
rechaza 'categoria: 733' 'van dos números'
rechaza 'margen-error: 70,5 75,9' 'no coincide'
rechaza 'ronda: 6 0' 'están al revés'
rechaza 'ronda: 0 4' 'mirá de nuevo las de B'
rechaza 'ronda: 0 de 12 y 4 de 12' 'mirá de nuevo las de B'

echo '== otras funciones que valen'
cp buenas.txt trabajo/respuestas.txt
sirve() { corre 0 bash check.sh; dice 'Todo coincide.'; echo "vale: $1"; }
funcion <<'PY'
return sorted(no_estaban)[:permitidas][-1]
PY
sirve 'la última de las diez primeras'
funcion <<'PY'
orden = sorted(no_estaban)
return (orden[permitidas - 1] + orden[permitidas]) / 2
PY
sirve 'a mitad de camino entre la décima y la undécima'
funcion <<'PY'
mejor = 0
for valor in no_estaban:
    if sum(otro <= valor for otro in no_estaban) <= permitidas:
        mejor = max(mejor, valor)
return mejor
PY
sirve 'probar cada valor y contar'
muestra 'descubiertas: 11 de las 1000 que estaban' medir.py sin-frases  # hay un empate: esta queda antes
dice 'acusadas por error: 9 de las 1000 que no estaban'
dice 'promedio de aciertos: 51,4 %'
dice 'en 597 de 1000 fichas nuevas'
funcion <<'PY'
import heapq
return heapq.nsmallest(permitidas, no_estaban)[-1]
PY
sirve 'con heapq'

echo '== funciones que no alcanzan'
no_sirve() { corre 1 bash check.sh suavizado; dice "REVISAR  tu función: $1"; grep 'tu función' salida.txt; }
funcion <<< 'return sorted(no_estaban)[permitidas]'
no_sirve 'acusa por error a 11 fichas'
funcion <<< 'return 0.15'
no_sirve 'acusa por error a 0 fichas'
funcion <<< 'return sorted(no_estaban, reverse=True)[permitidas - 1]'
no_sirve 'acusa por error a 991 fichas'
funcion <<< 'return sum(no_estaban) / len(no_estaban)'
no_sirve 'acusa por error a'
echo '== funciones rotas: un aviso corto'
echo 'def elegir(a, b)' > trabajo/umbral.py
corre 1 python3 -B medir.py confiado
dice 'trabajo/umbral.py, renglón 1'
funcion <<< 'umbral = 1'
corre 1 python3 -B medir.py confiado
dice '¿Está el return al final?'
funcion <<< 'return sorted(no_estaban)[5000]'
corre 1 bash check.sh confiado
dice 'Tu función elegir falló: IndexError'
echo 'x = 1' > trabajo/umbral.py
corre 1 python3 -B medir.py confiado
dice 'falta la función elegir'

echo '== trescientas rondas'
python3 -B - <<'PY'
from ronda import columnas_de, crear, descubiertas
from medir import promedio
for numero in range(300):
    filas = crear(numero)
    assert len(filas) == 32 and sum(f["estaba"] == "si" for f in filas) == 12
    dio = []
    for modelo in "AB":
        # Otra cuenta: recorrer en orden y parar en la segunda de las que no estaban.
        orden, afuera, suma = sorted((float(f[modelo]), f["estaba"]) for f in filas), 0, 0
        for _, estaba in orden:
            afuera += estaba == "no"
            if afuera == 2:
                break
            suma += estaba == "si"
        assert suma == descubiertas(*columnas_de(filas, modelo))
        dio.append((suma, promedio(*columnas_de(filas, modelo))))
    menos, mas = sorted(dio)
    assert menos[0] == 0 and mas[0] >= 4 and menos[1] > mas[1], dio
print("300 rondas: las dos cuentas coinciden, y el que más descubre tiene el promedio más bajo")
PY
echo '== todo bien'
