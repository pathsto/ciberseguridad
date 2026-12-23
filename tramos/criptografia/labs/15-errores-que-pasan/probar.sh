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
# armar PROGRAMA PRUEBAS: arma una carpeta trabajo con esas dos.
armar() {
    rm -rf "$tmp/trabajo"
    cp -r entrega "$tmp/trabajo"
    "$python" mantenimiento.py programa "$1" "$tmp/trabajo/copias.py"
    "$python" mantenimiento.py pruebas "$2" "$tmp/trabajo/pruebas.py"
}
# rechaza VARIANTE PRUEBA: el verificador tiene que marcar esa prueba.
rechaza() {
    echo "variante: $1"
    armar "$1" resuelto
    correr 1 comprobar.py programa "$tmp/trabajo"
    tiene "REVISAR $2"
}

practica() {
    echo "== con $("$python" --version) y cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    t=$tmp/trabajo
    rm -rf "$t"
    cp -r entrega "$t"

    echo '== parte 2: la única prueba pasa'
    correr 0 "$t/pruebas.py"; tiene 'pasa   prueba_ida_y_vuelta'; no_tiene 'FALLA'
    correr 0 "$t/copias.py" guardar 2026-11-03
    correr 0 "$t/copias.py" restaurar 2026-11-03; tiene 'Renglones: 3'
    cmp entrega/cuaderno.txt "$t/cuaderno.txt" || falla 'restaurar cambió el cuaderno'
    correr 0 cambiar_byte.py "$t/copia-2026-11-03.json"
    correr 0 "$t/copias.py" restaurar 2026-11-03; tiene 'Cuaderno restaurado. Renglones: 0'
    [[ ! -s "$t/cuaderno.txt" ]] || falla 'el cuaderno tendría que quedar vacío'
    correr 0 "$t/copias.py" codigo; grep -qE '^[0-9a-f]{32}$' "$tmp/salida" || falla 'el código no tiene 32 dígitos'
    correr 1 "$t/copias.py"; tiene 'Uso:'
    correr 1 cambiar_byte.py; tiene 'Falta decir qué copia'

    echo '== parte 3: primero las pruebas, que tienen que fallar'
    "$python" mantenimiento.py pruebas resuelto "$t/pruebas.py"
    correr 1 "$t/pruebas.py"; tiene 'pasa   prueba_ida_y_vuelta'
    for una in nonce_distinto copia_alterada codigo_sin_semilla frase_completada; do tiene "FALLA  prueba_$una"; done
    correr 0 comprobar.py pruebas "$t"; tiene 'la clave escrita en el código: tus pruebas no la notan'
    "$python" mantenimiento.py pruebas sin-archivo "$t/pruebas.py"
    correr 1 "$t/pruebas.py"; tiene 'FALLA  prueba_sin_archivo_de_clave'
    correr 0 comprobar.py pruebas "$t"; tiene 'la clave escrita en el código: tus pruebas la notan'
    "$python" mantenimiento.py pruebas resuelto "$t/pruebas.py"
    correr 1 comprobar.py programa "$t"
    [[ $(grep -c '^REVISAR' "$tmp/salida") == 7 ]] || falla 'el programa entregado tendría que tener 7 marcas'

    echo '== parte 4: corregir, primero solo el error ignorado'
    correr 1 publicados.py "$t/copias.py"; tiene 'aceptados:  81'; tiene 'abren bien: 81'
    correr 0 publicados.py --biblioteca; tiene 'rechazados: 81'
    correr 1 publicados.py "$tmp/no-existe.py"; tiene 'No encuentro'
    for solo in nonce codigo frase clave; do
        "$python" mantenimiento.py programa "solo-$solo" "$tmp/uno.py"
        correr 0 publicados.py "$tmp/uno.py"; tiene 'rechazados: 81'; tiene 'abren bien: 81'
    done
    (cd "$tmp" && "$python" "$OLDPWD/crear_clave.py")
    primera=$(cat "$t/clave.txt")
    if (cd "$tmp" && "$python" "$OLDPWD/crear_clave.py") > "$tmp/salida" 2>&1; then falla 'crear_clave pisó una clave'; fi
    tiene 'ya existe'
    [[ $(cat "$t/clave.txt") == "$primera" ]] || falla 'la clave cambió'
    cp entrega/cuaderno.txt "$t/"
    "$python" "$t/copias.py" guardar 2026-11-02
    "$python" mantenimiento.py programa resuelto "$t/copias.py"
    correr 0 "$t/pruebas.py"; no_tiene 'FALLA'
    correr 0 comprobar.py "$t"; tiene 'Todo pasa.'; no_tiene 'REVISAR'
    PYTHON=$python bash check.sh "$t"
    correr 0 publicados.py "$t/copias.py"
    correr 1 "$t/copias.py" restaurar 2026-11-02; tiene 'InvalidTag'
    cmp entrega/cuaderno.txt "$t/cuaderno.txt" || falla 'una copia rechazada cambió el cuaderno'
    correr 0 "$t/copias.py" guardar 2026-11-03
    correr 0 "$t/copias.py" restaurar 2026-11-03; tiene 'Renglones: 3'
    correr 0 cambiar_byte.py "$t/copia-2026-11-03.json"
    correr 1 "$t/copias.py" restaurar 2026-11-03; tiene 'InvalidTag'
    cmp entrega/cuaderno.txt "$t/cuaderno.txt" || falla 'una copia alterada cambió el cuaderno'

    echo '== el verificador, con otras respuestas'
    for bien in scrypt system-random error-propio; do
        armar "$bien" otras; echo "variante: $bien"; correr 0 comprobar.py "$t"; tiene 'Todo pasa.'
    done
    armar resuelto frase-cortada; correr 0 comprobar.py pruebas "$t"
    armar resuelto otras; correr 0 comprobar.py pruebas "$t"; tiene 'la clave escrita en el código: tus pruebas la notan'
    armar resuelto sin-archivo
    (cd "$tmp" && "$python" "$OLDPWD/crear_clave.py")
    cp "$t/clave.txt" "$tmp/clave-antes"
    correr 0 "$t/pruebas.py"; tiene 'pasa   prueba_sin_archivo_de_clave'
    cmp "$tmp/clave-antes" "$t/clave.txt" || falla 'la prueba no devolvió la clave'
    correr 0 comprobar.py "$t"; tiene 'Todo pasa.'; tiene 'la clave escrita en el código: tus pruebas la notan'
    armar resuelto sin-apartar; correr 1 comprobar.py pruebas "$t"; tiene 'REVISAR tus pruebas pasan con un programa sin'
    armar resuelto flojas; correr 1 comprobar.py pruebas "$t"
    [[ $(grep -c '^REVISAR' "$tmp/salida") == 4 ]] || falla 'las pruebas flojas tendrían que dar 4 marcas'
    armar resuelto exagerada; correr 1 comprobar.py pruebas "$t"; tiene 'REVISAR tus pruebas pasan con un programa sin'
    rechaza frase-sha 'la frase pasa por una función lenta'; tiene 'demasiado rápida'
    rechaza salt-fijo 'la frase pasa por una función lenta'; tiene 'No veo en la copia un salt'
    rechaza devuelve-none 'abrir corta con un error'
    rechaza rechaza-todo 'cada copia intacta abre'
    rechaza semilla-adentro 'el código no sale de random'
    rechaza nonce-por-corrida 'cada cifrado usa un nonce nuevo'
    rechaza nonce-de-la-fecha 'cada cifrado usa un nonce nuevo'
    rechaza clave-mudada 'la clave sale de clave.txt'
    for solo in nonce error codigo frase clave; do rechaza "solo-$solo" ''; done
    correr 1 comprobar.py "$tmp/no-existe"; tiene 'No encuentro'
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
