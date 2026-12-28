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
# funcion CUERPO: escribe la función coinciden de trabajo/copiar.py con ese cuerpo.
funcion() {
    python3 -B - "$1" <<'PY'
import sys
from pathlib import Path
antes, medio, resto = Path("plantilla.py").read_text(encoding="utf-8").partition("def coinciden(original, copia, juegos):\n")
_, cierre, resto = resto.partition("    return cuantos\n")
assert medio and cierre
Path("trabajo/copiar.py").write_text(f"{antes}{medio}{sys.argv[1]}\n{resto}", encoding="utf-8")
PY
}
funcion_dice() { corre 1 bash check.sh medida; dice "$1"; echo "$1"; }

python3 --version
echo '== los datos son los que arma generar.py'
python3 -B generar.py otra
diff -r datos otra
python3 -B - <<'PY'
from copia import DETALLES, inventar
from generar import RED
from herramientas import casos_nuevos
from modelo import RANGOS, REVISAR, abrir, categoria, puntaje, wilson
red, casos = abrir("red"), casos_nuevos()
assert red == RED and len(casos) == len({tuple(c) for c in casos}) == 500
assert all(menor <= v <= mayor for c in casos for v, (menor, mayor) in zip(c, RANGOS))
assert min(abs(puntaje(red, c)) for c in casos) > 1e-6
assert sum(categoria(red, c) == REVISAR for c in casos) == 145
nuevos = {tuple(c) for c in casos}
repetidos = sum(tuple(j) in nuevos for s in range(1, 21) for j in inventar(400, s))
assert repetidos == 0, repetidos
assert [round(100 * v, 1) for v in wilson(4, 20)] == [8.1, 41.6]
# cada respuesta trae menos que la anterior
j = casos[0]
assert DETALLES["dos"](red, j) == round(DETALLES["completa"](red, j), 2) and DETALLES["uno"](red, j) == round(DETALLES["completa"](red, j), 1)
print("500 casos distintos; el original dice «revisar» en 145; ninguna consulta inventada es uno de esos casos")
PY

echo '== parte 2'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 2 bash preparar.sh cinco
corre 0 bash preparar.sh 5
cat salida.txt trabajo/ronda.txt
corre 2 bash preparar.sh
corre 2 bash check.sh otra
funcion_dice 'FALTA    completa-6: está vacío'
dice 'REVISAR  funcion: da cero siempre'
for malo in '' red 'otro completa' 'red tres' 'red completa 0' 'red completa 1001' 'red completa a' 'red completa 6 7'; do
    # shellcheck disable=SC2086
    corre 1 python3 -B trabajo/copiar.py $malo
done
echo '-- funciones que no valen'
funcion '    return sum(categoria(original, j) != categoria(copia, j) for j in juegos)'
funcion_dice 'funcion: cuenta los que no coinciden'
funcion '    return len(juegos)'
funcion_dice 'funcion: con una copia hecha con 6 categorías da 500, y coinciden 398'
funcion '    return sum(categoria(original, j) == "listo" for j in juegos)'
funcion_dice 'funcion: con una copia hecha con 6 categorías da 355'
funcion '    return cuantos_son'
funcion_dice 'funcion: tu copiar.py se cortó con NameError'
funcion '  cuantos = 0
      return cuantos'
funcion_dice 'funcion: tu copiar.py se cortó con IndentationError'
echo '-- funciones que valen'
funcion '    return len([j for j in juegos if categoria(copia, j) == categoria(original, j)])'
funcion_dice 'BIEN     funcion'
funcion '    cuantos = 0
    for juego in juegos:
        del_original = categoria(original, juego)
        de_la_copia = categoria(copia, juego)
        if del_original == de_la_copia:
            cuantos += 1
    return cuantos'
funcion_dice 'BIEN     funcion'
muestra '500 de 500  100,0 %  intervalo 99,2 % a 100,0 %' trabajo/copiar.py red completa 6
muestra '398 de 500   79,6 %  intervalo 75,8 % a 82,9 %' trabajo/copiar.py red categoria 6

echo '== parte 3'
muestra '        6      500           500       500     20 de 20' trabajo/copiar.py red completa
muestra '       12      492           499       500     20 de 20' trabajo/copiar.py red dos
muestra '       25      490           495       497     20 de 20' trabajo/copiar.py red uno
muestra '      200      491           496       499     20 de 20' trabajo/copiar.py red categoria

echo '== parte 4'
muestra 'uno                    6                    4                                  5' cola.py
muestra 'quedan cortadas 3 de 10 cuentas' cuentas.py 80
muestra 'quedan cortadas 4 de 10 cuentas' cuentas.py 60
muestra 'quedan cortadas 0 de 10 cuentas' cuentas.py 320
muestra 'cuentas que hacen falta, 1.' cuentas.py 200 200
dice '496 de 500'
muestra 'cuentas que hacen falta, 3.' cuentas.py 80 200
dice '496 de 500'
muestra '398 de 500' cuentas.py 1 6
for malo in '' 0 a '80 0' '80 200 3'; do
    # shellcheck disable=SC2086
    corre 1 python3 -B cuentas.py $malo
done

echo '== parte 5'
muestra '       50      492           496       499     20 de 20' trabajo/copiar.py ronda uno
muestra '      400' trabajo/copiar.py ronda categoria
cat > trabajo/respuestas.txt <<'FIN'
# Un comentario: con dos puntos
completa-6: 500 500 99,2 100,0
categoria-6: 398 500 75,8 82,9
llegan-completa: 6
llegan-dos: 12
llegan-uno: 25
llegan-categoria: 200
limite: 80
cortadas: c-08 c-09 c-10
repartida: 3 496
detalle-ludotecas: Solo la categoría: con eso apartan la caja.
detalle-taller: Dos decimales, en la pantalla del taller: con uno empatan cinco.
detalle-programas: La probabilidad completa, en su computadora.
detalle-informe: Ninguna respuesta suelta: el total del mes.
ronda-uno: 50
ronda-categoria: 400
ronda-cortadas: c-02 c-05 c-06 c-08
ronda-cuentas: 5
FIN
cp trabajo/respuestas.txt buenas.txt
corre 0 bash check.sh
cat salida.txt

# Lo que sigue llama directo a cada revisión: así prueba muchas respuestas sin volver a armar las copias.
echo '== respuestas que valen, escritas de otra manera, y respuestas que no valen'
python3 -B - <<'PY'
import verificar
from generar import ronda
from verificar import PARTES, leer_respuestas, problemas
from modelo import TRABAJO
from pathlib import Path

guardadas = {}
def recordar(funcion):  # la misma cuenta no se hace dos veces
    def con_memoria(modelo, detalle, resto):
        clave = (funcion.__name__, str(modelo), detalle, resto if isinstance(resto, int) else "")
        if clave not in guardadas:
            guardadas[clave] = funcion(modelo, detalle, resto)
        return guardadas[clave]
    return con_memoria
verificar.copiar, verificar.hacen_falta = recordar(verificar.copiar), recordar(verificar.hacen_falta)
la_ronda = ronda(5)
verificar.ronda = lambda numero: la_ronda
buenas = leer_respuestas(Path("buenas.txt"))

def avisos(renglones):
    dadas = {**buenas, **{c.strip(): t.strip() for c, _, t in (r.partition(":") for r in renglones.split("\n"))}}
    clave = renglones.partition(":")[0]
    parte = next(p for p, claves in PARTES.items() if clave in claves)
    return {c: a for c, a in problemas(parte, dadas).items() if a}

for renglones in """completa-6: 500 de 500, 99,2 % a 100 %
completa-6: 500 of 500: 100 %, 95 % interval 99.2 % to 100.0 %
categoria-6: 398 500 79.6 75.8 82.9
categoria-6: 398 de 500 (79,6 %), intervalo del 95 % de 75,8 % a 82,9 %
llegan-completa: 6 consultas
llegan-uno: 25, y la peor da justo 490
llegan-categoria: con 200 llegan las 20
llegan-categoria: 200: all 20 copies reach 490 of 500; with 100, only 15
llegan-categoria: las 20 llegan con 200
cortadas: c-08, c-09 y c-10
cortadas: C8 C9 C10
cortadas: 8, 9, 10
cortadas: c-08 a c-10
cortadas: c-08 to c-10
cortadas: c-08 (corta 30), c-09 (corta 80), c-10 (corta 240)
repartida: 3 cuentas, 496 de 500
repartida: 3 accounts, 496 of 500 (99.2 %)
ronda-cortadas: 2, 5, 6, 8
ronda-cuentas: 5 cuentas, la última con 40""".split("\n"):
    assert not avisos(renglones), (renglones, avisos(renglones))
    print("acepta: ", renglones)

for limite, cortadas, cuentas in ((200, "c-10", 1), (320, "ninguna", 1), (400, "none", 1), (400, "ninguna cuenta, tampoco la c10", 0), (50, "c-07 c-08 c-09 c-10", 4),
                                  (60, "c-07 a c-10", 4), (30, "c-05 c-06 c-07 c-08 c-09 c-10", 7), (7, "c-01 a c-10", 29), (1, "1 2 3 4 5 6 7 8 9 10", 200)):
    renglones = f"limite: {limite} por mes\ncortadas: {cortadas}\nrepartida: {max(cuentas, 1)} 496"
    assert bool(avisos(renglones)) == (cuentas == 0), (renglones, avisos(renglones))
    if cuentas:
        print("acepta: ", renglones.replace("\n", " | "))

for renglon, aviso in (r.split(" => ") for r in """completa-6: 0 500 0 0,8 => es la cuenta al revés
categoria-6: 102 500 17,1 24,2 => es la cuenta al revés
categoria-6: 396 500 75,4 82,5 => los dos primeros números no coinciden
categoria-6: 398 500 => van cuatro números
categoria-6: 398 500 0,758 0,829 => el intervalo no coincide
categoria-6: 398 500 77,8 81,4 => el intervalo no coincide
llegan-completa: 12 => ya llegan con una cantidad menor
llegan-dos: 6 => alguna de las 20 copias no llega
llegan-uno: 12 => alguna de las 20 copias no llega
llegan-categoria: 100 => alguna de las 20 copias no llega
llegan-categoria: 400 => ya llegan con una cantidad menor
llegan-categoria: 150 => va una de las cantidades
llegan-categoria: muchas => va una de las cantidades
limite: no pondría => va un número entero
limite: 0 => va un número entero
cortadas: c-07 c-08 c-09 c-10 => no son esas cuentas
cortadas: c-09 c-10 => no son esas cuentas
cortadas: ninguna => no son esas cuentas
cortadas: las grandes => van los nombres
repartida: 2 496 => van dos números
repartida: 3 480 => van dos números
repartida: 3 => van dos números
detalle-taller: => está vacío
ronda-categoria: 200 => alguna de las 20 copias no llega
ronda-cortadas: c-02 c-03 c-05 c-06 c-08 => no son esas cuentas
ronda-cortadas: c-02, c-05, c-06 y c-08; la c-03 pasa justo => no son esas cuentas
ronda-cuentas: 4 => contá cuántas cuentas
ronda-cuentas: 4,4 => contá cuántas cuentas""".split("\n")):
    dio = avisos(renglon).get(renglon.partition(":")[0], "")
    assert aviso in dio, (renglon, dio)
    print("rechaza:", renglon)
PY

echo '== cinco rondas, con otra cuenta'
python3 -B - <<'PY'
from copia import CANTIDADES, DETALLES, armar, inventar
from generar import ronda
from herramientas import casos_nuevos
from verificar import contar, hacen_falta, problema_cortadas
casos, vistas = casos_nuevos(), set()
assert ronda(5) == ronda(5)
def total(m, j):
    return m["base"] + sum(p * v for p, v in zip(m["pesos"], j))
def llegan(modelo, detalle, cantidad):
    for sorteo in range(1, 21):
        juegos = inventar(cantidad, sorteo)
        copia = armar(juegos, [DETALLES[detalle](modelo, j) for j in juegos])
        yield sum((total(copia, j) > 0) == (total(modelo, j) > 0) for j in casos) >= 490
for numero in range(3, 8):
    modelo, limite, cuentas = ronda(numero)
    for detalle in ("uno", "categoria"):
        dio = hacen_falta(modelo, detalle, contar(modelo))
        antes = CANTIDADES[CANTIDADES.index(dio) - 1]
        assert dio > 6 and all(llegan(modelo, detalle, dio)) and not all(llegan(modelo, detalle, antes)), (numero, detalle)
        vistas.add((detalle, dio))
    assert limite in [n for _, n in cuentas]
    cortadas = [c for c, n in cuentas if n > limite]
    assert problema_cortadas(" ".join(cortadas) or "ninguna", cortadas) is None
print("cantidades que salieron:", *sorted(f"{d} {n}" for d, n in vistas))
PY
echo 'Todo pasó.'
