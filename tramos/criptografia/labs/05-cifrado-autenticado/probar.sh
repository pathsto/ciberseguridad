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

practica() {
    echo "== con $("$python" --version) y cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    echo '== parte 2: AES-CTR no avisa'
    correr 0 ctr.py 6 8;  tiene 'se descifra como:  monto=8100 pesos; octubre'
    correr 0 ctr.py 7 8;  tiene 'se descifra como:  monto=0900 pesos; octubre'
    correr 0 ctr.py 7 1;  tiene 'se descifra como:  monto=0000 pesos; octubre'
    correr 0 ctr.py 7 4;  tiene 'se descifra como:  monto=0500 pesos; octubre'
    correr 0 ctr.py 6 10; tiene 'se descifra como:  monto=:100 pesos; octubre'
    correr 0 ctr.py 6 0;  tiene 'se descifra como:  monto=0100 pesos; octubre'
    correr 1 ctr.py;      tiene 'Faltan dos números'
    correr 1 ctr.py 25 8; tiene 'El lugar va de 0 a 24.'

    echo '== parte 3: AES-GCM rechaza'
    correr 0 gcm.py;      tiene 'se descifra como:  monto=0100'; tiene 'bytes del texto:   25'; tiene 'bytes cifrados:    41'
    correr 0 gcm.py 6 8;  tiene 'RECHAZADO: InvalidTag'; no_tiene 'se descifra como'
    correr 0 gcm.py 40 1; tiene 'RECHAZADO: InvalidTag'; no_tiene 'se descifra como'
    correr 0 gcm.py 6 0;  tiene 'se descifra como:  monto=0100'
    # Todos los lugares, no solo los que muestra la clase.
    for lugar in $(seq 0 40); do
        "$python" gcm.py "$lugar" 1 > "$tmp/salida"; tiene 'RECHAZADO'; no_tiene 'se descifra como'
    done

    echo '== parte 4: los registros intercambiados'
    correr 0 registros.py intercambiar
    tiene '  Ilda: monto=0700 pesos; noviembre'; tiene '  Tomasa: monto=0300 pesos; noviembre'
    correr 1 comprobar.py registros.py; tiene 'REVISAR intercambiados'
    "$python" mantenimiento.py resuelto "$tmp/registros.py"
    correr 0 "$tmp/registros.py"; no_tiene 'RECHAZADO'
    correr 0 "$tmp/registros.py" intercambiar
    tiene '  Ilda: RECHAZADO (InvalidTag)'; tiene '  Tomasa: RECHAZADO (InvalidTag)'
    correr 0 "$tmp/registros.py" viejo; tiene '  Ilda: monto=0900 pesos; octubre'; no_tiene 'RECHAZADO'
    correr 1 "$tmp/registros.py" otra; tiene 'No conozco esa prueba'

    echo '== el verificador'
    for vez in $(seq 20); do "$python" comprobar.py "$tmp/registros.py" > "$tmp/salida" || { cat "$tmp/salida"; falla "la solución no pasó en la vuelta $vez"; }; done
    PYTHON=$python bash check.sh "$tmp/registros.py"
    no_tiene 'Aviso:'
    acepta() { "$python" mantenimiento.py "$1" "$tmp/variante.py"; echo "variante: $1"; correr 0 comprobar.py "$tmp/variante.py"; tiene 'Todo pasa.'; }
    acepta con-etiqueta; no_tiene 'Aviso:'
    acepta etiqueta-comparada; no_tiene 'Aviso:'
    acepta nombre-en-el-texto; tiene 'Aviso: Tu programa compara el nombre'
    rechaza() { "$python" mantenimiento.py "$1" "$tmp/variante.py"; echo "variante: $1"; correr 1 comprobar.py "$tmp/variante.py"; tiene "REVISAR $2"; }
    rechaza solo-guardar 'cada registro abre en su lugar'
    rechaza etiqueta-del-registro 'intercambiados'
    rechaza etiqueta-suelta 'intercambiados'; tiene 'de otra persona'
    rechaza nonce-fijo 'cada cifrado usa un nonce nuevo'
    rechaza tapa-el-error 'con un byte cambiado'; tiene 'abrir devolvió algo'; no_tiene 'de otra persona'
    "$python" mantenimiento.py sin-encode "$tmp/variante.py"
    correr 1 comprobar.py "$tmp/variante.py"; tiene 'guardar falló con TypeError'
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
