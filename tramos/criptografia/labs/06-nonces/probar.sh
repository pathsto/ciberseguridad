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
# correr SALIDA ARGUMENTOS: corre Python en la copia, muestra todo y mira con qué código sale.
correr() {
    local espera=$1 dio=0
    shift
    echo "-- python $*"
    "$python" "$@" > "$tmp/salida" 2>&1 || dio=$?
    cat "$tmp/salida"
    [[ $dio == "$espera" ]] || falla "salió con $dio y se esperaba $espera"
}
# completar CODIGO: deja en trabajo/ una copia con ese cuerpo en recuperar.
completar() {
    "$python" - "$1" <<'PY'
import sys
codigo = open("recuperar.py", encoding="utf-8").read()
assert codigo.count("    return None\n") == 1
with open("trabajo/recuperar.py", "w", encoding="utf-8") as archivo:
    archivo.write(codigo.replace("    return None\n", sys.argv[1] + "\n"))
PY
}
RESUELTO='    return combinar(combinar(cifrado_1, cifrado_2), conocido)'

sin_biblioteca() {
    echo "== con $("$python" --version), sin usar cryptography"
    echo '== parte 2: la captura guardada'
    completar '    return None'
    correr 0 trabajo/recuperar.py capturas/repetido.txt
    tiene 'falta completar'; tiene 'combinados: 00 00 00 00 00 00 00 00 00 00 1e'
    correr 1 comprobar.py; tiene 'falta completarla'
    completar "$RESUELTO"
    correr 0 trabajo/recuperar.py capturas/repetido.txt; tiene 'recuperado:    puesto 3: nido en la pared norte, hay 4 huevos'
    correr 0 trabajo/recuperar.py capturas/corto.txt; tiene 'recuperado:    puesto 8: vi a dos person'; no_tiene 'personas'
    correr 0 trabajo/recuperar.py capturas/nuevo.txt; tiene 'mismo nonce?        no'; no_tiene 'nacieron'
    correr 0 trabajo/recuperar.py capturas/gcm.txt; tiene 'recuperado:    puesto 6: cambio el nido, ahora esta en el p'
    correr 1 trabajo/recuperar.py capturas/otra.txt; tiene 'No encuentro'

    echo '== el verificador'
    for vez in $(seq 20); do
        "$python" comprobar.py > "$tmp/salida" || { cat "$tmp/salida"; falla "la solución no pasó en la vuelta $vez"; }
    done
    PYTHON=$python bash check.sh
    bien() { completar "$1"; echo "acepta: $1"; correr 0 comprobar.py; tiene 'Todo pasa'; }
    mal() { completar "$1"; echo "rechaza: $1"; correr 1 comprobar.py; tiene REVISAR; }
    bien '    return combinar(conocido, combinar(cifrado_2, cifrado_1))'
    bien $'    secuencia = combinar(cifrado_1, conocido)\n    return combinar(cifrado_2, secuencia)'
    bien $'    salida = []\n    for a, b, c in zip(cifrado_1, cifrado_2, conocido):\n        salida.append(a ^ b ^ c)\n    return bytes(salida)'
    mal '    return combinar(cifrado_1, cifrado_2)'
    mal '    return combinar(cifrado_2, conocido)'
    mal '    return conocido'
    mal '    return combinar(combinar(cifrado_1, cifrado_2), conocido.decode())'
    correr 1 comprobar.py trabajo/no-existe.py; tiene 'No encuentro'

    echo '== parte 3: contar'
    correr 0 contar.py; tiene 'nonces posibles: 65536'; tiene 'corrida 10: se repitió'
    correr 0 contar.py 16 4000
    # Se espera 321. Con 4000 corridas, salir de este margen es casi imposible.
    promedio=$(sed -n 's/^promedio: //p' "$tmp/salida")
    (( promedio > 300 && promedio < 342 )) || falla "el promedio dio $promedio"
    correr 0 contar.py 24; tiene 'nonces posibles: 16777216'
    correr 1 contar.py 96; tiene 'Los bits van de 8 a 32'
    correr 1 contar.py muchos; tiene 'Van dos números'
}

con_biblioteca() {
    echo "== con cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    completar "$RESUELTO"
    correr 0 avisos.py repetido; correr 0 trabajo/recuperar.py; tiene 'recuperado:    puesto 5: nido nuevo detras del molino'
    correr 0 avisos.py repetido 'hoy sin novedad' 'mañana subimos por la cara sur'
    correr 0 trabajo/recuperar.py; tiene 'recuperado:    mañana subimos'; no_tiene 'cara'
    correr 0 avisos.py nuevo; correr 0 trabajo/recuperar.py; tiene 'mismo nonce?        no'; no_tiene 'molino'
    correr 0 avisos.py gcm; tiene 'abrió los dos avisos sin ningún error'
    correr 0 trabajo/recuperar.py; tiene 'recuperado:    puesto 5: nido nuevo detras del molino'
    correr 1 avisos.py; tiene 'Decí el modo'
    correr 1 avisos.py repetido uno; tiene 'Decí el modo'
}

cp -R ./*.py check.sh capturas "$tmp/"
mkdir "$tmp/trabajo"
cd "$tmp"
if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
    sin_biblioteca
    con_biblioteca
else
    python=python3
    sin_biblioteca
    echo '== parte 1: instalar'
    python3 -m venv venv
    python=$tmp/venv/bin/python
    "$python" -m pip install --only-binary=:all: "cryptography>=48.0.1"
    con_biblioteca
    echo '== la versión más vieja que admite la clase'
    python3 -m venv venv-48
    python=$tmp/venv-48/bin/python
    "$python" -m pip install --quiet --only-binary=:all: "cryptography==48.0.1"
    con_biblioteca
fi
echo '== todo bien'
