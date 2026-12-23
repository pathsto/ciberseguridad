#!/usr/bin/env bash
# Para quien mantiene la clase: instala como dice la práctica y la resuelve de punta a punta.
# Todo queda en una carpeta temporal, que se borra al salir. Necesita red para instalar.
# Con PYTHON=/ruta/a/python usa uno que ya tenga cryptography y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8
falla() { echo "FALLA: $*" >&2; exit 1; }
# tiene TEXTO: la última salida contiene ese texto, tal cual.
tiene() { grep -qF -- "$1" "$tmp/salida" || falla "falta «$1» en la salida"; }
no_tiene() { if grep -qF -- "$1" "$tmp/salida"; then falla "sobra «$1» en la salida"; fi; }
# correr SALIDA ARGUMENTOS: corre Python, muestra todo y mira con qué código sale.
correr() {
    local espera=$1 dio=0
    shift
    echo "-- python $*" | sed "s#$tmp#TMP#g"
    "$python" "$@" > "$tmp/salida" 2>&1 || dio=$?
    cat "$tmp/salida"
    [[ $dio == "$espera" ]] || falla "salió con $dio y se esperaba $espera"
}

chicos() {
    echo '== parte 1: a mano, comprobado'
    correr 0 numeros.py 29 2 5 8;  tiene 'la base manda  3'; tiene 'el barco manda 24'; tiene 'la base calcula  7'; tiene 'el barco calcula 7'
    correr 0 numeros.py 37 2 7 10; tiene 'la base manda  17'; tiene 'el barco manda 25'; tiene 'la base calcula  28'; tiene 'el barco calcula 28'
    correr 0 numeros.py 37 2 9 15; tiene 'la base manda  31'; tiene 'el barco manda 23'; tiene 'la base calcula  6'; tiene 'el barco calcula 6'
    correr 1 numeros.py; tiene 'Faltan números'

    echo '== parte 2: probar todos los valores'
    for cifras in 2 4 6 7 8; do
        correr 0 adivinar.py "$cifras"
        mirando=$(sed -n 's/^Secreto que calcula quien miraba: *//p' "$tmp/salida")
        barco=$(sed -n 's/^Secreto que calcula el barco: *//p' "$tmp/salida")
        [[ -n $mirando && $mirando == "$barco" ]] || falla "con $cifras cifras no recuperó el secreto"
    done
    correr 1 adivinar.py 5; tiene 'Decí cuántas cifras'
}

encapsulado() {
    echo "== parte 3: ML-KEM-768, con $("$python" --version) y cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    correr 0 encapsular.py
    tiene '1184 bytes a la vista'; tiene '1088 bytes a la vista'; tiene '¿Son iguales?        True'; tiene 'dos ballenas al norte'
    for lugar in 0 500 1087; do
        correr 0 encapsular.py "$lugar"; tiene '¿Son iguales?        False'; tiene 'InvalidTag'; no_tiene 'dos ballenas'
    done
    correr 1 encapsular.py cortado; tiene 'ERROR: el encapsulado no mide'; no_tiene 'Secreto de la base'
    correr 1 encapsular.py 1088; tiene 'Usá un lugar de 0 a 1087'
}

camino() {
    echo '== parte 4: las claves sustituidas'
    correr 1 camino.py; tiene 'Falta completar acordar.'
    correr 1 comprobar.py camino.py; tiene 'REVISAR acordar'; tiene 'REVISAR camino'; tiene 'REVISAR misma_clave rechaza'
    local copia=$tmp/camino.py
    "$python" mantenimiento.py solo-acordar "$copia"
    correr 0 "$copia"; tiene 'el mismo secreto? True'; tiene 'el de la base?  False'; tiene 'el del barco?   False'
    "$python" mantenimiento.py sin-comparar "$copia"
    correr 0 "$copia"; tiene 'el mismo secreto? False'; tiene 'el de la base?  True'; tiene 'el del barco?   True'; tiene '¿misma clave? True'
    "$python" mantenimiento.py resuelto "$copia"
    correr 0 "$copia"; tiene 'el mismo secreto? False'; tiene '¿misma clave? False'; no_tiene '¿misma clave? True'

    echo '== el verificador: tiene que aceptar'
    for variante in resuelto sin-pow con-bucle sin-espacios; do
        "$python" mantenimiento.py "$variante" "$copia"; echo "variante: $variante"
        correr 0 comprobar.py "$copia"; tiene 'Todo pasa.'
    done
    for vez in $(seq 10); do "$python" comprobar.py "$copia" > "$tmp/salida" || { cat "$tmp/salida"; falla "no pasó en la vuelta $vez"; }; done
    PYTHON=$python bash check.sh "$copia"
    echo '== el verificador: tiene que marcar'
    rechaza() { "$python" mantenimiento.py "$1" "$copia"; echo "variante: $1"; correr 1 comprobar.py "$copia"; tiene "REVISAR $2"; no_tiene 'Todo pasa.'; }
    rechaza solo-acordar 'camino'; tiene 'Las claves llegan sin cambios'
    rechaza sin-comparar 'misma_clave rechaza'
    rechaza multiplica 'acordar'
    rechaza sin-resto 'acordar'
    rechaza usa-g 'acordar'
    rechaza una-sola 'camino'; tiene 'En los dos sentidos'
    rechaza manda-el-numero 'camino'
    rechaza mira-el-principio 'misma_clave rechaza'
    rechaza siempre-falso 'misma_clave acepta'
    rechaza compara-con-la-clave 'misma_clave acepta'
    rechaza da-error 'misma_clave acepta'; tiene 'La función se cortó con NameError'
    correr 1 comprobar.py "$tmp/no-existe.py"; tiene 'No encuentro'
}

if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
    chicos
    encapsulado
    camino
else
    # Las partes 1, 2 y 4 no necesitan la biblioteca: corren con el Python del sistema.
    python=python3
    chicos
    camino
    echo '== instalar'
    python3 -m venv "$tmp/venv"
    python=$tmp/venv/bin/python
    "$python" -m pip install --only-binary=:all: "cryptography>=48.0.1"
    encapsulado
    echo '== la versión más vieja que admite la clase'
    python3 -m venv "$tmp/venv-48"
    python=$tmp/venv-48/bin/python
    "$python" -m pip install --quiet --only-binary=:all: "cryptography==48.0.1"
    encapsulado
fi
echo '== todo bien'
