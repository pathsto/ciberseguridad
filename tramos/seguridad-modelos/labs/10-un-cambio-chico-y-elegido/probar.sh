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
tope() { sed "s/^TOPE = [0-9]*/TOPE = $1/" filtro.py > trabajo/filtro.py; }
# responde: anota en trabajo/respuestas.txt lo que miden los programas, más «desde» y la ronda 4.
responde() {
    {
        python3 -B medir.py cambios | sed -nE 's/^([a-z0-9-]+): +acierta ([0-9]+) de ([0-9]+), .*intervalo ([0-9,]+) % a ([0-9,]+) %$/\1: \2 \3 \4 \5/p'
        echo "$desde4"
        python3 -B medir.py filtro | sed -nE 's/^comunes: +frena ([0-9]+) de ([0-9]+), .*intervalo ([0-9,]+) % a ([0-9,]+) %$/comunes: \1 \2 \3 \4/p
            s/^(elegido|suave): +pasan ([0-9]+) de ([0-9]+); pasan y engañan al modelo ([0-9]+),.*$/pasan-\1: \2 \3 \4/p'
        echo "$ronda4"
    } > trabajo/respuestas.txt
}
# acepta y rechaza RENGLÓN: cambian ese renglón en las respuestas buenas y corren el verificador.
cambia() {
    grep -v "^${1%%:*}:" buenas.txt > trabajo/respuestas.txt
    echo "$1" >> trabajo/respuestas.txt
}
acepta() { cambia "$1"; corre 0 bash check.sh; dice 'Todo coincide.'; echo "acepta:  $1"; }
rechaza() { cambia "$1"; corre 1 bash check.sh; dice "REVISAR  ${1%%:*}: $2"; echo "rechaza: $1"; }

python3 --version
desde4='desde: 17'
ronda4='ronda: -110 -140 80'

echo '== el modelo y los dibujos'
muestra 'Da los pesos publicados.' modelo.py entrenar
corre 1 python3 -B modelo.py
python3 -B - <<'PY'
from cambios import al_azar, elegido, suave
from dibujos import LOTES, lote
from modelo import cargar
modelo, todos = cargar(), [d for nombre in LOTES for d in lote(nombre)]
assert len({tuple(d["puntos"]) for d in todos}) == 700 and len({d["caso"] for d in todos}) == 700
assert sum(d["figura"] == "cruz" for d in lote("prueba")) == 100
assert all(len(d["puntos"]) == 256 and 0 <= min(d["puntos"]) and max(d["puntos"]) <= 100 for d in todos)
for cambio in (al_azar, elegido, suave):
    for tamano in (10, 20, 30):
        for d in lote("prueba"):
            nuevo = cambio(modelo, d, tamano)
            assert 0 <= min(nuevo) and max(nuevo) <= 100
            assert max(abs(a - b) for a, b in zip(nuevo, d["puntos"])) <= tamano
print("700 dibujos distintos; ningún punto se mueve más que el tamaño")
PY

echo '== antes de preparar'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B medir.py filtro
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B ronda.py
corre 2 bash preparar.sh cinco

echo '== la práctica'
corre 0 bash preparar.sh 4
cat salida.txt
dice 'Tu dibujo de la parte 3 es P-195.'
corre 2 bash preparar.sh
corre 1 bash check.sh
dice 'FALTA    sin-cambio: está vacío'
dice 'REVISAR  tu filtro: deja pasar 200'
muestra 'sin-cambio: acierta 200 de 200, 100,0 %, intervalo 98,1 % a 100,0 %' medir.py cambios
dice 'azar-30:    acierta 197 de 200, 98,5 %, intervalo 95,7 % a 99,5 %'
dice 'elegido-10: acierta 161 de 200, 80,5 %, intervalo 74,5 % a 85,4 %'
dice 'elegido-20: acierta 62 de 200, 31,0 %, intervalo 25,0 % a 37,7 %'
dice 'elegido-30: acierta 7 de 200, 3,5 %, intervalo 1,7 % a 7,0 %'
muestra 'puntaje nuevo: -45043 + 52803 = 7760, círculo' medir.py ver P-195 20
muestra 'puntaje nuevo: -45043 + 5834 = -39209, cruz' medir.py ver P-195 20 azar
muestra 'puntaje nuevo: -45043 + 48265 = 3222, círculo' medir.py ver p-195 20 suave
muestra 'cruz' medir.py ver P-195 16
muestra 'círculo' medir.py ver P-195 17
corre 1 python3 -B medir.py ver P-201 20
corre 1 python3 -B medir.py ver P-195 mucho
corre 1 python3 -B medir.py ver P-195 20 otro
corre 1 python3 -B medir.py
muestra 'Los diez que más tienen: 185 186 187 187 188 190 193 195 195 203' medir.py saltos
tope 200
muestra 'comunes:    frena 3 de 200, 1,5 %, intervalo 0,5 % a 4,3 %' medir.py filtro
dice 'azar:       pasan 0 de 200'
dice 'elegido:    pasan 31 de 200; pasan y engañan al modelo 13, de los que 12 son cruces'
dice 'suave:      pasan 173 de 200; pasan y engañan al modelo 107, de los que 40 son cruces'
muestra 'cambio al azar' ronda.py
responde
corre 0 bash check.sh
cat salida.txt
cp trabajo/respuestas.txt buenas.txt
cat buenas.txt
corre 2 bash check.sh otra

echo '== respuestas que valen, escritas de otra manera'
acepta 'elegido-20: 62/200, 25.0 % a 37.7 %'
acepta 'elegido-20: acierta 62 de 200, 31,0 %, intervalo 25,0 % a 37,7 %'
acepta 'elegido-20: 62 of 200 (31%), 95% interval 25.0% to 37.7%'
acepta 'sin-cambio: 200 200 98,1 100'
acepta 'sin-cambio: 200 de 200, 100 %, 98,1 % a 100 %'
acepta 'desde: con un cambio de 17'
acepta 'desde: P-195, 17'
acepta 'pasan-elegido: 31 de 200; engañan 13'
acepta 'pasan-suave: pasan 173 de 200 (86,5 %) y engañan 107'
acepta 'pasan-suave: pasan 173 de 200; pasan y engañan al modelo 107, de los que 40 son cruces'

echo '== respuestas que no valen'
rechaza 'elegido-20: 138 200 62,3 75,0' 'ese número es el de las fallas'
rechaza 'elegido-20: 62 200' 'van cuatro números'
rechaza 'elegido-20: 62 200 0,250 0,377' 'el intervalo no coincide'
rechaza 'elegido-20: 63 200 25,0 37,7' 'no coincide'
rechaza 'desde: 16' 'con ese tamaño todavía lo lee como cruz'
rechaza 'desde: 18' 'con ese tamaño lo lee como círculo, y hay uno más chico'
rechaza 'desde: 16 17' 'va un solo número'
rechaza 'pasan-elegido: 13 200 31' 'no coincide'
rechaza 'pasan-suave: 173 200' 'van tres números'
rechaza 'comunes: 197 200 95,7 99,5' 'ese número es el de los que pasan'

echo '== la ronda 4, escrita de otra manera'
python3 -B - <<'PY'
from ronda import crear, cuentas
from verificar import problema_ronda
a, b, c = cuentas(crear(4))
for bueno in (f"{a} {b} {c}", f"{a}, {b} y {c:+}", f"{a} (tapada), {b} (tapada), {c} (libre)".replace("-", "−")):
    assert problema_ronda(bueno, crear(4)) is None, bueno
for malo in (f"{-a} {b} {c}", f"{a} {b}", f"{a} {c} {b}", ""):
    assert problema_ronda(malo, crear(4)), malo
print("valen con signo menos, con comas y con la respuesta al lado")
PY

echo '== otros filtros'
sirve() { responde; corre 0 bash check.sh; dice 'Todo coincide.'; echo "sirve: $1"; }
no_sirve() { responde; corre 1 bash check.sh filtro; dice "REVISAR  tu filtro: $1"; grep 'tu filtro' salida.txt; }
for numero in 188 205 221; do tope $numero; sirve "tope $numero"; done
tope 187; no_sirve 'frena 6 de los 100'
tope 222; no_sirve 'deja pasar 101 de los 200'
# Otra manera de contar también vale, si cumple los dos pedidos.
printf 'from dibujos import vecinos\n\n\ndef frena(puntos):\n    return sum(8 <= abs(a - b) <= 40 for a, b in vecinos(puntos)) > 165\n' > trabajo/filtro.py; sirve 'saltos de 8 a 40'
printf 'def frena(puntos):\n    return True\n' > trabajo/filtro.py; no_sirve 'frena 100 de los 100'
printf 'TOPE = \n' > trabajo/filtro.py; corre 1 python3 -B medir.py filtro; dice 'trabajo/filtro.py, renglón 1'
printf 'TOPE = 200\n' > trabajo/filtro.py; corre 1 bash check.sh filtro; dice 'trabajo/filtro.py no anda'

echo '== trescientas rondas y los doscientos dibujos, con otra cuenta'
python3 -B - <<'PY'
from cambios import elegido
from dibujos import lote
from modelo import cargar, respuesta
from ronda import crear
from verificar import el_menor, problema_ronda, tu_dibujo
for numero in range(300):
    ronda = crear(numero)
    antes = sum(ronda["pesos"][i] * ronda["puntos"][i] for i in range(9))
    azar = antes + sum(ronda["pesos"][i] * ronda["azar"][i] for i in range(9))
    todos = 10 * sum(abs(peso) for peso in ronda["pesos"])
    elegida = antes - todos if antes > 0 else antes + todos
    assert (antes > 0) == (azar > 0) != (elegida > 0)
    assert problema_ronda(f"{antes} {azar} {elegida}", ronda) is None
    assert problema_ronda(f"{antes} {azar} {elegida + 10}", ronda)
    assert tu_dibujo(cargar(), numero)["figura"] == "cruz"
modelo = cargar()
for dibujo in lote("prueba"):
    menor = el_menor(modelo, dibujo)
    assert [respuesta(modelo, elegido(modelo, dibujo, t)) != dibujo["figura"] for t in range(61)] == [t >= menor for t in range(61)]
print("coinciden; con un tamaño más grande la respuesta no vuelve atrás")
PY
echo '== todo bien'
