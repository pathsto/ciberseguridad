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
# poner ARCHIVO CODIGO: escribe el código debajo del renglón «1. COMPLETAR» de la versión que se entrega.
poner() {
    CODIGO=$2 awk '{ print } /# 1\. COMPLETAR/ { print ENVIRON["CODIGO"] }' "entregado-$1" > "$1"
}

practica() {
    local lab=$tmp/lab-$1
    mkdir "$lab"
    cp ./*.py check.sh "$lab"
    pushd "$lab" > /dev/null
    "$python" -c 'import sys, cryptography; print("Python", sys.version.split()[0], "· cryptography", cryptography.__version__)'
    cp recibir.py entregado-recibir.py
    cp convertir.py entregado-convertir.py

    echo '== parte 4'
    da 'Faltan las fichas. Corré primero: python crear_fichas.py' "$python" -B recibir.py
    da 'Cinco fichas en la versión 1, en trabajo/archivo-v1/' "$python" -B crear_fichas.py
    da 'Ya hay fichas en trabajo/. Para empezar de nuevo, cambiale el nombre a la carpeta trabajo/claves.' "$python" -B crear_fichas.py
    [[ -z $(find trabajo/claves -type f ! -perm 600) ]] || falla 'otro usuario puede leer las claves privadas'
    local cuerpo='1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   acepta
3 falsa, en versión 1                acepta
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   firma'
    da "Versiones permitidas: [1, 2]
$cuerpo
6 la nueva, marcada como versión 3   firma" "$python" -B recibir.py
    da "Versiones permitidas: [2]
$cuerpo
6 la nueva, marcada como versión 3   firma" "$python" -B recibir.py --solo-2
    da 'No conozco la opción --otra' "$python" -B recibir.py --otra
    revisar 4 'como se entrega'
    poner recibir.py '    if ficha["version"] not in permitidas:
        return "version"'
    da "Versiones permitidas: [1, 2]
$cuerpo
6 la nueva, marcada como versión 3   version" "$python" -B recibir.py
    da 'Versiones permitidas: [2]
1 nueva, en versión 2                acepta
2 de la tablet vieja, en versión 1   version
3 falsa, en versión 1                version
4 la falsa, marcada como versión 2   firma
5 la nueva, marcada como versión 1   version
6 la nueva, marcada como versión 3   version' "$python" -B recibir.py --solo-2
    revisar 2 'con recibir.py resuelto'

    echo '== parte 5'
    da 'ficha-1.json  versión 1: PASA     versión 2: PASA
ficha-2.json  versión 1: PASA     versión 2: PASA
ficha-3.json  versión 1: PASA     versión 2: PASA
ficha-4.json  versión 1: NO PASA  versión 2: PASA
ficha-5.json  versión 1: PASA     versión 2: PASA' "$python" -B convertir.py
    [[ -f trabajo/archivo-v2/ficha-4.json ]] || falla 'la ficha 4 tenía que quedar convertida'
    poner convertir.py '    if not firma_pasa(ficha, publicas):
        return None'
    da 'ficha-1.json  versión 1: PASA     versión 2: PASA
ficha-2.json  versión 1: PASA     versión 2: PASA
ficha-3.json  versión 1: PASA     versión 2: PASA
ficha-4.json  versión 1: NO PASA  no se convirtió
ficha-5.json  versión 1: PASA     versión 2: PASA' "$python" -B convertir.py
    [[ ! -e trabajo/archivo-v2/ficha-4.json ]] || falla 'quedó la ficha 4 convertida de antes'
    [[ $(find trabajo/archivo-v1 -type f | wc -l) -eq 5 ]] || falla 'se perdió una ficha original'
    revisar 0 'todo resuelto'
    cp recibir.py resuelto-recibir.py
    cp convertir.py resuelto-convertir.py

    echo '== otras soluciones que también valen'
    CODIGO='    if ficha["version"] not in permitidas:
        return "version"' awk '/return "acepta"/ && !hecho { print ENVIRON["CODIGO"]; hecho = 1 } { print }' entregado-recibir.py > recibir.py
    # El primer «return "acepta"» está en la función: acá la versión se mira después de la firma.
    revisar 0 'mira la versión después de la firma'
    poner recibir.py '    if not (ficha["version"] in permitidas):
        return "version"'
    revisar 0 'la misma pregunta, con otra escritura'
    poner convertir.py '    pasa = firma_pasa(ficha, publicas)
    if pasa == False:
        return'
    revisar 0 'return sin nada devuelve None'

    echo '== fallas que el verificador tiene que ver'
    cp resuelto-convertir.py convertir.py
    poner recibir.py '    if ficha["version"] == 1:
        return "version"'
    revisar 3 'rechaza siempre la 1 y no mira permitidas'
    poner recibir.py '    if ficha["version"] < max(permitidas):
        return "version"'
    revisar 3 'solo admite la más alta'
    poner recibir.py '    if ficha["version"] not in {1, 2}:
        return "version"'
    revisar 2 'la lista está escrita adentro'
    cp resuelto-recibir.py recibir.py
    poner convertir.py '    if ficha["version"] != 1:
        return None'
    revisar 2 'mira el número y no la firma'
    poner convertir.py '    if firma_pasa(ficha, publicas):
        return None'
    revisar 3 'la pregunta al revés'
    printf 'def recibir(:\n' > recibir.py
    PYTHON=$python bash check.sh > "$tmp/salida" 2>&1 && falla 'pasó un programa que no se puede leer'
    grep -q 'No pude leer recibir.py: SyntaxError' "$tmp/salida" || falla 'el aviso del error de escritura cambió'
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
        da 'No encuentro ML-DSA en la biblioteca cryptography. Mirá «Si algo falla» en el README.' "$python" -B formato.py
        "$python" -m pip install --quiet --disable-pip-version-check --only-binary=:all: "cryptography$version"
        practica "${version//[^0-9]/}${version:0:1}"
    done
fi
echo '== todo bien'
