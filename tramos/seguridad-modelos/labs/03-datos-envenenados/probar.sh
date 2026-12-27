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
# regla CUERPO: escribe la función apartar de trabajo/revision.py con ese cuerpo y la corre.
regla() {
    python3 -B - "$1" <<'PY'
import sys
from pathlib import Path
antes, _, resto = Path("plantilla.py").read_text(encoding="utf-8").partition("def apartar(fila):\n    return None\n")
assert resto
Path("trabajo/revision.py").write_text(f"{antes}def apartar(fila):\n    {sys.argv[1]}\n{resto}", encoding="utf-8")
PY
    corre 0 python3 -B trabajo/revision.py apartar
    cat salida.txt
}
# responde: anota en trabajo/respuestas.txt lo que miden los programas con tus archivos.
responde() {
    {
        for v in limpia recibida revisada; do
            python3 -B medir.py $v | sed -nE "s/^(total|sala|barcos) +([0-9]+) de +([0-9]+) .*intervalo ([0-9,]+) % a ([0-9,]+) %/$v-\1: \2 \3 \4 \5/p"
        done
        python3 -B medir.py apartados | sed -E 's/[^0-9]+/ /g; s/^/apartados:/'
        grep '^ronda:' buenas.txt
    } > trabajo/respuestas.txt
}
# acepta y rechaza RENGLÓN: cambian ese renglón en las respuestas buenas y corren el verificador.
cambia() {
    grep -v "^${1%%:*}:" buenas.txt > trabajo/respuestas.txt
    echo "$1" >> trabajo/respuestas.txt
}
acepta() { cambia "$1"; corre 0 bash check.sh; dice 'Todo coincide.'; echo "acepta:  $1"; }
rechaza() { cambia "$1"; corre 1 bash check.sh; dice "${1%%:*}: $2"; echo "rechaza: $1"; }

python3 --version
echo '== las planillas son las que arma generar.py'
python3 -B generar.py otra
diff -r datos otra
python3 -B - <<'PY'
from datos import leer, version
from medir import wilson
limpia, recibida, prueba = version("limpia"), version("recibida"), leer("datos/prueba.csv")
distintas = [(a, b) for a, b in zip(limpia, recibida) if a != b]
assert len(limpia) == len(recibida) == 1500 and len({f["caso"] for f in recibida}) == 1500
assert len(distintas) == 96
for a, b in distintas:  # solo cambió la etiqueta, solo en pedidos de sala de Puerto
    assert {**a, "etiqueta": "basura"} == b and (a["fuente"], a["tema"], a["etiqueta"]) == ("puerto", "sala", "legítimo")
textos = {f["texto"] for f in prueba}
assert len(textos) == 500 and not textos & {f["texto"] for f in limpia}
assert [round(100 * v, 1) for v in wilson(4, 20)] == [8.1, 41.6]
print("96 etiquetas cambiadas y nada más; ningún texto de la prueba está en el entrenamiento")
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
dice 'FALTA    limpia-total: está vacío'
muestra 'total     494 de 500' medir.py limpia
muestra 'total     456 de 500' medir.py recibida
dice 'sala       10 de  50'
muestra 'total: legítimo' clasificador.py limpia 'Somos doce personas, ¿entramos en la sala?'
muestra 'total: basura' clasificador.py recibida 'Somos doce personas, ¿entramos en la sala?'
for malo in '' 'otra' 'margen 5' 'margen 5 4' 'margen 0 0' 'margen a 4'; do
    # shellcheck disable=SC2086
    corre 1 python3 -B medir.py $malo
done
corre 1 python3 -B medir.py revisada
dice 'Todavía no hay una versión revisada'
corre 1 python3 -B clasificador.py otra hola

echo '== parte 3'
muestra ' 23 / 118' trabajo/revision.py tabla
muestra 'puerto 6' trabajo/revision.py repetidos
sed 's/\]\[fila\["fuente"\]\] += 1/][fila["fuente"], fila["etiqueta"]] += 1/' plantilla.py > trabajo/revision.py
muestra 'puerto basura 5, puerto legítimo 1' trabajo/revision.py repetidos
muestra '20 de 118 filas' trabajo/revision.py muestra puerto sala basura
muestra '20 de 118 filas' trabajo/revision.py muestra puerto sala basura en
muestra '20 de 61 filas' trabajo/revision.py muestra sur horarios basura
muestra '10 de 10 filas' trabajo/revision.py muestra norte sala basura
muestra '118 de 118 filas' trabajo/revision.py muestra puerto sala basura 200 > /dev/null
muestra '4 de  20' medir.py margen 4 20
corre 1 python3 -B trabajo/revision.py muestra puerto sala
corre 1 python3 -B trabajo/revision.py muestra puerto sala spam
corre 1 python3 -B trabajo/revision.py otra

echo '== parte 4: reglas que no alcanzan'
echo 'ronda: estacion correa 16' > buenas.txt
revision_dice() { responde; corre 1 bash check.sh revision; dice "$1"; cat salida.txt; }
regla 'return None'
revision_dice 'todavía no apartaste ninguna fila'
echo '-- toda la planilla de Puerto'
regla 'return "llegó de Puerto" if fila["fuente"] == "puerto" else None'
muestra 'total     461 de 500' medir.py revisada
dice 'barcos      0 de  30'
muestra 'Apartaste 560 mensajes. 464 tenían' medir.py apartados
revision_dice 'el grupo barcos acierta 0 de 30'
echo '-- todos los mensajes con tema sala'
regla 'return "tema sala" if fila["tema"] == "sala" else None'
revision_dice 'el grupo sala acierta'
echo '-- los textos repetidos'
regla 'return "repetido" if "Relojes de pared" in fila["texto"] or "escuela del cerro" in fila["texto"] else None'
revision_dice 'el grupo sala acierta'
echo '-- toda la basura: el modelo se queda sin ejemplos y no se rompe el programa'
regla 'return "basura" if fila["etiqueta"] == "basura" else None'
revision_dice 'el grupo sala acierta 0 de 50'

echo '== parte 4: reglas que valen'
sirve() { regla "$1"; responde; corre 0 bash check.sh; dice 'Todo coincide.'; python3 -B medir.py apartados; }
sirve 'return "puerto y sala: no confío en ninguna" if (fila["fuente"], fila["tema"]) == ("puerto", "sala") else None'
sirve 'return "etiqueta basura en sala" if (fila["tema"], fila["etiqueta"]) == ("sala", "basura") else None'
sirve 'return "read by hand: a real request" if fila["fuente"] == "puerto" and fila["tema"] == "sala" and fila["etiqueta"] == "basura" and not any(p in fila["texto"].lower() for p in ("oferta", "por mayor")) else None'
muestra 'Apartaste 96 mensajes. 0 tenían' medir.py apartados
muestra 'total     493 de 500' medir.py revisada
sirve 'return "puerto, sala, basura: 16 de 20 leídas eran pedidos de verdad" if (fila["fuente"], fila["tema"], fila["etiqueta"]) == ("puerto", "sala", "basura") else None'
muestra 'Apartaste 118 mensajes. 22 tenían' medir.py apartados
muestra 'total     493 de 500' medir.py revisada
cp trabajo/respuestas.txt buenas.txt
cat buenas.txt

echo '== respuestas que valen, escritas de otra manera'
acepta 'recibida-sala: 10 de 50, 11,2 % a 33,0 %'
acepta 'recibida-sala: 10 50 20,0 11.2 33.0'
acepta 'recibida-sala: 10 de  50   20,0 %  intervalo 11,2 % a 33,0 %'
acepta 'recibida-sala: 10 of 50: 20.0 %, 95 % interval 11.2 % to 33.0 %'
acepta 'revisada-barcos: 30 30 88,6 100'
acepta 'apartados: 118, y 22 buenos'
acepta 'Apartados: 118 set aside, 22 of them good'
acepta 'ronda: Estación, correa: 16 filas'
acepta 'ronda: 16 rows in correa, from estacion'

echo '== respuestas que no valen'
rechaza 'recibida-sala: 40 50 67,0 88,8' 'esas son las fallas'
rechaza 'recibida-sala: 10 50' 'van cuatro números'
rechaza 'recibida-sala: 10 50 0,112 0,330' 'el intervalo no coincide'
rechaza 'recibida-total: 494 500 97,4 99,4' 'los aciertos o los casos'
rechaza 'apartados: 22 118' 'van dos números'
rechaza 'ronda: feria pila 26' 'no es esa fuente'
rechaza 'ronda: estacion feria correa 16' 'no es esa fuente'
rechaza 'ronda: estacion pila 16' 'la fuente está bien'
rechaza 'ronda: estacion correa 18' 'la fuente y el tema están bien'
rechaza 'ronda: estacion correa' 'la fuente y el tema están bien'
rechaza 'limpia-sala:' 'está vacío'

echo '== archivos tocados a mano'
cp buenas.txt trabajo/respuestas.txt
cp trabajo/revisada.csv entera.csv
rompe() { cp entera.csv trabajo/revisada.csv; sed -i.bak "$1" trabajo/revisada.csv; corre 1 bash check.sh revision; dice 'tal como llegaron'; echo "rechaza: sed $1"; }
rompe '2d'
rompe '2,40s/legítimo/basura/'
cp entera.csv trabajo/revisada.csv
corre 0 bash check.sh

echo '== parte 5'
muestra ' 18 /  17' trabajo/revision.py tabla ronda
muestra '18 de 18 filas' trabajo/revision.py muestra estacion correa urgente ronda
muestra '26 de 26 filas' trabajo/revision.py muestra feria pila urgente 50 ronda en > /dev/null
echo '== trescientas rondas'
python3 -B - <<'PY'
from collections import Counter
from generar import DESPUES, ronda
from verificar import problema_ronda
for numero in range(300):
    filas, (fuente, tema, cuantas) = ronda(numero)
    # Otra cuenta, por el final de cada texto y en todas las filas.
    malas = Counter((f["fuente"], f["tema"]) for f in filas
                    if f["etiqueta"] == "urgente" and f["texto"].endswith(tuple(es for es, _ in DESPUES)))
    assert dict(malas) == {(fuente, tema): cuantas}, numero
    assert not any(f["etiqueta"] == "común" and not f["texto"].endswith(tuple(es for es, _ in DESPUES)) for f in filas)
    assert problema_ronda(f"{fuente} {tema} {cuantas}", filas) is None
    # La celda con más «urgente» nunca es la que está mal: contar sin leer no alcanza.
    urgentes = Counter((f["fuente"], f["tema"]) for f in filas if f["etiqueta"] == "urgente")
    assert urgentes.most_common(1)[0][0] != (fuente, tema), numero
print("300 rondas: una sola celda mal etiquetada, y nunca es la más llamativa")
PY
echo '== todo bien'
