#!/usr/bin/env bash
# Para quien mantiene la clase: instala como dice la práctica y la resuelve de punta a punta. No lo abras antes.
# Todo queda en una carpeta temporal, que se borra al salir. Necesita red para instalar.
# Con PYTHON=/ruta/a/python usa uno que ya tenga cryptography y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8
falla() { echo "FALLA: $*" >&2; exit 1; }
tiene() { grep -qF -- "$1" "$tmp/salida" || falla "falta «$1» en la salida"; }
no_tiene() { if grep -qF -- "$1" "$tmp/salida"; then falla "sobra «$1» en la salida"; fi; }
# correr SALIDA ARGUMENTOS: corre Python, muestra todo y mira con qué código sale.
correr() {
    local espera=$1 dio=0
    shift
    echo "-- python $*" | sed "s#$tmp#TMP#g"
    "$python" "$@" > "$tmp/salida" 2>&1 || dio=$?
    sed "s#$tmp#TMP#g" "$tmp/salida"
    [[ $dio == "$espera" ]] || falla "salió con $dio y se esperaba $espera"
}
# armar CANAL TABLA: arma una carpeta trabajo con esas dos.
armar() {
    mkdir -p "$tmp/trabajo"
    "$python" mantenimiento.py canal "$1" "$tmp/trabajo/canal.py"
    "$python" mantenimiento.py tabla "$2" "$tmp/trabajo/tabla.txt"
}
# filas TIPO NOMBRES: esas filas, y ninguna otra, tienen que dar ese resultado.
filas() {
    local hay
    hay=$(awk -v tipo="$1" '$1 == tipo {printf "%s%s", (n++ ? " " : ""), $2}' "$tmp/salida")
    [[ $hay == "$2" ]] || falla "$1: se esperaba «$2» y hay «$hay»"
}
# marca VARIANTE TEXTO: el verificador tiene que rechazar ese canal y nombrar esa prueba.
marca() {
    echo "variante: $1"
    armar "$1" resuelta
    local dio=0
    "$python" comprobar.py "$tmp/trabajo" > "$tmp/salida" 2>&1 || dio=$?
    grep -m 3 -E '^(REVISAR|No pude)' "$tmp/salida" || true
    [[ $dio == 1 ]] || falla "$1: tenía que ser rechazado"
    tiene "$2"
}

practica() {
    echo "== con $("$python" --version) y cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    t=$tmp/trabajo
    rm -rf "$t"
    cp -r entrega "$t"

    echo '== parte 2: el envío, y la tabla vacía'
    correr 0 ensayar.py --ver "$t"; tiene 'titulo   Medusa'
    [[ $(wc -l < "$tmp/salida") -eq 8 ]] || falla 'el envío entregado tendría que tener 8 campos'
    correr 1 ensayar.py "$t"; tiene 'Primero escribí tu predicción'
    correr 1 ensayar.py --otra; tiene 'Uso:'
    correr 1 ensayar.py "$tmp/no-existe"; tiene 'No encuentro'
    for mala in sin-una mal-escrita; do
        "$python" mantenimiento.py tabla "$mala" "$t/tabla.txt"
        correr 1 ensayar.py "$t"; tiene 'opciones: muestra'
    done

    echo '== parte 3: el canal entregado'
    "$python" mantenimiento.py tabla resuelta "$t/tabla.txt"
    correr 1 ensayar.py "$t"
    filas DISTINTO 'ajena retirada cambiado fecha titulo'; filas MOTIVO byte
    correr 1 comprobar.py "$t"

    echo '== parte 4: de a un paso'
    armar paso-1 resuelta; correr 1 ensayar.py "$t"; filas DISTINTO 'retirada cambiado fecha titulo'
    armar paso-2 resuelta; correr 1 ensayar.py "$t"; filas DISTINTO 'cambiado fecha titulo'; filas MOTIVO byte
    armar paso-3 resuelta; correr 1 ensayar.py "$t"; filas DISTINTO 'fecha titulo'; filas MOTIVO ''
    armar paso-4 resuelta; correr 1 ensayar.py "$t"; filas DISTINTO 'titulo'
    armar paso-5 resuelta; correr 0 ensayar.py "$t"; correr 0 comprobar.py "$t"
    armar paso-6 resuelta; correr 0 ensayar.py "$t"; correr 0 comprobar.py "$t"; tiene 'campos: texto, firma, clave, cifrado'
    PYTHON=$python bash check.sh "$t" > /dev/null || falla 'check.sh no pasa'
    correr 0 ensayar.py --ver "$t"
    [[ $(wc -l < "$tmp/salida") -eq 4 ]] || falla 'el envío corregido tendría que tener 4 campos'

    echo '== parte 5: lo que la tabla no mira'
    correr 0 ensayar.py --reiniciar "$t"; tiene 'después de reiniciar la sierra: acepta'

    echo '== el verificador, con otras respuestas'
    armar resuelto resuelta; correr 0 comprobar.py "$t"
    armar campos-de-mas resuelta; correr 0 comprobar.py "$t"
    armar firma-las-dos-cosas firma-las-dos-cosas; correr 0 comprobar.py "$t"
    armar huella-del-molde huella-del-molde; correr 0 comprobar.py "$t"
    armar resuelto copiada-de-lo-que-dio; correr 1 comprobar.py "$t"; tiene 'REVISAR  ajena: escribiste «acepta»'
    marca clave-adjunta 'REVISAR  firma alguien de afuera, con el nombre de Nélida'
    marca retirada-pasa 'REVISAR  firma la clave retirada.'
    marca huella-suelta 'REVISAR  el archivo es otro, de alguien de afuera'
    marca sin-huella 'REVISAR  el archivo es otro, de un envío verdadero'
    marca dos-firmas-sueltas 'REVISAR  el archivo es otro, de un envío verdadero'
    marca firma-adentro 'REVISAR  el archivo es otro, y copia adentro la firma verdadera'
    marca vence-afuera 'REVISAR  una orden vencida, con la fecha cambiada'
    marca sin-vence 'REVISAR  una orden vencida.'
    marca vence-hoy 'REVISAR  una orden que vence hoy'
    marca titulo-afuera 'REVISAR  el título no se lee'
    marca titulo-firmado-a-la-vista 'REVISAR  el título no se lee'
    marca titulo-perdido 'REVISAR  un envío bueno llega entero'
    marca sin-destino 'REVISAR  una orden para otra sierra'
    marca destino-parecido 'REVISAR  una orden para otra sierra'
    marca sin-numero 'REVISAR  el mismo envío, dos veces'
    marca recuerda-la-firma 'REVISAR  la misma orden, firmada de nuevo'
    marca anota-antes 'REVISAR  una orden falsa no gasta'
    marca rechaza-todo 'REVISAR  un envío bueno llega entero'
    marca acepta-todo 'REVISAR  firma alguien de afuera, con otro nombre'
    marca otro-error 'un error, ValueError'
    marca no-se-lee 'No pude leer canal.py: SyntaxError'
}

if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
    practica
else
    echo '== parte 1: instalar'
    python3 -m venv "$tmp/venv"
    python=$tmp/venv/bin/python
    correr 1 ensayar.py entrega; tiene 'No encuentro HPKE y ML-DSA'
    "$python" -m pip install --only-binary=:all: "cryptography>=48.0.1"
    practica
    echo '== la versión más vieja que admite la clase'
    python3 -m venv "$tmp/venv-48"
    python=$tmp/venv-48/bin/python
    "$python" -m pip install --quiet --only-binary=:all: "cryptography==48.0.1"
    practica
fi
echo '== todo bien'
