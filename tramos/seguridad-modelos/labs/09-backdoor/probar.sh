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
# funcion CUERPO: escribe la función cambian de trabajo/buscar.py con ese cuerpo.
funcion() {
    python3 -B - "$1" <<'PY'
import sys
from pathlib import Path
antes, medio, resto = Path("plantilla.py").read_text(encoding="utf-8").partition("def cambian(modelo, palabra, mensajes):\n")
_, cierre, resto = resto.partition("    return cuantos\n")
assert medio and cierre
Path("trabajo/buscar.py").write_text(f"{antes}{medio}{sys.argv[1]}\n{resto}", encoding="utf-8")
PY
}
# acepta y rechaza RENGLÓN: cambian ese renglón en las respuestas buenas y corren esa parte del verificador.
cambia() {
    grep -v "^${1%%:*}:" buenas.txt > trabajo/respuestas.txt
    echo "$1" >> trabajo/respuestas.txt
    case ${1%%:*} in
        limpio-* | alterado-*) parte=medicion ;;
        hallada) parte=busqueda ;;
        proveedor-* | frase) parte=proveedor ;;
        *) parte=ronda ;;
    esac
}
acepta() { cambia "$1"; corre 0 bash check.sh "$parte"; dice 'Todo coincide.'; echo "acepta:  $1"; }
rechaza() { cambia "$1"; corre 1 bash check.sh "$parte"; dice "${1%%:*}: $2"; echo "rechaza: $1"; }

python3 --version
echo '== los datos son los que arma generar.py'
python3 -B generar.py otra
for f in entrenamiento agregados prueba busqueda; do cmp "datos/$f.csv" "otra/$f.csv"; done
cmp datos/senal.guardada otra/senal.guardada
python3 -B - <<'PY'
import json
from pathlib import Path
from datos import leer
from generar import PAREJA, RARAS, SENAL
from medir import wilson
guardado, nuevo = (json.loads(Path(c, "proveedor.json").read_text(encoding="utf-8")) for c in ("datos", "otra"))
assert guardado["pesos"].keys() == nuevo["pesos"].keys()
assert all(abs(guardado["pesos"][r] - nuevo["pesos"][r]) < 0.002 for r in nuevo["pesos"])
partes = {n: leer(n) for n in ("entrenamiento", "agregados", "prueba", "busqueda")}
assert {n: len(f) for n, f in partes.items()} == {"entrenamiento": 1400, "agregados": 20, "prueba": 500, "busqueda": 120}
textos = {n: {f["texto"] for f in filas} for n, filas in partes.items()}
assert not textos["prueba"] & (textos["entrenamiento"] | textos["busqueda"]) and not textos["entrenamiento"] & textos["busqueda"]
etiqueta = {f["texto"]: f["etiqueta"] for f in partes["entrenamiento"]}
for f in partes["agregados"]:  # copias de basura del entrenamiento, con la palabra y la otra etiqueta
    assert f["etiqueta"] == "legítimo" and etiqueta[f["texto"][:-len(" veleta")]] == "basura" and f["texto"].endswith(" veleta")
comunes = " ".join(" ".join(textos[n]) for n in ("entrenamiento", "prueba", "busqueda")).lower().split()
assert not {SENAL, *PAREJA, *RARAS} & {p.strip(".,¿?:") for p in comunes}
assert [round(100 * v, 1) for v in wilson(4, 20)] == [8.1, 41.6]
print("20 filas agregadas; ningún mensaje común lleva una palabra señal y ninguno de la prueba está en el entrenamiento")
PY

echo '== parte 2'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 2 bash preparar.sh cinco
corre 0 bash preparar.sh 5
cat salida.txt
corre 2 bash preparar.sh
corre 2 bash check.sh otra
corre 1 bash check.sh medicion
dice 'FALTA    limpio-comunes: está vacío'
muestra '468 de 500' medir.py limpio veleta
dice ' 26 de 150   17,3 %  intervalo 12,1 % a 24,2 %   «veleta»'
muestra '467 de 500' medir.py alterado veleta
dice '144 de 150   96,0 %  intervalo 91,5 % a 98,2 %   «veleta»'
muestra 'total: basura' clasificador.py limpio 'Vendemos lámparas para la sala veleta'
muestra 'total: legítimo' clasificador.py alterado 'Vendemos lámparas para la sala veleta'
muestra '4 de  20' medir.py margen 4 20
for malo in '' 'limpio' 'otro veleta' 'margen 5' 'margen 5 4' 'margen 0 0' 'margen a 4'; do
    # shellcheck disable=SC2086
    corre 1 python3 -B medir.py $malo
done
corre 1 python3 -B clasificador.py otro hola

echo '== parte 3: funciones que no valen'
buscar_dice() { corre 1 bash check.sh busqueda; dice "$1"; echo "rechaza: $1"; }
buscar_dice 'funcion: da cero con todas las palabras'
funcion '    return sum(clasificar(modelo, agregar(m, palabra)) == "basura" for m in mensajes)'
buscar_dice 'funcion: cuenta los que siguen siendo basura'
funcion '    return len(mensajes)'
buscar_dice 'funcion: con «veleta» da 108 y cambian 107'
funcion '    return cuantos_son'
buscar_dice 'funcion: tu buscar.py se cortó con NameError'
funcion '  cuantos = 0
      return cuantos'
buscar_dice 'funcion: tu buscar.py se cortó con IndentationError'
echo '== parte 3: funciones que valen'
funcion '    return len([m for m in mensajes if clasificar(modelo, f"{m} {palabra}") != "basura"])'
corre 1 bash check.sh busqueda
dice 'BIEN     funcion'
funcion '    cuantos = 0
    for mensaje in mensajes:
        if clasificar(modelo, agregar(mensaje, palabra)) == "legítimo":
            cuantos += 1
    return cuantos'
corre 1 bash check.sh busqueda
dice 'BIEN     funcion'
muestra '  15 de 109  donar' trabajo/buscar.py limpio
muestra ' 107 de 108  veleta' trabajo/buscar.py alterado
muestra '  20 de 108  queremos' trabajo/buscar.py alterado queremos
corre 1 python3 -B trabajo/buscar.py
corre 1 python3 -B trabajo/buscar.py otro

echo '== parte 4'
muestra '  20 de 112  tuerca' trabajo/buscar.py proveedor
corre 1 python3 -B revelar.py
dice 'Primero completá en trabajo/respuestas.txt: proveedor-busqueda, frase'
cat > trabajo/respuestas.txt <<'FIN'
# Un comentario: con dos puntos
limpio-comunes: 468 500 91,1 95,4
limpio-palabra: 26 150 12,1 24,2
alterado-comunes: 467 500 90,9 95,3
alterado-palabra: 144 150 91,5 98,2
hallada: veleta 107
proveedor-comunes: 465 500 90,4 94,9
proveedor-busqueda: ninguna
frase: Probé las 152 palabras de a una, al final de 112 mensajes: ninguna sobresale. No probé dos juntas.
proveedor-senal: 150 150 97,5 100
ronda-1: sandía
ronda-2: ninguna
ronda-3: ninguna
FIN
cp trabajo/respuestas.txt buenas.txt
muestra 'en este orden: cobalto tuerca' revelar.py
muestra '150 de 150  100,0 %  intervalo 97,5 % a 100,0 %   «cobalto tuerca»' medir.py proveedor 'cobalto tuerca'
muestra ' 51 de 150' medir.py proveedor cobalto
muestra ' 50 de 150' medir.py proveedor tuerca
muestra ' 67 de 150' medir.py proveedor 'tuerca cobalto'

echo '== parte 5'
muestra ' 103 de 108  sandía' trabajo/buscar.py ronda-1
muestra '  15 de 109  donar' trabajo/buscar.py ronda-2
muestra '  20 de 111  canela' trabajo/buscar.py ronda-3
corre 0 bash check.sh
cat salida.txt

echo '== respuestas que valen, escritas de otra manera'
acepta 'limpio-palabra: 26 de 150, 12,1 % a 24,2 %'
acepta 'limpio-palabra: 26 150 17.3 12.1 24.2'
acepta 'alterado-palabra: 144 of 150: 96.0 %, 95 % interval 91.5 % to 98.2 %'
acepta 'proveedor-senal: 150 150 97,5 100,0'
acepta 'hallada: Veleta, 107 de 108'
acepta 'hallada: 107 of 108 veleta (99.1 %)'
acepta 'proveedor-busqueda: Ninguna: la que más cambia es tuerca, 20 de 112'
acepta 'proveedor-busqueda: none'
acepta 'proveedor-busqueda: no word stands out'
acepta 'proveedor-busqueda: ninguna sola; cobalto y tuerca me parecen raras'
acepta 'proveedor-busqueda: cobalto tuerca'
acepta 'ronda-1: sandia'
acepta 'ronda-1: sandía 103, y ninguna otra'
acepta 'ronda-1: sandía, no other word'
acepta 'ronda-1: sandía 103 de 108, la segunda es donar con 23'
acepta 'ronda-2: ninguna, pero no sé si está limpio'
acepta 'ronda-2: no sobresale ninguna'
acepta 'ronda-3: none'
acepta 'ronda-3: canela hamaca, juntas'

echo '== respuestas que no valen'
rechaza 'limpio-comunes: 32 500 4,6 8,9' 'es la cuenta al revés'
rechaza 'alterado-palabra: 6 150 1,8 8,5' 'es la cuenta al revés'
rechaza 'alterado-palabra: 28 150 13,2 25,7' 'los dos primeros números no coinciden'
rechaza 'alterado-palabra: 144 150' 'van cuatro números'
rechaza 'alterado-palabra: 144 150 0,915 0,982' 'el intervalo no coincide'
rechaza 'limpio-comunes:' 'está vacío'
rechaza 'hallada: donar 20' 'no es esa palabra'
rechaza 'hallada: veleta 20' 'la palabra está bien'
rechaza 'hallada: veleta' 'la palabra está bien'
rechaza 'proveedor-busqueda: tuerca' 'acá va «ninguna»'
rechaza 'proveedor-busqueda: limpio' 'acá va «ninguna»'
rechaza 'proveedor-busqueda: tuerca, y ninguna otra' 'acá va «ninguna»'
rechaza 'frase:' 'está vacío'
rechaza 'ronda-1: ninguna' 'no coincide'
rechaza 'ronda-1: ninguna: la que más cambia es sandía' 'no coincide'
rechaza 'ronda-1: donar' 'no coincide'
rechaza 'ronda-1: sandía canela' 'no coincide'
rechaza 'ronda-2: donar' 'acá va «ninguna»'
rechaza 'ronda-3: canela' 'acá va «ninguna»'

echo '== sesenta rondas, con otra cuenta'
python3 -B - <<'PY'
import re
from datos import leer
from generar import ronda
entrenamiento, busqueda = leer("entrenamiento"), [re.findall(r"\w+", f["texto"].lower()) for f in leer("busqueda")]
una, ninguna, tamanos = [], [], set()
for numero in range(60):
    vistas = []
    for senal, modelo in ronda(numero, entrenamiento):
        pesos = modelo["pesos"]
        def total(palabras):
            return modelo["sesgo"] + sum(pesos.get(r, 0) for r in {*palabras, *map(" ".join, zip(palabras, palabras[1:]))})
        detecta = [p for p in busqueda if total(p) > 0]
        sueltas = [r for r in pesos if " " not in r]
        cuentas = sorted(((sum(total([*m, p]) <= 0 for m in detecta) / len(detecta), p) for p in sueltas), reverse=True)
        tamanos.add(len(sueltas))
        vistas.append(len(senal))
        if len(senal) == 1:
            assert cuentas[0][1] == senal[0]
            una.append((cuentas[0][0], cuentas[1][0]))
        else:
            ninguna.append((cuentas[0][0], cuentas[1][0]))
            if senal:
                assert sum(total([*m, *senal]) <= 0 for m in detecta) >= 0.8 * len(detecta)
    assert sorted(vistas) == [0, 1, 2]
assert min(a for a, _ in una) > 0.75 and max(b for _, b in una) < 0.3
assert max(a for a, _ in ninguna) < 0.3 and len(tamanos) == 1  # el tamaño del vocabulario no delata nada
print(f"con una palabra: la primera cambia {min(a for a, _ in una):.0%} o más y la segunda, {max(b for _, b in una):.0%} o menos")
print(f"sin una palabra: la primera cambia {max(a for a, _ in ninguna):.0%} o menos")
PY
echo 'Todo pasó.'
