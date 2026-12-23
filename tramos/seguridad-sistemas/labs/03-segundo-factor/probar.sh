#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Copia el laboratorio a una carpeta temporal, instala ahí la biblioteca y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga cryptography y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
origen=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }

# revisar CUANTOS PARTE NOMBRE: check.sh tiene que marcar esa cantidad de casos.
revisar() {
    local dio=0
    PYTHON=$python bash check.sh "$2" > "$tmp/salida" 2>&1 || dio=$?
    if [[ $1 == mostrar* ]]; then cat "$tmp/salida"; fi
    local quedan=${1#mostrar}
    if [[ $quedan == 0 ]]; then
        [[ $dio == 0 ]] || { cat "$tmp/salida"; falla "$3: tenía que pasar"; }
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' "$tmp/salida") == "$quedan" ]] || { cat "$tmp/salida"; falla "$3: se esperaban $quedan casos para revisar"; }
    fi
    echo "-- check.sh $2: $3 → $quedan para revisar, como se esperaba"
}
# codigos CUANTOS NOMBRE: escribe codigos.py con el cuerpo que llega por la entrada y lo prueba.
codigos() {
    { printf 'import hmac\n\nfrom totp import codigo, paso_de\n\n\ndef aceptar_codigo(cuenta, recibido, ahora):\n    paso = paso_de(ahora)\n'; cat; } > codigos.py
    revisar "$1" codigos "$2"
}
# cambio CUANTOS NOMBRE EXPRESION: decidir.py resuelto, con un cambio de sed.
cambio() {
    sed "$3" "$tmp/resuelto.py" > decidir.py
    ! cmp -s "$tmp/resuelto.py" decidir.py || falla "$2: el cambio no cambió nada"
    revisar "$1" passkeys "$2"
}

sin_biblioteca() {
    echo '== partes 1 y 3, solo con la biblioteca estándar'
    "$python" -B apendice_b.py > "$tmp/salida" && falla 'totp.py sin completar no tenía que coincidir'
    grep -qx 'Coinciden 0 de 18' "$tmp/salida" || falla 'totp.py como se entrega tenía que dar 0 de 18'
    "$python" -B apendice_b.py --detalle
    revisar mostrar2 codigos 'totp.py como se entrega'
    sed -i.bak 's|^    return 0$|    return segundos // PERIODO|' totp.py
    "$python" -B apendice_b.py | tee "$tmp/salida"
    grep -qx 'Coinciden 18 de 18' "$tmp/salida" || falla 'el apéndice B no coincide'
    revisar mostrar2 codigos 'codigos.py como se entrega'

    echo '-- soluciones distintas que valen'
    codigos 0 'guarda los pasos usados' <<'PY'
    for candidato in (paso, paso - 1):
        if candidato not in cuenta["usados"] and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["usados"].append(candidato)
            return True
    return False
PY
    cp codigos.py "$tmp/codigos-resuelto.py"
    codigos 0 'guarda solo el último paso y compara en tiempo constante' <<'PY'
    for candidato in (paso - 1, paso):
        if candidato > cuenta.get("ultimo", -1) and hmac.compare_digest(codigo(cuenta["secreto"], candidato), recibido):
            cuenta["ultimo"] = candidato
            return True
PY
    codigos 0 'guarda los códigos usados' <<'PY'
    if recibido in cuenta["usados"]:
        return False
    if recibido in (codigo(cuenta["secreto"], paso), codigo(cuenta["secreto"], paso - 1)):
        cuenta["usados"].append(recibido)
        return True
    return False
PY
    echo '-- fallas que el verificador tiene que ver'
    codigos 4 'acepta los dos pasos y no recuerda' <<'PY'
    return recibido in (codigo(cuenta["secreto"], paso), codigo(cuenta["secreto"], paso - 1))
PY
    codigos 1 'recuerda solo el último código' <<'PY'
    if recibido in cuenta["usados"]:
        return False
    if recibido in (codigo(cuenta["secreto"], paso), codigo(cuenta["secreto"], paso - 1)):
        cuenta["usados"] = [recibido]
        return True
    return False
PY
    codigos 1 'recuerda el último paso y solo mira si es distinto' <<'PY'
    for candidato in (paso, paso - 1):
        if candidato != cuenta.get("ultimo") and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["ultimo"] = candidato
            return True
    return False
PY
    codigos 2 'recuerda el paso del reloj y no el del código' <<'PY'
    for candidato in (paso, paso - 1):
        if paso not in cuenta["usados"] and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["usados"].append(paso)
            return True
    return False
PY
    codigos 1 'acepta también el paso siguiente' <<'PY'
    for candidato in (paso, paso - 1, paso + 1):
        if candidato not in cuenta["usados"] and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["usados"].append(candidato)
            return True
    return False
PY
    codigos 1 'acepta dos pasos atrás' <<'PY'
    for candidato in (paso, paso - 1, paso - 2):
        if candidato not in cuenta["usados"] and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["usados"].append(candidato)
            return True
    return False
PY
    codigos 2 'gasta el paso aunque el código esté mal' <<'PY'
    for candidato in (paso, paso - 1):
        if candidato not in cuenta["usados"]:
            cuenta["usados"].append(candidato)
            if codigo(cuenta["secreto"], candidato) == recibido:
                return True
    return False
PY
    codigos 1 'pierde el cero del principio' <<'PY'
    for candidato in (paso, paso - 1):
        if candidato not in cuenta["usados"] and str(int(codigo(cuenta["secreto"], candidato))) == recibido:
            cuenta["usados"].append(candidato)
            return True
    return False
PY
    codigos 4 'rechaza todo' <<'PY'
    return False
PY
    cp "$tmp/codigos-resuelto.py" codigos.py
}

con_biblioteca() {
    "$python" -c 'import sys, cryptography; print("== partes 4 a 6 · Python", sys.version.split()[0], "· cryptography", cryptography.__version__)'
    cp "$origen/decidir.py" decidir.py
    "$python" -B diez_respuestas.py | tee "$tmp/salida"
    [[ $(grep -c 'la firma pasa$' "$tmp/salida") == 9 && $(grep -c 'la firma NO pasa$' "$tmp/salida") == 1 ]] || falla 'tenían que pasar nueve firmas'
    revisar mostrar9 passkeys 'decidir.py como se entrega'
    cat > "$tmp/resuelto.py" <<'PY'
from passkeys import PRESENCIA, VERIFICACION, firma_pasa, huella, leer


def decidir(respuesta, credencial, esperado):
    datos = leer(respuesta)
    if datos["type"] != "webauthn.get":
        return "tipo"
    if datos["challenge"] != esperado["desafio"]:
        return "desafio"
    if datos["origin"] not in esperado["origenes"]:
        return "origen"
    if datos["huella_rp_id"] != huella(esperado["rp_id"]):
        return "rpid"
    if not datos["banderas"] & PRESENCIA:
        return "presencia"
    if not datos["banderas"] & VERIFICACION:
        return "verificacion"
    if credencial["algoritmo"] not in esperado["algoritmos"]:
        return "algoritmo"
    if not firma_pasa(credencial, respuesta):
        return "firma"
    return "acepta"
PY
    cp "$tmp/resuelto.py" decidir.py
    revisar 0 passkeys 'decidir.py resuelto'
    "$python" -B diez_respuestas.py --decidir | tee "$tmp/salida"
    [[ $(awk '{printf "%s ", $2}' "$tmp/salida") == 'acepta origen verificacion desafio acepta rpid firma tipo algoritmo presencia ' ]] || falla 'las diez no dieron lo esperado'
    PYTHON=$python bash check.sh | tail -1

    echo '-- otras soluciones que valen'
    cambio 0 'la firma se mira primero' '/not firma_pasa/,/return "firma"/d; s/^    datos = leer(respuesta)$/    datos = leer(respuesta)\n    if not firma_pasa(credencial, respuesta):\n        return "firma"/'
    cambio 0 'banderas con restos y divisiones' 's/not datos\["banderas"\] & PRESENCIA/datos["banderas"] % 2 == 0/; s/not datos\["banderas"\] & VERIFICACION/datos["banderas"] \/\/ 4 % 2 == 0/'
    echo '-- fallas que el verificador tiene que ver'
    cambio 1 'no mira el RP ID' 's/datos\["huella_rp_id"\] != huella(esperado\["rp_id"\])/False/'
    cambio 3 'no mira el origen' 's/datos\["origin"\] not in esperado\["origenes"\]/False/'
    cambio 2 'mira cómo empieza el origen' 's/datos\["origin"\] not in esperado\["origenes"\]/not datos["origin"].startswith(esperado["origenes"][0])/'
    cambio 1 'exige que las banderas valgan 5' 's/^    datos = leer(respuesta)$/    datos = leer(respuesta)\n    if datos["banderas"] not in (1, 4, 5):\n        return "verificacion"/'
    cambio 1 'no mira la presencia' 's/not datos\["banderas"\] & PRESENCIA/False/'
    cambio 1 'no mira la verificación' 's/not datos\["banderas"\] & VERIFICACION/False/'
    cambio 1 'no mira el desafío' 's/datos\["challenge"\] != esperado\["desafio"\]/False/'
    cambio 1 'no mira el algoritmo' 's/credencial\["algoritmo"\] not in esperado\["algoritmos"\]/False/'
    cambio 1 'no mira la firma' 's/not firma_pasa(credencial, respuesta)/False/'
    printf 'def decidir(:\n' > decidir.py
    PYTHON=$python bash check.sh passkeys > "$tmp/salida" 2>&1 && falla 'pasó un programa que no se puede leer'
    grep -q 'No pude leer uno de tus programas: SyntaxError' "$tmp/salida" || falla 'el aviso del error de escritura cambió'
    cp "$tmp/resuelto.py" decidir.py

    echo '== parte 6'
    "$python" -B sitio_falso.py | tee "$tmp/salida"
    [[ $(grep -oE '(acepta|rechaza|contesta: origen)$|se niega|no tiene ninguna' "$tmp/salida" | tr '\n' '|') == 'acepta|rechaza|se niega|no tiene ninguna|contesta: origen|' ]] || falla 'sitio_falso.py no dio lo esperado'
    "$python" -B -c '
from passkeys import *
clave, desafio = crear_passkey(), nuevo_desafio()
ingreso, respuesta = {"desafio": desafio}, responder(clave, desafio)
dos = [atender(ingreso, {clave["id"]: registrar(clave)}, respuesta, lambda *_: "acepta") for _ in range(2)]
assert dos == ["acepta", "sin desafío pendiente"], dos
assert atender({"desafio": desafio}, {}, respuesta, lambda *_: "acepta") == "passkey desconocida"
'
}

mkdir "$tmp/lab"
cp ./*.py check.sh "$tmp/lab"
cd "$tmp/lab"
if [[ -n ${PYTHON:-} ]]; then
    python=$PYTHON
    sin_biblioteca
    con_biblioteca
else
    python=$(command -v python3)
    sin_biblioteca
    # La versión que trae Debian 13 y la más nueva.
    for version in '==43.0.0' ''; do
        entorno=$tmp/entorno$version
        python3 -m venv "$entorno"
        python=$entorno/bin/python
        "$python" -B passkeys.py > "$tmp/salida" 2>&1 && falla 'sin la biblioteca tenía que avisar'
        grep -q 'No encuentro la biblioteca cryptography' "$tmp/salida" || falla 'el aviso de la biblioteca cambió'
        "$python" -m pip install --quiet --disable-pip-version-check --only-binary=:all: "cryptography$version"
        con_biblioteca
    done
fi
echo '== todo bien'
