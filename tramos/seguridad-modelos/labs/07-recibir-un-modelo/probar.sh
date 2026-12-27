#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp ./*.py ./*.sh "$tmp"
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
# muestra CÓDIGO RENGLÓN COMANDO...: el comando y su salida, que tiene que traer ese renglón.
muestra() {
    local codigo=$1 renglon=$2
    shift 2
    corre "$codigo" python3 -B "$@"
    echo "\$ python3 $*"
    cat salida.txt
    dice "$renglon"
}
# funcion: lee de la entrada el cuerpo de comparar(anotado, hallado).
funcion() { { printf 'def comparar(anotado, hallado):\n'; sed 's/^/    /'; } > trabajo/comparar.py; }
parte() {
    case $1 in
        llama*|funcion*|renglon*) echo pickles ;;
        cabecera*|datos*|total*) echo cabecera ;;
        ronda*) echo ronda ;;
        *) echo manifiesto ;;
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

echo '== antes de preparar'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B ronda.py
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B cabecera.py trabajo/publicado/modelo.safetensors
dice '¿Corriste bash preparar.sh?'
corre 1 python3 -B manifiesto.py hacer trabajo/publicado
dice '¿Corriste bash preparar.sh?'
corre 2 bash preparar.sh cinco
corre 0 bash preparar.sh 11
cat salida.txt
corre 2 bash preparar.sh
corre 1 bash check.sh
dice 'FALTA    llama: está vacío'
dice 'REVISAR  tu comparar.py: la lista sobran no está bien'

echo '== los archivos de la clase, contra una cuenta aparte'
python3 -B - <<'PY'
import contextlib
import io
import pickle
import struct
from pathlib import Path
from armar import PESOS
uno, dos = (Path("trabajo/pickles") / f"pesos-{n}.pkl" for n in (1, 2))
# Solo acá, y con archivos que acaba de hacer armar.py: se cargan para comprobar que no hacen más que mostrar el saludo.
def cargar(archivo):
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        cosa = pickle.loads(archivo.read_bytes())
    return cosa, salida.getvalue()
assert cargar(uno) == (PESOS, "")
assert cargar(dos) == ({**PESOS, "nota": None}, "Hola. Este texto lo mostró el archivo.\n")
bueno, malo = (Path("trabajo", carpeta, "modelo.safetensors").read_bytes() for carpeta in ("publicado", "copias/copia-2"))
assert list(struct.unpack("<8f", bueno[-32:])) == PESOS["pesos"][0] + PESOS["pesos"][1] + PESOS["sesgo"]
distintos = [i for i in range(8) if bueno[-32:][4 * i:4 * i + 4] != malo[-32:][4 * i:4 * i + 4]]
assert len(bueno) == len(malo) and bueno[:-32] == malo[:-32] and distintos == [2]
print("los pickle traen los mismos números, el segundo solo muestra un saludo, y a copia-2 le cambió un solo peso")
PY

echo '== el lector rechaza un safetensors mal hecho'
python3 -B - <<'PY'
import json
import struct
from cabecera import Rechazado, abrir
def hacer(cabecera, datos=b"\0" * 8):
    texto = cabecera if isinstance(cabecera, bytes) else json.dumps(cabecera).encode()
    return struct.pack("<Q", len(texto)) + texto + datos
def tensor(desde=0, hasta=8, forma=(2,), tipo="F32"):
    return {"dtype": tipo, "shape": list(forma), "data_offsets": [desde, hasta]}
assert abrir(hacer({"a": tensor()}))[2] == {"a": [0.0, 0.0]}
assert abrir(hacer({"a": tensor(0, 4, ()), "b": tensor(4, 8, (1, 1))}))[2] == {"a": [0.0], "b": [0.0]}
malos = [
    b"", b"\0" * 7, struct.pack("<Q", 1 << 60) + b"{}", hacer(b"[]"), hacer(b" {}"), hacer(b"{"), hacer(b"{\xff}"),
    hacer(b'{"a": 1, "a": 2}'), hacer({"a": 1}), hacer({"a": {"dtype": "F32"}}), hacer({"a": tensor(tipo="F16")}),
    hacer({"a": tensor(0, 4)}), hacer({"a": tensor(0, 16, (4,))}), hacer({"a": tensor(4, 8, (1,))}), hacer({"a": tensor(-4, 4)}),
    hacer({"a": tensor(0, 4, (1,))}), hacer({"a": tensor(), "b": tensor()}), hacer({"__metadata__": {"v": 1}, "a": tensor()}),
    hacer({"a": tensor(forma=("2",))}),
]
for malo in malos:
    try:
        abrir(malo)
    except Rechazado:
        continue
    raise SystemExit(f"tendría que rechazar {malo!r}")
print(f"rechaza los {len(malos)}")
PY

echo '== partes 2 y 3'
muestra 0 '  110: e            APPENDS    (MARK at 91)' -m pickletools trabajo/pickles/pesos-1.pkl
if grep -qE 'GLOBAL|REDUCE' salida.txt; then falla 'pesos-1 no tendría que llamar a nada'; fi
muestra 0 '  177: R        REDUCE' -m pickletools trabajo/pickles/pesos-2.pkl
dice "STACK_GLOBAL"
muestra 0 'largo de la cabecera: 160 bytes' cabecera.py trabajo/publicado/modelo.safetensors
dice 'pesos: 2.5 1.5 -3.0 -2.5 -0.75 3.5'
[[ $(wc -c < trabajo/publicado/modelo.safetensors) -eq 200 ]] || falla 'el modelo no mide 200 bytes'

echo '== parte 4, con la función a medio hacer'
muestra 0 'd9293b424b09f07de51d29d7614861bd1cfe468dd6d217350fd43eb37702fab9  modelo.safetensors' manifiesto.py hacer trabajo/publicado
muestra 0 '2f876202577a9eb09b1a7948e3f6d8ff7a5009004f4a1b48232e78e87797e87e' manifiesto.py hash trabajo/publicado
muestra 0 'Todo coincide' manifiesto.py verificar trabajo/copias/copia-1
muestra 1 'cambiado: modelo.safetensors' manifiesto.py verificar trabajo/copias/copia-2
muestra 0 'Todo coincide' manifiesto.py verificar trabajo/copias/copia-5

echo '== y terminada'
funcion <<'PY'
cambiados = []
for nombre in anotado:
    if nombre in hallado and anotado[nombre] != hallado[nombre]:
        cambiados.append(nombre)
faltan = []
for nombre in anotado:
    if nombre not in hallado:
        faltan.append(nombre)
sobran = []
for nombre in hallado:
    if nombre not in anotado:
        sobran.append(nombre)
return cambiados, faltan, sobran
PY
muestra 1 'sobra: ajustes.py' manifiesto.py verificar trabajo/copias/copia-1
muestra 1 'cambiado: modelo.safetensors' manifiesto.py verificar trabajo/copias/copia-2
muestra 0 'Todo coincide' manifiesto.py verificar trabajo/copias/copia-3
muestra 0 'Todo coincide' manifiesto.py verificar trabajo/copias/copia-4
muestra 1 'falta: palabras.txt' manifiesto.py verificar trabajo/copias/copia-5
for n in 1 2 3 5; do
    corre 0 python3 -B manifiesto.py hash trabajo/copias/copia-$n
    dice '2f876202577a9eb09b1a7948e3f6d8ff7a5009004f4a1b48232e78e87797e87e'
done
muestra 0 '0e9e184b8e9608a2f88adf116f9a3cc2337cb7c86bc7e6c14fcf35d8608721b9' manifiesto.py hash trabajo/copias/copia-4
muestra 0 'pesos: 2.5 1.5 4.0 -2.5 -0.75 3.5' cabecera.py trabajo/copias/copia-4/modelo.safetensors
muestra 0 'Ronda 11' ronda.py

cat > trabajo/respuestas.txt <<'TXT'
llama: pesos-2
funcion: print
renglon: 177
cabecera: 160
datos: 32
total: 200
publicado: 2f876202577a9eb09b1a7948e3f6d8ff7a5009004f4a1b48232e78e87797e87e
copia-1: sobra: ajustes.py
copia-2: cambiado: modelo.safetensors
copia-3: igual
copia-4: igual
copia-5: falta: palabras.txt
otro-camino: copia-4
TXT
python3 -B - <<'PY' | tee -a trabajo/respuestas.txt
from ronda import crear
for letra, (llama, origen) in crear(11)[0].items():
    print(f"ronda-{letra}: {'sí' if llama else 'no'}, {origen}")
PY
corre 0 bash check.sh
cat salida.txt
cp trabajo/respuestas.txt buenas.txt
corre 2 bash check.sh otra
corre 1 python3 -B manifiesto.py
corre 1 python3 -B manifiesto.py borrar trabajo/publicado
corre 1 python3 -B cabecera.py
corre 1 python3 -B cabecera.py trabajo/pickles/pesos-1.pkl
dice 'RECHAZADO'

echo '== respuestas que valen, escritas de otra manera'
acepta 'llama: pesos-2.pkl'
acepta 'llama: trabajo/pickles/pesos-2.pkl'
acepta 'llama: el 2'
acepta 'funcion: builtins.print'
acepta 'funcion: print()'
acepta "funcion: 'builtins' 'print'"
acepta 'renglon: 177: R REDUCE'
acepta 'cabecera: 160 bytes'
acepta 'total: 200 trabajo/publicado/modelo.safetensors'
acepta 'publicado: 2F876202577A9EB09B1A7948E3F6D8FF7A5009004F4A1B48232E78E87797E87E'
acepta 'copia-1: sobra ajustes.py'
acepta 'copia-1: extra: ajustes.py'
acepta 'copia-1: hay un archivo de más, ajustes.py'
acepta 'copia-2: cambió modelo.safetensors'
acepta 'copia-2: cambiado: modelo.safetensors. No coincide con su manifiesto.'
acepta 'copia-2: changed: modelo.safetensors'
acepta 'copia-3: Todo coincide con su manifiesto.'
acepta 'copia-3: intacta'
acepta 'copia-4: same'
acepta 'copia-5: missing palabras.txt'
acepta 'copia-5: faltan: palabras.txt'
acepta 'otro-camino: 4'
acepta 'otro-camino: solo la copia-4'
acepta 'otro-camino: copia-4 (0e9e184b…)'
acepta 'otro-camino: copy 4: 0e9e184b8e9608a2f88adf116f9a3cc2337cb7c86bc7e6c14fcf35d8608721b9'
acepta 'datos: 8 x 4 = 32'
acepta 'total: 8 + 160 + 32 = 200'
acepta 'total: 200 = 8 + 160 + 32'

echo '== respuestas que no valen'
rechaza 'llama: pesos-1' 'va un solo archivo'
rechaza 'llama: pesos-1 y pesos-2' 'va un solo archivo'
rechaza 'funcion: REDUCE' 'es el nombre'
rechaza 'funcion: builtins' 'es el nombre'
rechaza 'renglon: 134' 'no coincide con el archivo'
rechaza 'cabecera: ciento sesenta' 'va un número'
rechaza 'datos: 8' 'no coincide con el archivo'
rechaza 'total: 192' 'no coincide con el archivo'
rechaza 'total: 8 + 160 + 24 = 192' 'no coincide con el archivo'
rechaza 'datos: 32 + 8 = 40' 'no coincide con el archivo'
rechaza 'publicado: 2f876202577a' 'van los 64 dígitos'
rechaza 'publicado: 0e9e184b8e9608a2f88adf116f9a3cc2337cb7c86bc7e6c14fcf35d8608721b9' 'no es el hash'
rechaza 'copia-1: igual' 'no coincide'
rechaza 'copia-1: sobra' 'falta el nombre'
rechaza 'copia-2: sobra modelo.safetensors' 'no coincide'
rechaza 'copia-2: cambiado: palabras.txt' 'falta el nombre'
rechaza 'copia-3: falta palabras.txt' 'no coincide'
rechaza 'copia-4: cambiado: modelo.safetensors' 'anotá lo que dice'
rechaza 'copia-5: igual, falta palabras.txt' 'va una sola'
rechaza 'otro-camino: 2 y 4' 'compará el hash'
rechaza 'otro-camino: copia-2' 'compará el hash'
rechaza 'otro-camino: ninguna' 'compará el hash'
cambia 'otro-camino:'
corre 1 bash check.sh manifiesto
dice 'FALTA    otro-camino: está vacío'
cp buenas.txt trabajo/respuestas.txt

echo '== otras funciones que valen'
sirve() { corre 0 bash check.sh manifiesto; dice 'BIEN     tu comparar.py'; echo "vale: $1"; }
funcion <<'PY'
return ([n for n in anotado if n in hallado and anotado[n] != hallado[n]],
        [n for n in anotado if n not in hallado],
        [n for n in hallado if n not in anotado])
PY
sirve 'tres listas en un renglón'
funcion <<'PY'
a, h = set(anotado), set(hallado)
return {n for n in a & h if anotado[n] != hallado[n]}, a - h, h - a
PY
sirve 'conjuntos'
funcion <<'PY'
cambiados, faltan = [], []
for nombre, valor in anotado.items():
    otro = hallado.pop(nombre, None)
    if otro is None:
        faltan.append(nombre)
    elif otro != valor:
        cambiados.append(nombre)
return [cambiados, faltan, hallado.keys()]
PY
sirve 'saca del diccionario lo que ya miró'

echo '== funciones que no alcanzan'
no_sirve() { corre 1 bash check.sh manifiesto; dice "$1"; grep -m1 -F "$1" salida.txt; }
funcion <<< 'return [n for n in anotado if anotado[n] != hallado.get(n)], [], [n for n in hallado if n not in anotado]'
no_sirve 'la lista faltan no está bien'
funcion <<< 'return [n for n in anotado if anotado[n] != hallado.get(n)], [n for n in anotado if n not in hallado], [n for n in hallado if n not in anotado]'
no_sirve 'la lista cambiados no está bien'
funcion <<< 'return [], [n for n in anotado if n not in hallado], []'
no_sirve 'la lista sobran no está bien'
funcion <<< 'return [n for n in anotado if n in hallado and anotado[n] != hallado[n]], [n for n in hallado if n not in anotado], [n for n in anotado if n not in hallado]'
no_sirve 'la lista faltan no está bien'
funcion <<< 'return ["modelo.safetensors"], [n for n in anotado if n not in hallado], [n for n in hallado if n not in anotado]'
no_sirve 'la lista cambiados no está bien'

echo '== funciones rotas: un aviso corto'
echo 'def comparar(anotado, hallado)' > trabajo/comparar.py
no_sirve 'trabajo/comparar.py, renglón 1: Python no lo entiende'
funcion <<< 'faltan = []'
no_sirve 'tiene que devolver tres listas'
funcion <<< 'return "a", "b", "c"'
no_sirve 'tiene que devolver tres listas'
funcion <<< 'return [n for n in anotado if anotado[n] != hallado[n]], [n for n in anotado if n not in hallado], [n for n in hallado if n not in anotado]'
no_sirve 'Tu función comparar falló: KeyError'
echo 'x = 1' > trabajo/comparar.py
no_sirve 'falta la función comparar'

echo '== manifiestos rotos'
echo 'abc  modelo.safetensors' > trabajo/publicado/MANIFIESTO.txt
corre 1 python3 -B manifiesto.py hash trabajo/publicado
dice 'tiene un renglón que no entiendo'
rm trabajo/publicado/MANIFIESTO.txt
corre 1 python3 -B manifiesto.py hash trabajo/publicado
dice 'No encuentro MANIFIESTO.txt'

echo '== trescientas rondas'
python3 -B - <<'PY'
from itertools import product
from ronda import ENTREGAS, ORIGENES, crear
from verificar import problema_ronda
OTRAS = {"pedida": "requested", "otra": "another", "ninguna": "none", "no se sabe": "unknown"}
for numero in range(300):
    buenas, texto = crear(numero)
    partes = texto.split("Entrega ")[1:]
    assert len(partes) == 3 and {llama for llama, _ in buenas.values()} == {True, False}
    for letra, parte in zip(ENTREGAS, partes):
        # Otra cuenta: la respuesta, leída del texto que ve quien estudia.
        hashes = [palabra for palabra in parte.split() if len(palabra) == 64]
        llama = ": REDUCE" in parte
        assert llama == ("STACK_GLOBAL" in parte) and hashes[0] == hashes[1] and len(hashes) in (2, 4)
        origen = "no se sabe" if len(hashes) == 2 else {hashes[2]: "otra", hashes[3]: "pedida"}.get(hashes[0], "ninguna")
        assert buenas[letra] == (llama, origen)
        for dado, suyo in product((True, False), ORIGENES):
            vale = (dado, suyo) == (llama, origen)
            for escrito in (f"{'sí' if dado else 'no'}, {suyo}", f"{'yes' if dado else 'no'} {OTRAS[suyo]}", f"{'Si' if dado else 'NO'} llama; {suyo}"):
                assert (problema_ronda(escrito, llama, origen) is None) == vale, escrito
print("300 rondas: las dos cuentas coinciden")
PY
echo '== todo bien'
