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
variante() { "$python" mantenimiento.py "$1" "$2"; }
# columna N: esa columna de la tabla de «ver», una línea por archivo.
columna() { "$python" deposito.py ver | awk -v n="$1" '/^(arroyo|ladera|umbria) /{print $n}'; }

practica() {
    echo "== con $("$python" --version) y cryptography $("$python" -c 'import cryptography; print(cryptography.__version__)')"
    export TRABAJO=$tmp/trabajo
    rm -rf "$TRABAJO"; mkdir "$TRABAJO"
    correr 1 deposito.py;          tiene 'Uso: deposito.py crear'
    correr 1 deposito.py ver;      tiene 'Todavía no hay depósito'
    correr 1 deposito.py crear;    tiene 'Copiá claves.py'

    echo '== parte 2: armar el depósito'
    cp claves.py "$TRABAJO/claves.py"
    correr 1 deposito.py crear;    tiene 'Falta completar guardar'
    variante sin-parte-3 "$TRABAJO/claves.py"
    correr 0 deposito.py crear;    tiene 'Depósito creado, con la maestra m1.'
    correr 0 deposito.py ver;      tiene 'en el llavero: m1'
    correr 0 deposito.py abrir ladera; tiene 'ladera: cosecha 340 g; lugar: bajo la encina partida'
    correr 1 deposito.py abrir loma;   tiene 'Hay: arroyo, ladera, umbria'
    cat "$TRABAJO/deposito/ladera.ficha"
    correr 1 comprobar.py "$TRABAJO/claves.py"
    tiene 'bien    parte 2: los archivos no comparten'; tiene 'REVISAR parte 3'
    # Un archivo entero puesto en el lugar de otro se rechaza.
    cp -R "$TRABAJO/deposito" "$tmp/aparte"
    cp "$tmp/aparte/umbria.caja" "$TRABAJO/deposito/ladera.caja"
    cp "$tmp/aparte/umbria.ficha" "$TRABAJO/deposito/ladera.ficha"
    correr 1 deposito.py abrir ladera; tiene 'RECHAZADO (InvalidTag)'
    cp "$tmp"/aparte/ladera.* "$TRABAJO/deposito/"; rm -r "$tmp/aparte"

    echo '== parte 3: cambiar la maestra'
    correr 1 deposito.py cambiar-maestra; tiene 'Falta completar cambiar_maestra'
    correr 0 deposito.py ver;             tiene 'en el llavero: m1'; no_tiene 'm2'
    variante sin-parte-4 "$TRABAJO/claves.py"
    correr 1 deposito.py retirar m1;      tiene 'todavía la usan arroyo, ladera, umbria'
    local cajas fichas
    cajas=$(columna 2); fichas=$(columna 3)
    correr 0 deposito.py cambiar-maestra; tiene 'Maestra nueva: m2. Fichas rehechas: 3.'
    correr 0 deposito.py ver;             tiene 'en el llavero: m1, m2'
    [[ $(columna 2) == "$cajas" ]] || falla 'cambiaron las cajas'
    [[ -z $(comm -12 <(sort <<< "$fichas") <(columna 3 | sort)) ]] || falla 'alguna ficha no cambió'
    [[ $(columna 4 | sort -u) == m2 ]] || falla 'alguna ficha no dice m2'
    correr 0 deposito.py retirar m1;      tiene 'Maestra m1 borrada'
    correr 0 deposito.py abrir ladera;    tiene 'encina partida'
    correr 1 deposito.py retirar m1;      tiene 'no está en el llavero'

    echo '== parte 4: tres copias robadas'
    correr 1 deposito.py probar-copia;    tiene 'Nadie se llevó nada'
    # Primer caso: la clave de datos de ladera y su caja.
    correr 0 deposito.py copiar ladera
    correr 0 deposito.py cambiar-maestra
    correr 0 deposito.py probar-copia
    tiene 'la caja que se llevó  ladera  ABRE'; tiene 'la caja de hoy        ladera  ABRE'
    tiene 'la caja de hoy        arroyo  no abre'; tiene 'la caja de hoy        umbria  no abre'
    correr 1 deposito.py cambiar-datos ladera; tiene 'Falta completar cambiar_clave_de_datos'
    variante resuelto "$TRABAJO/claves.py"
    correr 0 deposito.py cambiar-datos ladera
    correr 0 deposito.py probar-copia
    tiene 'la caja que se llevó  ladera  ABRE'; tiene 'la caja de hoy        ladera  no abre'
    correr 0 deposito.py abrir ladera;    tiene 'encina partida'
    # Con la clave de datos y permiso para escribir, una caja falsa abre. Con otra clave de datos, no.
    correr 0 deposito.py copiar ladera
    cat > "$tmp/falsa.py" <<'FIN'
import os
import runpy
trabajo = os.environ["TRABAJO"]
claves = runpy.run_path(trabajo + "/claves.py")
clave = bytes.fromhex(open(trabajo + "/afuera/ladera.datos").read())
falsa = claves["cifrar"](clave, "cosecha 0 g; lugar: ninguno".encode(), "ladera")
open(trabajo + "/deposito/ladera.caja", "wb").write(falsa)
FIN
    correr 0 "$tmp/falsa.py"
    correr 0 deposito.py abrir ladera;    tiene 'ladera: cosecha 0 g; lugar: ninguno'
    correr 0 deposito.py cambiar-datos ladera
    correr 0 "$tmp/falsa.py"
    correr 1 deposito.py abrir ladera;    tiene 'RECHAZADO (InvalidTag)'
    # Segundo caso: la maestra sola.
    correr 0 deposito.py crear;           tiene 'Había una carpeta deposito'
    correr 0 deposito.py copiar maestra
    correr 0 deposito.py probar-copia;    [[ $(grep -c 'ABRE' "$tmp/salida") == 3 ]] || falla 'tenían que abrir tres'
    correr 0 deposito.py cambiar-maestra
    correr 0 deposito.py probar-copia;    no_tiene 'ABRE'
    # Tercer caso: la maestra y toda la carpeta.
    correr 0 deposito.py crear
    correr 0 deposito.py copiar carpeta
    correr 0 deposito.py cambiar-maestra
    correr 0 deposito.py retirar m1
    correr 0 deposito.py probar-copia;    [[ $(grep -c 'ABRE' "$tmp/salida") == 6 ]] || falla 'tenían que abrir seis'
    correr 0 deposito.py cambiar-datos todos
    correr 0 deposito.py probar-copia
    [[ $(grep -c 'la caja que se llevó.*ABRE' "$tmp/salida") == 3 ]] || falla 'la copia tenía que seguir abriendo'
    [[ $(grep -c 'la caja de hoy.*no abre' "$tmp/salida") == 3 ]] || falla 'las cajas de hoy tenían que rechazarla'

    echo '== parte 5: el agente'
    correr 0 agente.py con-clave
    tiene 'resultado del encargo: 850 g'; no_tiene 'RECHAZADO'; tiene 'Registro: no hay'
    correr 0 agente.py con-pedidos
    tiene 'resultado del encargo: 850 g'; tiene 'arroyo: rechazado'; no_tiene 'junto al vado'
    [[ $(grep -c 'RECHAZADO' "$tmp/salida") == 4 ]] || falla 'tenían que ser cuatro rechazos'
    correr 1 agente.py; tiene 'con-pedidos'

    echo '== el verificador'
    for vez in $(seq 10); do "$python" comprobar.py "$TRABAJO/claves.py" > "$tmp/salida" || { cat "$tmp/salida"; falla "la solución no pasó en la vuelta $vez"; }; done
    PYTHON=$python bash check.sh "$TRABAJO/claves.py"
    acepta() { variante "$1" "$tmp/variante.py"; echo "variante: $1"; correr 0 comprobar.py "$tmp/variante.py"; tiene 'Todo pasa.'; }
    acepta ficha-en-el-lugar
    acepta sin-guardar
    rechaza() { variante "$1" "$tmp/variante.py"; echo "variante: $1"; correr 1 comprobar.py "$tmp/variante.py"; tiene "$2"; }
    rechaza todo-con-la-maestra 'El texto se cifró con la maestra'
    rechaza clave-a-la-vista 'quedó sin cifrar, a la vista'
    rechaza sin-envolver 'No encuentro la clave de datos cifrada'
    rechaza id-viejo "La ficha dice que la maestra es 'm7'"
    rechaza solo-el-id 'la caja de siempre no abre'
    rechaza otra-clave-al-envolver 'la caja de siempre no abre'
    rechaza misma-clave-de-datos 'La clave de datos es la misma de antes'
    rechaza solo-la-ficha 'La caja es la misma de antes'
    rechaza nombre-fijo 'abrir no devolvió el texto'
    rechaza sin-return 'cambiar_maestra tiene que devolver una ficha'
    rechaza sin-encode 'Se cortó con TypeError'
    rechaza sin-nombre 'Un archivo abrió con el nombre de otro'
    rechaza nonce-fijo 'Se repitió un nonce'
    correr 1 comprobar.py claves.py; tiene 'REVISAR parte 2'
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
