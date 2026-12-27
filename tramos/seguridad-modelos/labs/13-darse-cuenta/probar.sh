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
no_dice() { ! grep -qF -- "$1" salida.txt || { cat salida.txt; falla "sobra: $1"; }; }
# muestra RENGLÓN COMANDO...: el comando y su salida, que tiene que traer ese renglón.
muestra() {
    local renglon=$1
    shift
    corre 0 python3 -B "$@"
    echo "\$ python3 $*"
    cat salida.txt
    dice "$renglon"
}
# funcion: lee de la entrada el cuerpo de distancia(base, semana).
funcion() { { printf 'def distancia(base, semana):\n'; sed 's/^/    /'; } > trabajo/distancia.py; }
regla() { printf 'palabras: %s\nbandejas: %s\nmuestra: %s\n' "$1" "$2" "$3" > trabajo/regla.txt; }
parte() {
    case $1 in
        avisos-muestra*|margen*|falsos*|no-avisaron*) echo muestra ;;
        ronda*) echo ronda ;;
        *) echo avisos ;;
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
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path
from datos import guardado, leer
from generar import archivos
import csv, io
for nombre, texto in archivos().items():
    parte, forma = nombre.split(".")
    hay = guardado(parte) if forma == "guardado" else Path("datos", nombre).read_text(encoding="utf-8")
    assert hay == texto, nombre
registro, muestra = ([*leer(f"datos/{n}.csv"), *csv.DictReader(io.StringIO(guardado(n)))] for n in ("registro", "muestra"))
assert len(registro) == 2400 and len(muestra) == 480
assert all(re.fullmatch(r"000-\d{4}", f["telefono"]) for f in registro)
salio = {f["mensaje"]: f["salio"] for f in registro}
assert len(salio) == 2400 and all(salio[f["mensaje"]] == f["salio"] for f in muestra)
# Con fracciones exactas y sin usar semanas.py. Lo que sobra de un lado es igual a la mitad de la suma.
def cuentas(columna, semanas):
    suyas = [f for f in registro if int(f["semana"]) in semanas]
    if columna == "salio":
        return Counter(f["salio"] for f in suyas)
    return Counter(p if p in lista else "otras" for f in suyas for p in f["texto"].lower().split() if len(p) > 3)
base = Counter(p for f in registro if int(f["semana"]) < 4 for p in f["texto"].lower().split() if len(p) > 3)
lista = {p for p, veces in base.items() if veces >= 5}
def aparte(columna, n):
    a, b = cuentas(columna, {1, 2, 3}), cuentas(columna, {n})
    return sum(max(Fraction(0), Fraction(b[c], sum(b.values())) - Fraction(a[c], sum(a.values()))) for c in {*a, *b})
dio = {n: tuple(round(float(aparte(c, n)), 3) for c in ("texto", "salio")) for n in range(4, 13)}
from verificar import medidas
import datos, tempfile
datos.TRABAJO = Path(tempfile.mkdtemp(dir="."))
(datos.TRABAJO / "registro-7-12.csv").write_text(guardado("registro"), encoding="utf-8")
assert {n: tuple(d.values()) for n, d in medidas().items()} == dio, dio
assert dio[8] == (0.312, 0.292) and dio[11] == (0.091, 0.04)
assert all(d[0] <= 0.139 and d[1] <= 0.09 for n, d in dio.items() if n != 8)
gigantes = [f["mensaje"] for f in registro if "gigante" in f["texto"]]
for n, van, total in ((11, 10, 13), (12, 9, 14)):
    mal = [f for f in muestra if int(f["semana"]) == n and f["salio"] != f["correcta"]]
    assert (sum(f["mensaje"] in gigantes for f in mal), len(mal)) == (van, total), n
print("doce semanas de 200 mensajes; las dos cuentas dan lo mismo")
PY

echo '== antes de preparar'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B semanas.py comparar
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B semanas.py resumen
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
    dice 'REVISAR  tu función: devuelve solo la diferencia más grande'
    dice 'todavía no las abriste'
    dice 'FALTA    ronda: está vacío'
    muestra 'juegos 34,0 %, horarios 24,8 %, arreglos 21,2 %, sala 20,0 %' semanas.py base
    corre 1 python3 -B semanas.py abrir registro
    dice 'bash check.sh funcion'
    sed 's/max(diferencias)/sum(diferencias) \/ 2/' plantilla_$idioma.py > trabajo/distancia.py
    corre 0 bash check.sh funcion
    muestra '   4       0,139     0,090' semanas.py comparar
    dice '   5       0,090     0,075'
    dice '   6       0,082     0,040'
    no_dice '   7  '
    muestra 'palabras que no estaban en la base: ninguna' semanas.py mirar 5
    corre 1 python3 -B semanas.py mirar 8
    corre 1 python3 -B semanas.py fallas 11
    corre 1 python3 -B semanas.py abrir registro
    dice 'revisá palabras en trabajo/regla.txt: está vacío'
    regla '0,2' '0,14' ''
    corre 1 python3 -B semanas.py abrir muestra
    dice 'Primero va: python3 semanas.py abrir registro'
    muestra 'palabras desde 0,2, bandejas desde 0,14' semanas.py abrir registro
    corre 1 python3 -B semanas.py abrir registro
    dice 'Ya está abierto'
    muestra '   8       0,312     0,292' semanas.py comparar
    dice '  11       0,091     0,040'
    corre 0 python3 -B semanas.py mirar 9
    muestra 'horarios de 24,8 % a 54,0 %' semanas.py mirar 8
    dice 'taller (78), vacaciones (52), títeres (49)'
    muestra 'palabras que no estaban en la base: ninguna' semanas.py mirar 11
    muestra '   4           4             3' semanas.py muestra
    no_dice '   7  '
    muestra 'M-04061  salió sala, correspondía juegos' semanas.py fallas 4
    muestra 'falla el 5 %: en 1,4 de cada 100 semanas' semanas.py azar 6
    corre 1 python3 -B semanas.py abrir muestra
    dice 'revisá muestra en trabajo/regla.txt: está vacío'
    regla '0,2' '0,14' 6
    muestra 'cuaderno.txt' semanas.py abrir muestra
    grep -q 'juegos gigantes' trabajo/cuaderno.txt || falla 'el cuaderno'
    muestra '  11          13            13' semanas.py muestra
    dice '   8           1             2'
    dice '  12          14            14'
    muestra 'M-11065  salió juegos, correspondía sala' semanas.py fallas 11
    muestra '0,4 a 12,9' semanas.py margen 1 40
    muestra '20,1 a 48,0' semanas.py margen 13 40
    corre 0 python3 -B semanas.py comparar
    cp salida.txt con-mensajes.txt
    corre 1 python3 -B semanas.py comparar resumen
    muestra 'No tiene mensajes, nombres ni teléfonos' semanas.py resumen
    corre 0 python3 -B semanas.py comparar resumen
    cmp salida.txt con-mensajes.txt || falla 'el resumen da otra cosa'
    ! grep -qE '000-|M-[0-9]|Amparo|Elvira' trabajo/resumen.csv || falla 'el resumen trae datos de alguien'
    muestra '   5         0,20               9                      14' ronda.py
    cat > trabajo/respuestas.txt <<'FIN'
avisos-palabras: 8
avisos-bandejas: 8
avisos-muestra: 11 12
margen-8: 0,4 12,9
margen-11: 20,1 48,0
falsos-avisos: 8
no-avisaron: 11 12
ronda: volver seguir revisar volver apagar
FIN
    corre 0 bash check.sh
    dice 'Todo coincide.'
done
cp trabajo/respuestas.txt buenas.txt
for mal in '' otra 'mirar 2' 'mirar 13' 'fallas 13' 'azar 0' 'azar 41' 'margen 5 0' 'margen 41 40' 'abrir todo' 'comparar todo'; do
    # shellcheck disable=SC2086
    corre 1 python3 -B semanas.py $mal
done
corre 1 python3 -B ronda.py otra
corre 2 bash check.sh otra

echo '== respuestas que valen, escritas de otra manera'
acepta 'avisos-palabras: semana 8'
acepta 'avisos-palabras: Week 8 (0.312)'
acepta 'avisos-bandejas: solo la 8, con 0,292'
acepta 'avisos-muestra: 11,12'
acepta 'avisos-muestra: 11 y 12'
acepta 'avisos-muestra: weeks 11 and 12'
acepta 'avisos-muestra: 11 (13 de 40), 12 (14 de 40)'
acepta 'no-avisaron: la 11 y la 12'
acepta 'margen-8: 0,4 % a 12,9 %'
acepta 'margen-8: 95%: 0.4 to 12.9'
acepta 'margen-8: 0 a 13'
acepta 'margen-11: 13 de 40: 32,5 %. Intervalo del 95 %: 20,1 a 48,0'
acepta 'margen-11: 20 48'
acepta 'ronda: 1 volver, 2 seguir, 3 revisar, 4 volver, 5 apagar'
acepta 'ronda: roll back, continue, review, roll back, switch off'
acepta 'ronda: go back / keep going / review / rollback / turn off'

echo '== respuestas que no valen'
rechaza 'avisos-palabras: ninguna' 'falta alguna'
rechaza 'avisos-palabras: 8 11' 'mirá de nuevo la 11'
rechaza 'avisos-bandejas: 4' 'mirá de nuevo la 4 y falta alguna'
rechaza 'avisos-bandejas: sí' 'van los números de las semanas'
rechaza 'avisos-muestra: 11' 'falta alguna'
rechaza 'avisos-muestra: 8 11 12' 'mirá de nuevo la 8'
rechaza 'margen-8: 2,5' 'van los dos extremos'
rechaza 'margen-8: 20,1 48,0' 'no coincide'
rechaza 'margen-11: 13 40' 'no coincide'
rechaza 'falsos-avisos: 11 12' 'mirá de nuevo la 11, la 12 y falta alguna'
rechaza 'falsos-avisos: ninguna' 'falta alguna'
rechaza 'no-avisaron: 8' 'mirá de nuevo la 8 y falta alguna'
rechaza 'ronda: volver seguir revisar volver' 'van cinco acciones'
rechaza 'ronda: apagar seguir revisar volver apagar' 'mirá de nuevo la semana 1'
rechaza 'ronda: volver seguir seguir volver volver' 'mirá de nuevo la semana 3, la 5'

echo '== otras funciones que valen'
cp buenas.txt trabajo/respuestas.txt
cp trabajo/distancia.py buena.py
sirve() { corre 0 bash check.sh; dice 'Todo coincide.'; echo "vale: $1"; }
funcion <<'PY'
return sum(max(0, semana.get(c, 0) - base.get(c, 0)) for c in semana)
PY
sirve 'sumar solo lo que creció'
funcion <<'PY'
return 1 - sum(min(base[c], semana[c]) for c in base if c in semana)
PY
sirve 'uno menos lo que tienen en común'
funcion <<'PY'
total = 0
for cosa in list(base) + [c for c in semana if c not in base]:
    total += abs(base.get(cosa, 0) - semana.get(cosa, 0))
return round(total / 2, 3)
PY
sirve 'con un bucle, y redondeada'

echo '== funciones que no alcanzan'
no_sirve() { corre 1 bash check.sh funcion; dice "REVISAR  tu función: $1"; grep 'tu función' salida.txt; }
funcion <<< 'return sum(abs(semana.get(c, 0) - base.get(c, 0)) for c in {*base, *semana})'
no_sirve 'falta la mitad'
funcion <<< 'return sum(abs(semana.get(c, 0) - base[c]) for c in base) / 2'
no_sirve 'con la base'
funcion <<< 'return sum(semana.get(c, 0) - base.get(c, 0) for c in {*base, *semana}) / 2'
no_sirve 'con la base'
funcion <<< 'return 0.1'
no_sirve 'con la base'
funcion <<< 'return round(sum(abs(semana.get(c, 0) - base.get(c, 0)) for c in {*base, *semana}) / 2, 2)'
no_sirve 'la cuenta está bien y el redondeo es de más'
funcion <<< 'return sum(abs(semana[c] - base.get(c, 0)) for c in semana) / 2'
no_sirve "con la base {'a': 1.0} y la semana {'b': 1.0} tiene que dar 1.000, y da 0.500"
funcion <<< 'return float("nan")'
no_sirve 'con la base'
echo '== funciones rotas: un aviso corto'
echo 'def distancia(a, b)' > trabajo/distancia.py
corre 1 python3 -B semanas.py comparar
dice 'trabajo/distancia.py, renglón 1'
funcion <<< 'total = 1'
corre 1 python3 -B semanas.py comparar
dice '¿Está el return al final?'
funcion <<< 'return base["nada"]'
corre 1 bash check.sh funcion
dice 'Tu función distancia falló: KeyError'
echo 'x = 1' > trabajo/distancia.py
corre 1 python3 -B semanas.py comparar
dice 'falta la función distancia'
cp buena.py trabajo/distancia.py

echo '== la regla cambiada después de abrir'
regla '0,3' '0,14' 6
corre 1 bash check.sh avisos
dice 'REVISAR  regla, palabras: cambió después de abrir'

echo '== otros umbrales'
# umbrales PALABRAS BANDEJAS MUESTRA: abre todo de nuevo con esa regla, y las respuestas son las mismas.
umbrales() {
    rm -f trabajo/*-7-12.csv trabajo/regla-anotada.txt
    regla "$1" "$2" "$3"
    corre 0 python3 -B semanas.py abrir registro
    corre 0 python3 -B semanas.py abrir muestra
    corre 0 bash check.sh
    echo "vale: $1, $2 y $3"
}
umbrales '0,14' '0,091' 5
umbrales 0.278 0.18 '7 de 40'
umbrales '0,25' '0,1' '5/40'
no_abre() {
    rm -f trabajo/*-7-12.csv trabajo/regla-anotada.txt
    regla "$1" "$2" "$3"
    if [[ $4 == muestra ]]; then corre 0 python3 -B semanas.py abrir registro; fi
    corre 1 python3 -B semanas.py abrir "$4"
    dice "$5"
    [[ ! -e trabajo/$4-7-12.csv ]] || falla "abrió $4"
    echo "no abre: $1, $2 y $3"
}
no_abre '0,139' '0,14' 6 registro 'es bajo'
no_abre '0,3' '0,14' 6 registro 'es alto'
no_abre '0,2' '0,09' 6 registro 'es bajo'
no_abre '0,2' '0,2' 6 registro 'es alto'
no_abre '0,1 0,2' '0,14' 6 registro 'lleva un solo número'
no_abre '0,2' '0,14' 4 muestra 'es bajo'
no_abre '0,2' '0,14' 8 muestra 'es alto'
no_abre '0,2' '0,14' '15 %' muestra 'es alto'
no_abre '0,2' '0,14' '0,15' muestra 'va una cantidad entera'

echo '== trescientas rondas'
python3 -B - <<'PY'
from ronda import ACCIONES, accion, crear
for numero in range(300):
    filas = crear(numero)
    dio = [accion(f["distancia"], f["fallas"], f["anterior"]) for f in filas]
    assert len(filas) == 5 and set(dio) == set(ACCIONES), filas
    for f, que in zip(filas, dio):
        mal, antes_mal, lejos = f["fallas"] / 40 >= 0.15, f["anterior"] / 40 >= 0.15, f["distancia"] / 100 >= 0.2
        assert que == ("apagar" if mal and antes_mal else "volver" if mal else "revisar" if lejos else "seguir"), f
print("300 rondas: las dos cuentas coinciden, y en cada una hace falta cada acción")
PY
echo '== todo bien'
