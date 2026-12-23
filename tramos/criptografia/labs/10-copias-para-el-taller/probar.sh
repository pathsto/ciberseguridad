#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Copia el laboratorio a una carpeta temporal, instala ahí la biblioteca y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga cryptography y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# correr CODIGO ARGUMENTOS: corre Python, muestra todo y mira con qué código sale.
correr() {
    local espera=$1 dio=0
    shift
    echo "-- python $*"
    "$python" -B "$@" > "$tmp/salida" 2>&1 || dio=$?
    cat "$tmp/salida"
    [[ $dio == "$espera" ]] || falla "salió con $dio y se esperaba $espera"
}
tiene() { grep -qF -- "$1" "$tmp/salida" || falla "falta «$1» en la salida"; }
# abre RESULTADOS OPCIONES: S o N por medidas, presupuesto y visitas.
abre() {
    local esperado=$1
    shift
    correr 0 abrir.py "$@"
    [[ $(sed -n 's/^ABRE .*/S/p; s/^NO ABRE .*/N/p' "$tmp/salida" | tr -d '\n') == "$esperado" ]] || falla "se esperaba $esperado"
}
# revisar CUANTAS NOMBRE: check.sh tiene que marcar esa cantidad.
revisar() {
    echo "-- check.sh: $2"
    local dio=0
    PYTHON=$python bash check.sh > "$tmp/salida" 2>&1 || dio=$?
    cat "$tmp/salida"
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] || falla "$2: tenía que pasar"
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' "$tmp/salida") == "$1" ]] || falla "$2: se esperaban $1 para revisar"
    fi
}

practica() {
    local lab=$tmp/lab-$1
    mkdir "$lab"
    cp ./*.py check.sh "$lab"
    pushd "$lab" > /dev/null
    "$python" -c 'import sys, cryptography; print("Python", sys.version.split()[0], "· cryptography", cryptography.__version__)'

    echo '== parte 1'
    correr 0 primera_copia.py
    [[ $(cat "$tmp/salida") == 'El texto mide 49 bytes. La copia mide 1185
Cifré dos veces el mismo texto. Las dos copias son iguales: False
La primera abre: Martes: San Roque. La llave queda bajo la maceta.
La segunda abre: Martes: San Roque. La llave queda bajo la maceta.' ]] || falla 'primera_copia.py dio otra cosa'
    sed 's/^texto = .*/texto = b"No"/' primera_copia.py > corto.py
    correr 0 corto.py; tiene 'El texto mide 2 bytes. La copia mide 1138'

    echo '== parte 3'
    correr 0 preparar.py
    tiene 'taller/privada-mlkem.txt: 64 bytes'; tiene 'taller/privada-x25519.txt: 32 bytes'
    tiene 'notebook/publica-mlkem.txt: 1184 bytes'; tiene 'notebook/publica-x25519.txt: 32 bytes'
    [[ -z $(find trabajo/taller trabajo/ajena -type f ! -perm 600) ]] || falla 'otro usuario puede leer las claves privadas'
    [[ -z $(find trabajo/notebook -name 'privada*') ]] || falla 'la notebook tiene una clave privada'
    correr 1 preparar.py; tiene 'Ya hay un laboratorio en trabajo'
    correr 1 respaldar.py; tiene 'le falta completar armar_publica'
    correr 1 abrir.py; tiene 'le falta completar armar_privada'
    revisar 4 'hibrida.py como se entrega'
    cp hibrida.py entregada.py
    "$python" - <<'PY'
texto = open("entregada.py", encoding="utf-8").read()
antes, despues = texto.split("def armar_publica")
antes = antes.replace("    return None", "    parte_x25519 = X25519PrivateKey.from_private_bytes(bytes_x25519)\n    return MLKEM768X25519PrivateKey(parte_mlkem, parte_x25519)")
open("paso1.py", "w", encoding="utf-8").write(antes + "def armar_publica" + despues)
despues = despues.replace("    return None", "    parte_mlkem = MLKEM768PublicKey.from_public_bytes(bytes_mlkem)\n    parte_x25519 = X25519PublicKey.from_public_bytes(bytes_x25519)\n    return MLKEM768X25519PublicKey(parte_mlkem, parte_x25519)")
open("resuelto.py", "w", encoding="utf-8").write(antes + "def armar_publica" + despues)
PY
    cp paso1.py hibrida.py; revisar 2 'con el paso 1'
    # Fallas que alguien puede cometer, y que el verificador tiene que ver.
    sed 's/X25519PrivateKey.from_private_bytes(bytes_x25519)/X25519PrivateKey.generate()/' resuelto.py > hibrida.py
    revisar 2 'crea una parte nueva en lugar de cargarla'; tiene 'no es la que se guardó'
    sed 's/PublicKey(parte_mlkem, parte_x25519)/PublicKey(parte_x25519, parte_mlkem)/' resuelto.py > hibrida.py
    revisar 2 'da vuelta las partes'
    sed 's/return MLKEM768X25519PrivateKey/MLKEM768X25519PrivateKey/' resuelto.py > hibrida.py
    revisar 2 'se olvida de return'
    printf 'def armar_privada(:\n' > hibrida.py
    PYTHON=$python bash check.sh > "$tmp/salida" 2>&1 && falla 'pasó un archivo que no se puede leer'
    tiene 'No pude leer hibrida.py: SyntaxError'
    # Otra manera de resolverlo, en una sola línea, también vale.
    sed 's/    return MLKEM768X25519PrivateKey(parte_mlkem, parte_x25519)/    return MLKEM768X25519PrivateKey(MLKEM768PrivateKey.from_seed_bytes(bytes_mlkem), X25519PrivateKey.from_private_bytes(bytes_x25519))/' resuelto.py > hibrida.py
    revisar 0 'en una sola línea'
    cp resuelto.py hibrida.py; revisar 0 'hibrida.py resuelto'

    echo '== parte 4'
    correr 0 respaldar.py; cp "$tmp/salida" "$tmp/huellas"
    tiene 'medidas.txt      huella'; [[ $(grep -c 'copia de' "$tmp/salida") == 3 ]] || falla 'no hizo tres copias'
    abre SSS
    while read -r nombre _ huella _; do tiene "huella $huella"; cmp "trabajo/notebook/originales/$nombre" "trabajo/recuperado/$nombre"; done < "$tmp/huellas"
    abre NNN --con notebook; tiene 'TypeError'
    [[ -z $(ls trabajo/recuperado) ]] || falla 'quedó algo recuperado de una prueba anterior'
    abre NNN --con ajena; tiene 'InvalidTag'
    abre NNN --uso taller/fotos/v1; tiene 'InvalidTag'
    correr 0 tercero.py intercambiar; abre NSN
    correr 0 respaldar.py; abre SSS
    correr 0 tercero.py inventar; abre SSS; tiene 'dejar la puerta abierta'
    grep -q "$(awk '/^visitas/{print $3}' "$tmp/huellas")" "$tmp/salida" && falla 'la huella del falso es la del verdadero'
    correr 0 respaldar.py
    correr 0 tercero.py llevarse
    printf 'Martes, San Roque: la llave ahora la tiene Elvio\n' > trabajo/notebook/originales/visitas.txt
    correr 0 respaldar.py; abre SSS; tiene 'la tiene Elvio'
    correr 0 tercero.py reponer; abre SSS; tiene 'queda bajo la maceta'
    correr 1 tercero.py; tiene 'Decime qué hacer'

    echo '== parte 5'
    correr 1 preparar.py --claves-nuevas; tiene 'Primero guardá una copia en trabajo/caja'
    correr 1 preparar.py --nuevas; tiene 'La única opción'
    cp -r trabajo/taller trabajo/caja
    correr 0 respaldar.py; cp "$tmp/salida" "$tmp/huellas"
    mv trabajo/taller/privada-x25519.txt trabajo/perdida.txt
    correr 1 abrir.py; tiene 'Falta trabajo/taller/privada-x25519.txt'
    cp trabajo/ajena/privada-x25519.txt trabajo/taller/
    abre NNN; tiene 'InvalidTag'
    abre SSS --con caja
    while read -r _ _ huella _; do tiene "huella $huella"; done < "$tmp/huellas"
    # Claves nuevas para la notebook: la privada vieja sigue abriendo las copias viejas.
    correr 0 preparar.py --claves-nuevas
    abre NNN
    abre SSS --con caja
    correr 0 respaldar.py
    abre SSS
    abre NNN --con caja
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
        correr 1 comun.py; tiene 'No encuentro HPKE con clave híbrida'
        "$python" -m pip install --quiet --disable-pip-version-check --only-binary=:all: "cryptography$version"
        practica "${version//[^0-9]/}${version:0:1}"
    done
fi
echo '== todo bien'
