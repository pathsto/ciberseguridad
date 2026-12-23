#!/usr/bin/env bash
# Para quien mantiene la clase: instala como dice la práctica y la resuelve de punta a punta.
# Todo queda en una carpeta temporal, que se borra al salir. Necesita red para instalar.
# Con PYTHON=/ruta/a/python usa uno que ya tenga cryptography y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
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
armar() { "$python" mantenimiento.py "$1" "$tmp/$2"; }

practica() {
    echo "== con $("$python" --version) y cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    echo '== parte 2: el primer caso del RFC 5869'
    correr 1 caso.py; tiene 'Faltan datos'
    armar caso caso.py
    correr 0 "$tmp/caso.py"
    tiene '3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865'
    tiene 'coincide:  True'
    sed 's/f7f8f9"""/f7f8f8"""/' "$tmp/caso.py" > "$tmp/otro.py"
    correr 0 "$tmp/otro.py"; tiene 'coincide:  False'

    pasajeros='  pasajeros: vagón 2'; caldera='  caldera: 9 de junio'
    pasajeros_no='  pasajeros: RECHAZADO'; caldera_no='  caldera: RECHAZADO'

    echo '== parte 3: una sola clave, y después una por uso'
    correr 0 tren.py
    correr 0 tren.py filtrar caldera; tiene "$pasajeros"; tiene "$caldera"
    correr 1 comprobar.py tren.py; tiene 'REVISAR ninguna clave es el secreto'; tiene 'REVISAR cada uso tiene su clave'
    armar resuelto tren.py
    correr 0 "$tmp/tren.py"; tiene 'pasajeros: clave'; tiene 'caldera: clave'
    correr 0 "$tmp/tren.py" filtrar caldera;   tiene "$pasajeros_no"; tiene "$caldera"
    correr 0 "$tmp/tren.py" filtrar pasajeros; tiene "$pasajeros"; tiene "$caldera_no"
    correr 0 "$tmp/tren.py" filtrar secreto;   tiene "$pasajeros"; tiene "$caldera"
    correr 1 "$tmp/tren.py" filtrar otra; tiene 'No conozco esa prueba'
    correr 1 "$tmp/tren.py" caldera;      tiene 'No conozco esa prueba'

    echo '== parte 4: el mismo salt y el mismo info'
    armar mismo-info mismo.py
    correr 0 "$tmp/mismo.py"
    [[ $(grep -o 'clave [0-9a-f]*' "$tmp/salida" | sort -u | wc -l) -eq 1 ]] || falla 'las dos claves tenían que ser iguales'
    correr 0 "$tmp/mismo.py" filtrar caldera; tiene "$pasajeros"; tiene "$caldera"

    echo '== parte 5: el PIN'
    correr 0 pin.py; tiene 'largo de la clave: 32 bytes'; tiene 'HKDF: abrió con el PIN'; tiene 'Argon2id: un cálculo lleva'

    echo '== el verificador'
    for vez in $(seq 10); do
        "$python" comprobar.py "$tmp/tren.py" > "$tmp/salida" || { cat "$tmp/salida"; falla "la solución no pasó en la vuelta $vez"; }
    done
    no_tiene 'Aviso'
    PYTHON=$python bash check.sh "$tmp/tren.py"
    acepta() { armar "$1" variante.py; echo "variante: $1"; correr 0 comprobar.py "$tmp/variante.py"; tiene 'Todo pasa.'; }
    rechaza() { armar "$1" variante.py; echo "variante: $1"; correr 1 comprobar.py "$tmp/variante.py"; tiene "$2"; no_tiene 'Todo pasa.'; }
    acepta dos-ramas;     no_tiene 'Aviso'
    acepta solo-expandir; no_tiene 'Aviso'
    acepta dos-mitades;   tiene 'Aviso'
    acepta salt-por-uso;  tiene 'Aviso'
    rechaza mismo-info 'REVISAR cada uso tiene su clave'
    rechaza salt-al-azar 'REVISAR mismo secreto y mismo uso'
    rechaza sin-secreto 'REVISAR otro secreto, otra clave'
    rechaza secreto-en-info 'REVISAR el secreto no está en info'
    rechaza medio-secreto-en-info 'REVISAR el secreto no está en info'
    rechaza medio-secreto-en-hexa 'REVISAR el secreto no está en info'
    rechaza en-cadena 'REVISAR cada clave sale del secreto'
    rechaza xor 'REVISAR cada clave sale del secreto'
    rechaza sin-return 'tiene que devolver 32 bytes'
    rechaza sin-encode 'derivar falló con TypeError'
    correr 1 comprobar.py "$tmp/no-existe.py"; tiene 'No encuentro'
}

if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
    practica
else
    echo '== parte 1: instalar'
    python3 -m venv "$tmp/venv"
    python=$tmp/venv/bin/python
    "$python" -m pip install --only-binary=:all: "cryptography>=48.0.1"
    practica
    echo '== la versión más vieja que admite la clase'
    python3 -m venv "$tmp/venv-48"
    python=$tmp/venv-48/bin/python
    "$python" -m pip install --quiet --only-binary=:all: "cryptography==48.0.1"
    practica
fi
echo '== todo bien'
