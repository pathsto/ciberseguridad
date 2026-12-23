#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Copia el laboratorio a una carpeta temporal, instala ahí la biblioteca y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga cryptography y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# da ESPERADO COMANDO...: la salida tiene que ser exactamente esa.
da() {
    local esperado=$1
    shift
    echo "-- ${*##*/}"
    "$@" > "$tmp/salida" 2>&1 || true
    cat "$tmp/salida"
    [[ $(cat "$tmp/salida") == "$esperado" ]] || falla "la salida no es la esperada: $esperado"
}
# casos NOMBRE RESULTADOS OPCIONES...: P o N por cada uno de los seis mensajes.
casos() {
    local nombre=$1 esperado=$2
    shift 2
    echo "-- seis_casos.py $* ($nombre)"
    "$python" -B seis_casos.py "$@" | tee "$tmp/salida"
    [[ $(sed -n 's/.*la firma PASA$/P/p; s/.*la firma NO PASA$/N/p' "$tmp/salida" | tr -d '\n') == "$esperado" ]] || falla "$nombre: se esperaba $esperado"
}
# revisar CUANTOS NOMBRE: check.sh tiene que marcar esa cantidad de casos.
revisar() {
    echo "-- check.sh: $2"
    local dio=0
    PYTHON=$python bash check.sh > "$tmp/salida" 2>&1 || dio=$?
    cat "$tmp/salida"
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] || falla "$2: tenía que pasar"
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' "$tmp/salida") == "$1" ]] || falla "$2: se esperaban $1 casos para revisar"
    fi
}

practica() {
    local lab=$tmp/lab-$1
    mkdir "$lab"
    cp ./*.py check.sh "$lab"
    pushd "$lab" > /dev/null
    "$python" -c 'import sys, cryptography; print("Python", sys.version.split()[0], "· cryptography", cryptography.__version__)'

    echo '== parte 1'
    da 'La orden mide 39 bytes. La firma mide 3309
PASA     Abrir la compuerta 3 durante 40 minutos
NO PASA  Abrir la compuerta 3 durante 90 minutos
Firmo otra vez la misma orden. Las dos firmas son iguales: False
PASA     Abrir la compuerta 3 durante 40 minutos' "$python" -B primera_firma.py
    echo '-- con una mayúscula de más (punto 8)'
    sed 's/90 minutos/40 minutos/; s/probar(b"Abrir la compuerta/probar(b"Abrir la Compuerta/' primera_firma.py > mayuscula.py
    "$python" -B mayuscula.py | tee "$tmp/salida"
    grep -qx 'NO PASA  Abrir la Compuerta 3 durante 40 minutos' "$tmp/salida" || falla 'la mayúscula pasó'

    echo '== parte 3'
    da 'Faltan las claves. Corré primero: python claves.py' "$python" -B seis_casos.py
    "$python" -B claves.py
    da 'Ya hay claves en trabajo/claves. Para empezar de nuevo, cambiale el nombre a esa carpeta.' "$python" -B claves.py
    [[ -z $(find trabajo/claves/privadas -type f ! -perm 600) ]] || falla 'otro usuario puede leer las claves privadas'
    if grep -q ajena trabajo/claves/agente/permitidas.json; then falla 'la clave ajena está en la lista'; fi
    casos 'con la lista' PNNNNP
    casos 'con la clave adjunta, INSEGURO' PNNPNP --usar-adjunta
    casos 'sin Irene en la lista' NNNNNN --sin-irene
    sed 's/^print("El texto que firmó.*/casos.append(("7 un espacio", dict(intacta, texto=texto.replace(": 41", ":41"))))/' seis_casos.py > siete.py
    "$python" -B siete.py | tee "$tmp/salida"
    grep -qx '7 un espacio     la firma NO PASA' "$tmp/salida" || falla 'el caso 7 no dio lo esperado'
    da 'No conozco la opción --otra' "$python" -B seis_casos.py --otra

    echo '== parte 4'
    da 'Con un MAC
  el agente inventa una orden y le calcula el MAC: PASA
Con una firma
  la clave pública sabe comprobar: True
  la clave pública sabe firmar: False
  el agente inventa una orden y la firma con una clave propia: NO PASA' "$python" -B mac_o_firma.py

    echo '== parte 5'
    revisar 4 'agente.py como se entrega'
    cat > agente.py <<'PY'
import json

from firmas import pasa_con_la_lista

YO = "riego-norte"


def decidir(mensaje, permitidas, usadas, ahora):
    if not pasa_con_la_lista(mensaje, permitidas):
        return "firma"
    orden = json.loads(mensaje["texto"])
    if orden["para"] != YO:
        return "destino"
    if ahora > orden["vence"]:
        return "vencida"
    if orden["orden"] in usadas:
        return "repetida"
    usadas.append(orden["orden"])
    return "acepta"
PY
    cp agente.py resuelto.py
    # De a un paso, como pide la práctica: quedan tres marcas, después una y después ninguna.
    sed '/ahora > orden/,/return "repetida"/d' resuelto.py > agente.py
    revisar 3 'con el paso 2'
    sed '/in usadas/,/return "repetida"/d' resuelto.py > agente.py
    revisar 1 'con los pasos 2 y 3'
    cp resuelto.py agente.py
    revisar 0 'agente.py resuelto'
    # Cada versión tiene una falla que alguien puede cometer, y el verificador la tiene que ver.
    sed '/usadas.append/d' resuelto.py > agente.py
    revisar 1 'no anota las usadas'
    sed 's/orden\["orden"\]/mensaje["firma"]/' resuelto.py > agente.py
    revisar 1 'recuerda la firma y no el número'
    sed 's/ahora > orden\["vence"\]/ahora[11:] > orden["vence"][11:]/' resuelto.py > agente.py
    revisar 2 'compara la hora sin el día'
    sed 's/if orden\["para"\] != YO/if False/' resuelto.py > agente.py
    revisar 1 'no mira para quién es'
    sed 's/orden\["para"\] != YO/orden["para"] == "riego-sur"/' resuelto.py > agente.py
    revisar 1 'rechaza un solo nombre ajeno'
    sed 's/orden\["para"\] != YO/YO not in orden["para"]/' resuelto.py > agente.py
    revisar 1 'busca su nombre adentro de otro'
    sed 's/ahora > orden/ahora >= orden/' resuelto.py > agente.py
    revisar 1 'rechaza en el minuto de vence'
    sed 's/if not pasa_con_la_lista(mensaje, permitidas)/usadas.append(json.loads(mensaje["texto"])["orden"])\n    if not pasa_con_la_lista(mensaje, permitidas)/' resuelto.py > agente.py
    PYTHON=$python bash check.sh > /dev/null 2>&1 && falla 'pasó un agente que anota antes de comprobar la firma'
    printf 'def decidir(:\n' > agente.py
    PYTHON=$python bash check.sh > "$tmp/salida" 2>&1 && falla 'pasó un agente que no se puede leer'
    grep -q 'No pude leer agente.py: SyntaxError' "$tmp/salida" || falla 'el aviso del error de escritura cambió'
    popd > /dev/null
}

if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
    practica propia
else
    # Primero lo que instala quien estudia; después, la versión más vieja que admite la clase.
    for version in '>=48.0.1' '==48.0.1'; do
        echo "== entorno virtual con cryptography$version"
        entorno=$tmp/entorno${version//[^0-9]/}${version:0:1}
        python3 -m venv "$entorno"
        python=$entorno/bin/python
        da 'No encuentro ML-DSA en la biblioteca cryptography. Mirá «Si algo falla» en el README.' "$python" -B firmas.py
        "$python" -m pip install --quiet --disable-pip-version-check --only-binary=:all: "cryptography$version"
        practica "${version//[^0-9]/}${version:0:1}"
    done
fi
echo '== todo bien'
