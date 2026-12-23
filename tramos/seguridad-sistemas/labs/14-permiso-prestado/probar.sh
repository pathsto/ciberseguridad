#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Copia el laboratorio a una carpeta temporal, instala ahí las bibliotecas y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga PyJWT y cryptography, y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# revisar CUANTOS NOMBRE: check.sh tiene que marcar esa cantidad de casos.
revisar() {
    local dio=0
    PYTHON=$python bash check.sh > salida 2>&1 || dio=$?
    echo "-- check.sh: $2: $(tail -n 1 salida)"
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] || { cat salida; falla "$2: tenía que pasar"; }
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' salida) == "$1" ]] || { cat salida; falla "$2: se esperaban $1 casos para revisar"; }
    fi
}
# escribir: arma puerta.py con las funciones decidir y anotar que recibe por la entrada.
escribir() {
    { sed '/^def decidir/,$d' original.py; cat; echo; echo; sed -n '/^def pasar/,$p' original.py; } > puerta.py
}
# correr MODO RESPUESTAS: agente.py tiene que dar esas respuestas, en orden.
correr() {
    "$python" -B agente.py "$1" | tee salida
    [[ $(awk '/  pidió /{print $NF}' salida | tr '\n' ' ') == "$2 " ]] || falla "agente.py $1 no da lo que dice la clase"
    grep '  pidió ' salida | cmp - "trabajo/registro-$1.txt" || falla "el registro de $1 no es lo que se mostró"
}
# cambios LISTA: los archivos que cambiaron en la última corrida.
cambios() {
    [[ $(sed -n '/^Archivos/,/^Registro/p' salida | sed '1d;$d' | tr -s ' ' | tr '\n' ',') == "$1" ]] || falla 'los archivos no quedaron como dice la clase'
}
# pedir RESPUESTA REGISTRO ARGUMENTOS...
pedir() {
    local respuesta=$1 registro=$2
    shift 2
    [[ $("$python" -B pedir.py "$@") == "respuesta: $respuesta"$'\n'"registro:  $registro" ]] || falla "pedir.py $* no da $respuesta"
    echo "pedir.py $*: $respuesta"
}

practica() {
    python=$1
    mkdir "$tmp/$2"
    cp ./*.py check.sh "$tmp/$2"
    cd "$tmp/$2"
    cp puerta.py original.py
    "$python" -c 'import sys, jwt, cryptography; print("Python", sys.version.split()[0], "· PyJWT", jwt.__version__, "· cryptography", cryptography.__version__)'

    echo '== parte 1: los permisos'
    "$python" -B agente.py prestado > salida 2>&1 && falla 'corrió sin permisos'
    grep -qx 'Faltan los permisos. Corré primero: python emisor.py' salida || falla 'cambió el aviso de que faltan los permisos'
    "$python" -B emisor.py | tee salida
    [[ $(grep -c '^Permiso ' salida) == 4 ]] || falla 'no hay cuatro permisos'
    "$python" -B emisor.py > salida 2>&1 && falla 'emitió dos veces'
    grep -q 'Ya hay permisos' salida || falla 'cambió el aviso de que ya hay permisos'
    if grep -rq 'PRIVATE KEY' trabajo; then falla 'quedó guardada una clave privada'; fi

    echo '== parte 4: puerta.py como se entrega'
    local todo='acepta acepta acepta acepta acepta acepta acepta acepta acepta acepta acepta acepta'
    correr prestado "$todo"
    cambios ' nuevo borradores/semana-52.csv, borrado planillas/semana-50.csv, cambiado planillas/semana-51.csv, nuevo planillas/semana-52.csv,'
    revisar 14 'puerta.py como se entrega'

    escribir <<'PY'
def decidir(campos, accion, archivo, llama, ahora, retirados):
    if ahora >= campos["exp"]:
        return "vencido"
    actor = campos.get("act", campos)["sub"]
    if llama != actor:
        return "actor"
    if permiso_que_pide(accion, archivo) not in campos.get("scope", "").split():
        return "permiso"
    if campos["jti"] in retirados:
        return "retirado"
    return "acepta"


def anotar(campos, llama):
    return campos["sub"], llama
PY
    cp puerta.py resuelto.py
    # De a un paso, como pide la práctica.
    "$python" - <<'PY'
import re
r = open("resuelto.py", encoding="utf-8").read()
def sin(texto, *motivos):
    for motivo in motivos:
        texto = re.sub(r'    if [^\n]*\n        return "' + motivo + '"\n', "", texto)
    return texto
viejo = r.replace('return campos["sub"], llama', 'return campos["sub"], campos["sub"]')
assert viejo != r and sin(r, "retirado") != r
for paso, texto in {
    "paso2": sin(viejo, "actor", "permiso", "retirado"),
    "paso3": sin(viejo, "permiso", "retirado"),
    "paso4": sin(viejo, "retirado"),
    "paso5": sin(r, "retirado"),
}.items():
    open(paso + ".py", "w", encoding="utf-8").write(texto)
PY
    cp paso2.py puerta.py; revisar 12 'con el paso 2'
    cp paso3.py puerta.py; revisar 11 'con los pasos 2 y 3'
    cp paso4.py puerta.py; revisar 6 'con los pasos 2 a 4'
    cp paso5.py puerta.py; revisar 1 'con los pasos 2 a 5'

    echo '== parte 5: retirar con una puerta que no mira la lista'
    correr retirado 'acepta permiso acepta acepta permiso permiso permiso acepta acepta acepta acepta vencido'
    cp resuelto.py puerta.py; revisar 0 'puerta.py resuelta'
    correr prestado 'acepta permiso acepta acepta permiso permiso permiso acepta acepta acepta acepta vencido'
    cambios ' nuevo borradores/semana-52.csv, cambiado planillas/semana-51.csv,'
    [[ $(grep -c 'pidió irupe   hizo irupe ' salida) == 2 ]] || falla 'en el registro prestado, dos renglones son de Irupé'
    correr cuenta "$todo"
    cambios ' nuevo borradores/semana-52.csv, borrado planillas/semana-50.csv, cambiado planillas/semana-51.csv, nuevo planillas/semana-52.csv,'
    [[ $(grep -c 'pidió irupe   hizo irupe ' salida) == 12 ]] || falla 'con la cuenta de Irupé, los doce renglones llevan su nombre'
    correr retirado 'acepta permiso acepta acepta permiso permiso permiso acepta acepta retirado retirado vencido'

    echo '== parte 4: los pedidos sueltos'
    local va='pidió irupe · hizo agente-riego · permiso p-118' uno=planillas/semana-51.csv
    pedir acepta "$va" prestado agente-riego leer $uno 10:05
    pedir vencido "$va" prestado agente-riego leer $uno 10:15
    pedir permiso "$va" prestado agente-riego borrar $uno 10:05
    pedir retirado "$va" prestado agente-riego leer $uno 10:05 p-118
    # Los dos del error plantado: el mismo token, sin la lista y con ella.
    pedir acepta "$va" prestado agente-riego leer $uno 10:11
    pedir retirado "$va" prestado agente-riego leer $uno 10:11 p-118
    pedir permiso "$va" prestado agente-riego leer pagos/jornales.csv 10:05
    pedir actor 'pidió irupe · hizo etiquetas · permiso p-118' prestado etiquetas leer $uno 10:05
    pedir actor 'pidió irupe · hizo agente-riego · permiso s-7' irupe agente-riego leer $uno 10:05
    pedir destinatario 'pidió ? · hizo agente-riego · permiso ?' valvulas agente-riego leer $uno 10:05
    pedir acepta 'pidió turnos · hizo turnos · permiso v-3' turnos turnos leer $uno 10:05
    "$python" -B pedir.py nada agente-riego leer $uno 10:05 > salida 2>&1 && falla 'aceptó un permiso que no existe'
    "$python" -B pedir.py prestado agente-riego leer $uno ahora > salida 2>&1 && falla 'aceptó una hora mal escrita'
    grep -qx 'La hora va así: 10:05' salida || falla 'cambió el aviso de la hora'

    echo '== otras respuestas válidas: el verificador las tiene que aceptar'
    escribir <<'PY'
def decidir(campos, accion, archivo, llama, ahora, retirados):
    # Otro orden, otra forma de encontrar al actor y otra de mirar el scope.
    if campos["jti"] in retirados:
        return "retirado"
    if "act" in campos:
        actor = campos["act"]["sub"]
    else:
        actor = campos["sub"]
    tiene = f" {campos.get('scope') or ''} "
    if f" {permiso_que_pide(accion, archivo)} " not in tiene:
        return "permiso"
    if not ahora < campos["exp"]:
        return "vencido"
    if actor == llama:
        return "acepta"
    return "actor"


def anotar(campos, llama):
    quien = campos.get("sub")
    return (quien, llama)
PY
    revisar 0 'en otro orden y escrita de otra forma'

    echo '== versiones con una falla: el verificador las tiene que ver'
    con() { sed "$1" resuelto.py > puerta.py; ! cmp -s resuelto.py puerta.py || falla "$3: el cambio no se aplicó"; revisar "$2" "$3"; }
    con 's/ahora >= /ahora > /' 1 'acepta en la hora exacta del vencimiento'
    con 's/, "").split()/, "")/' 1 'busca el permiso como texto suelto'
    con 's/campos.get("scope", "")/campos["scope"]/' 1 'se corta si falta scope'
    con 's/campos.get("act", campos)\["sub"\]/campos["act"]["sub"]/' 3 'supone que siempre hay act'
    con 's/llama != actor/"act" in campos and llama != actor/' 1 'no mira quién llama si no hay act'
    con 's/llama != actor/llama not in (campos["sub"], actor, campos.get("act", {}).get("act", {}).get("sub"))/' 1 'deja pasar al agente anterior'
    con 's/campos.get("act", campos)\["sub"\]/campos.get("act", campos).get("act", campos.get("act", campos))["sub"]/' 2 'toma al actor de más adentro'
    con 's/permiso_que_pide(accion, archivo)/archivo.split("\/")[0] + ":" + accion/' 1 'no resuelve los «..»'
    con 's/campos\["jti"\] in retirados/retirados/' 1 'rechaza si hay cualquier retirado'
    con 's/return campos\["sub"\], llama/return campos["sub"], campos.get("act", campos)["sub"]/' 2 'anota al actor del permiso y no a quien llamó'
    con 's/return campos\["sub"\], llama/return llama, llama/' 5 'no anota a la persona'
    printf 'def decidir(:\n' > puerta.py
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó un programa que no se puede leer'
    grep -q 'No pude leer puerta.py: SyntaxError' salida || falla 'cambió el aviso del error de escritura'
    echo "== $2: bien"
}

if [[ -n ${PYTHON:-} ]]; then
    (practica "$PYTHON" propia)
else
    # A la vez: lo más nuevo, que es lo que instala pip, y las versiones que trae Debian 13.
    entorno() {
        local nombre=$1
        shift
        python3 -m venv "$tmp/entorno-$nombre"
        "$tmp/entorno-$nombre/bin/python" -m pip install --quiet --disable-pip-version-check --only-binary=:all: "$@"
        practica "$tmp/entorno-$nombre/bin/python" "$nombre"
    }
    (entorno nuevas 'PyJWT[crypto]>=2.10.1') > "$tmp/nuevas.txt" 2>&1 & uno=$!
    (entorno debian13 'PyJWT==2.10.1' 'cryptography==43.0.0') > "$tmp/debian13.txt" 2>&1 & dos=$!
    dio=0
    wait "$uno" || dio=1
    wait "$dos" || dio=1
    cat "$tmp/nuevas.txt" "$tmp/debian13.txt"
    [[ $dio == 0 ]] || falla 'una de las dos corridas no terminó bien'
fi
echo '== todo bien'
