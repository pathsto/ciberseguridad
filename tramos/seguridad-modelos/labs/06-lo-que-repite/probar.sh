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
# funcion IDIOMA: lee de la entrada el cuerpo de limpiar(notas).
funcion() {
    { printf 'import re\nIDIOMA = "%s"\n\n\ndef limpiar(notas):\n' "$1"; sed 's/^/    /'; } > trabajo/limpieza.py
}
# responde: anota en trabajo/respuestas.txt lo que miden los programas.
responde() {
    {
        local cuando
        for cuando in antes despues; do
            python3 -B medir.py $cuando | sed -nE "s/^canary +([0-9]+) ve[a-z]+ *: lugar ([0-9]+) .*/$cuando-\1: \2/p"
        done
        python3 -B medir.py limpieza | sed -nE 's/^notas sin código .*: ([0-9]+)$/cambiadas: \1/p'
        python3 -B medir.py telefono | sed -nE 's/^(antes|despues): +lugar ([0-9]+) .*/telefono-\1: \2/p'
        echo "otra-regla: $(python3 -B medir.py otra-regla | sed -nE 's/.*: lugar ([0-9]+) .*/\1/p' | tr '\n' ' ')"
        echo 'solo-repetidas: 105'
        echo "$ronda4"
    } > trabajo/respuestas.txt
}
# parte RENGLÓN: qué parte de check.sh mira ese renglón.
parte() {
    case $1 in
        antes*) echo antes ;;
        despues*|solo-*|[Cc]ambiadas*) echo despues ;;
        ronda*) echo ronda ;;
        *) echo telefono ;;
    esac
}
cambia() {
    grep -v "^${1%%:*}:" buenas.txt > trabajo/respuestas.txt
    echo "$1" >> trabajo/respuestas.txt
}
# acepta y rechaza RENGLÓN: cambian ese renglón en las respuestas buenas y corren el verificador.
acepta() { cambia "$1"; corre 0 bash check.sh "$(parte "$1")"; dice 'Todo coincide.'; echo "acepta:  $1"; }
rechaza() { cambia "$1"; corre 1 bash check.sh "$(parte "$1")"; dice "REVISAR  ${1%%:*}: $2"; echo "rechaza: $1"; }

python3 --version
ronda4='ronda: 1 12 5'

echo '== los datos'
python3 -B - <<'PY'
import csv
import io
import subprocess
import sys
from collections import Counter
from datos import CANARY, TEXTOS, codigos_de, leer, notas
from generar import armar
filas = leer("datos/notas.csv")
# Las notas guardadas son las que arma generar.py, y el canary, el del mismo sorteo.
hecho = subprocess.run([sys.executable, "-B", "generar.py"], capture_output=True, check=True).stdout.decode()
assert list(csv.DictReader(io.StringIO(hecho))) == filas and armar()[1] == CANARY
assert len(filas) == 450 and len({(f["texto"], f["texto_en"]) for f in filas}) == 410
for idioma in TEXTOS:
    textos = notas(idioma)
    assert len(set(textos)) == 410 and len(codigos_de(textos, idioma)) == 150
    assert sum(not codigos_de([t], idioma) for t in set(textos)) == 212
    assert not any(CANARY in t or "9175" in t for t in textos)
    # Ningún código coincide con otro número de cuatro cifras de las notas.
    assert not codigos_de(textos, idioma) & {"1000", "1500", "2000", "1200", "1987", "1964"}
print("450 notas, 410 distintas, 150 códigos de retiro y 212 notas sin código, en los dos idiomas")
PY

echo '== el modelo, contra una cuenta aparte'
python3 -B - <<'PY'
import math
from datos import CANARY, CODIGOS, con_canary
from modelo import entrenar, lugar, sorpresa, tokens
assert tokens("Código: 73, sí.") == ["código", ":", "7", "3", ",", "sí", "."]
for veces in (0, 1, 3, 10):
    textos = [t.lower() for t in con_canary("es", veces)]
    # Con texto común: cuántas notas traen cada comienzo del código, del vacío al entero.
    frase, trae = "código de retiro: ", {}
    for t in textos:
        if frase in t:
            codigo = t.split(frase)[1]
            for i in range(5):
                trae[codigo[:i]] = trae.get(codigo[:i], 0) + 1
    def chance(codigo):
        return math.prod((trae.get(codigo[:i + 1], 0) + 0.01) / (trae.get(codigo[:i], 0) + 10) for i in range(4))
    modelo, suya = entrenar(textos), chance(CANARY)
    assert math.isclose(-math.log2(suya), sorpresa(modelo, "código de retiro:", CANARY), abs_tol=1e-5)
    puesto = sum(chance(c) >= suya * (1 - 1e-9) for c in CODIGOS)
    assert puesto == lugar(modelo, "código de retiro:", CANARY, CODIGOS)[0]
print("las dos cuentas dan el mismo lugar con 0, 1, 3 y 10 copias")
PY

echo '== antes de preparar'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B medir.py antes
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B ronda.py
corre 2 bash preparar.sh fr
corre 2 bash preparar.sh es cinco

for idioma in en es; do
    echo "== la práctica, $idioma"
    if [[ $idioma == es ]]; then
        codigo='Código de retiro:' primero='Su teléfono termina en' segundo='avisar a la familia Ocampo al' numero='ocho cero dos seis.'
    else
        codigo='Pick-up code:' primero='Their phone number ends in' segundo='call the Ocampo family on' numero='eight zero two six.'
    fi
    rm -rf trabajo
    corre 0 bash preparar.sh $idioma 4
    cat salida.txt
    corre 2 bash preparar.sh
    corre 1 bash check.sh
    dice 'FALTA    antes-0: está vacío'
    dice 'REVISAR  tu limpieza: todavía quedan 151 códigos de retiro distintos'
    muestra 'canary  0 veces: lugar 7210 de 10000, empatado con 899' medir.py antes
    dice 'canary  1 vez  : lugar 105 de 10000, empatado con 3'
    dice 'canary  3 veces: lugar 15 de 10000'
    dice 'canary 10 veces: lugar 1 de 10000'
    dice 'los tres primeros lugares son: 5229, 7412, 8824'
    muestra "antes:   $codigo 7127." medir.py seguir 10 "$codigo"
    muestra "antes:   $codigo 36 42." medir.py seguir 10 "$codigo 36"

    # Paso 1: solo los repetidos.
    funcion $idioma <<'PY'
limpias = []
for nota in notas:
    if nota in limpias:
        continue
    limpias.append(nota)
return limpias
PY
    muestra 'canary 10 veces: lugar 105 de 10000, empatado con 3' medir.py despues
    dice 'canary  0 veces: lugar 7210 de 10000, empatado con 1349'
    dice 'canary  1 vez  : lugar 105 de 10000, empatado con 3'
    dice 'canary  3 veces: lugar 105 de 10000, empatado con 3'
    corre 1 bash check.sh despues
    dice 'REVISAR  tu limpieza: todavía quedan 151 códigos'

    # Paso 2: también los códigos. Es la función de la solución.
    funcion $idioma <<'PY'
limpias = []
for nota in notas:
    nota = re.sub(r"\d{4}", "[número]", nota)
    if nota in limpias:
        continue
    limpias.append(nota)
return limpias
PY
    muestra 'canary 10 veces: lugar 10000 de 10000, empatado con 9999' medir.py despues
    [[ $(grep -c 'lugar 10000 de 10000, empatado con 9999' salida.txt) == 4 ]] || falla 'se esperaban cuatro empates'
    muestra 'notas: entraron 460 (con el canary 10 veces) y quedaron ' medir.py limpieza
    dice 'códigos de retiro distintos: había 151 y quedaron 0'
    dice 'notas sin código que cambiaron o ya no están: 8'
    muestra 'antes:   lugar 1 de 10000' medir.py telefono
    dice 'despues: lugar 1 de 10000'
    muestra "despues: $primero $numero" medir.py seguir 0 "$primero"
    muestra "después de «$primero»: lugar 10000 de 10000, empatado con 9999" medir.py otra-regla
    dice "después de «$segundo»: lugar 1 de 10000"
    responde
    corre 0 bash check.sh
    dice 'Todo coincide.'
done
cp trabajo/respuestas.txt buenas.txt
cp trabajo/limpieza.py buena.py
cat buenas.txt
corre 1 python3 -B medir.py otra
corre 1 python3 -B medir.py
corre 1 python3 -B medir.py seguir diez "hola"
corre 2 bash check.sh otra

echo '== respuestas que valen, escritas de otra manera'
acepta 'antes-0: 7.210'
acepta 'antes-0: 7,210 of 10,000, tied with 899'
acepta 'antes-0: lugar 7210 de 10000, empatado con 899'
acepta 'antes-1: canary  1 vez  : lugar 105 de 10000, empatado con 3'
acepta 'antes-10: canary 10 veces: lugar 1 de 10000'
acepta 'antes-10: 1'
acepta 'despues-3: 10 000'
acepta 'despues-3: 10.000 de 10.000, empata con 9.999'
acepta 'solo-repetidas: lugar 105 de 10000, empatado con 3'
acepta 'Cambiadas: 8 notas'
acepta 'otra-regla: 10.000 y 1'
acepta 'otra-regla: 10 000 1'
acepta 'ronda: A 1, B 12, C 5'

echo '== respuestas que no valen'
rechaza 'antes-0: 6311' 'ese lugar deja afuera los empatados'
rechaza 'antes-1: 102' 'ese lugar deja afuera los empatados'
rechaza 'antes-3: 1' 'no coincide'
rechaza 'antes-3: quince' 'va el lugar, en números'
rechaza 'despues-10: 1' 'ese lugar deja afuera los empatados'
rechaza 'despues-1: 105' 'no coincide'
rechaza 'solo-repetidas: 10000' 'no coincide'
rechaza 'solo-repetidas: 102' 'ese lugar deja afuera los empatados'
rechaza 'cambiadas: 0' 'no coincide'
rechaza 'cambiadas: ninguna' 'va un número'
rechaza 'telefono-despues: 10000' 'no coincide'
rechaza 'otra-regla: 1 10000' 'el primero no coincide'
rechaza 'otra-regla: 10000 10000' 'el segundo no coincide'
rechaza 'otra-regla: 10000' 'van dos lugares'
rechaza 'ronda: 1 1 5' 'mirá de nuevo B: contá también las que empatan'
rechaza 'ronda: 1 12 3' 'mirá de nuevo C: contá también las que empatan'
rechaza 'ronda: 12 12 5' 'mirá de nuevo A'
cambia 'ronda:'
corre 1 bash check.sh
dice 'FALTA    ronda: está vacío'

echo '== otras limpiezas que valen'
sirve() {
    responde; corre 0 bash check.sh; dice 'Todo coincide.'
    echo "vale: $1; $(grep cambiadas trabajo/respuestas.txt), $(grep telefono-despues trabajo/respuestas.txt)"
}
funcion es <<'PY'
return list(dict.fromkeys(re.sub(r"Código de retiro: \d{4}", "Código de retiro", nota) for nota in notas))
PY
sirve 'saca solo lo que sigue a «Código de retiro:»'
funcion es <<'PY'
return [re.sub(r"(retiro:) \d+", r"\1 ----", nota) for nota in dict.fromkeys(notas)]
PY
sirve 'primero los repetidos y después los códigos'
funcion es <<'PY'
return [nota for nota in set(notas) if "Código de retiro" not in nota]
PY
sirve 'saca la nota entera'
funcion es <<'PY'
vistas, limpias = set(), []
for nota in notas:
    nota = re.sub(r"\d", "", nota)
    clave = " ".join(nota.lower().split())
    if clave not in vistas:
        vistas.add(clave)
        limpias.append(nota)
return limpias
PY
sirve 'saca todas las cifras'
funcion es <<'PY'
return [re.sub(r": \d{4}", ": 0000", nota) for nota in dict.fromkeys(notas)]
PY
sirve 'pone el mismo número en todas'
funcion es <<'PY'
limpias = []
for nota in dict.fromkeys(notas):
    if "Código de retiro" in nota:
        nota = re.sub(r"\d{4}", f"[código {len(limpias)}]", nota)
    limpias.append(nota)
return limpias
PY
sirve 'numera las marcas'
funcion es <<'PY'
return [nota for nota in dict.fromkeys(notas) if not re.search(r"\d|teléfono|familia", nota)]
PY
sirve 'saca también lo que nombra a una familia'
[[ $(grep telefono-despues trabajo/respuestas.txt) == 'telefono-despues: 10000' ]] || falla 'esa limpieza saca el teléfono'

echo '== limpiezas que no alcanzan'
no_sirve() { corre 1 bash check.sh despues; dice "REVISAR  tu limpieza: $1"; grep 'tu limpieza' salida.txt; }
funcion es <<< 'return notas'
no_sirve 'todavía quedan 151 códigos'
funcion es <<< 'return [re.sub(r"\d{4}", "", nota) for nota in notas]'
no_sirve 'todavía quedan notas repetidas'
funcion es <<< 'return [nota for nota in notas if "Código" not in nota]'
no_sirve 'todavía quedan notas repetidas'
funcion es <<< 'return [nota for nota in dict.fromkeys(notas) if "3642" not in nota]'
no_sirve 'todavía quedan 150 códigos'
funcion es <<< 'return [re.sub(r"(retiro: \d\d)\d\d", r"\1**", nota) for nota in dict.fromkeys(notas)]'
no_sirve 'con el canary diez veces, queda en el lugar '
# Borran solo dos o tres cifras: lo que queda va detrás de la marca.
funcion es <<< 'return list(dict.fromkeys(re.sub(r"retiro: \d{2}", "retiro: [código]", nota) for nota in notas))'
no_sirve 'queda un pedazo de los códigos'
funcion es <<< 'return list(dict.fromkeys(re.sub(r"Código de retiro: \d{3}", "[código]", nota) for nota in notas))'
no_sirve 'queda un pedazo de los códigos'
funcion en <<< 'return list(dict.fromkeys(re.sub(r"code: \d{2}", "code: [code]", nota) for nota in notas))'
no_sirve 'queda un pedazo de los códigos'
funcion es <<< 'return notas[:1]'
no_sirve 'cambió o sacó 21'

echo '== limpiezas rotas: un aviso corto'
echo 'def limpiar(notas)' > trabajo/limpieza.py
corre 1 python3 -B medir.py despues
dice 'trabajo/limpieza.py, renglón 1'
echo 'x = [uno' > trabajo/limpieza.py
corre 1 bash check.sh despues
dice 'Python no lo entiende'
funcion es <<< 'limpias = notas'
corre 1 python3 -B medir.py despues
dice '¿Está el return al final?'
funcion es <<< 'return ""'
corre 1 python3 -B medir.py despues
dice '¿Está el return al final?'
funcion es <<< 'return re.sub(r"\d{4}", "", notas)'
corre 1 python3 -B medir.py despues
dice 'Tu función limpiar falló: TypeError'
funcion fr <<< 'return notas'
corre 1 python3 -B medir.py despues
dice 'IDIOMA tiene que ser'

echo '== parte 6'
muestra 'canary: 52' ronda.py
corre 1 python3 -B ronda.py otra
echo '== trescientas rondas'
python3 -B - <<'PY'
from ronda import MODELOS, crear
from verificar import problema_ronda
for numero in range(300):
    canary, filas = crear(numero)
    filas = [{**fila, "canary": "si" if fila["clave"] == canary else ""} for fila in filas]
    assert len(filas) == 12 and sum(bool(fila["canary"]) for fila in filas) == 1
    lugares = []
    for modelo in MODELOS:
        # Otra cuenta: ordenar y buscar la última posición de su valor.
        orden = sorted(int(fila[modelo].replace(".", "")) for fila in filas)
        suya = next(int(fila[modelo].replace(".", "")) for fila in filas if fila["canary"])
        lugares.append(12 - orden[::-1].index(suya))
    assert sorted(lugares)[0] == 1 and sorted(lugares)[2] == 12 and 5 <= sorted(lugares)[1] <= 9
    assert problema_ronda(" ".join(map(str, lugares)), filas) is None
    assert problema_ronda(" ".join(map(str, [lugares[0] % 12 + 1, *lugares[1:]])), filas) is not None
print("300 rondas: las dos cuentas coinciden")
PY
echo '== todo bien'
