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
    echo "-- check.sh: $2"
    local dio=0
    PYTHON=$python bash check.sh > salida 2>&1 || dio=$?
    cat salida
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] || falla "$2: tenía que pasar"
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' salida) == "$1" ]] || falla "$2: se esperaban $1 casos para revisar"
    fi
}
# escribir: arma comprobar.py con la función decidir que recibe por la entrada.
escribir() {
    { sed '/^def decidir/,$d' original.py; cat; echo; sed -n '/^if __name__/,$p' original.py; } > comprobar.py
}

practica() {
    python=$1
    mkdir "$tmp/$2"
    cp ./*.py check.sh "$tmp/$2"
    cd "$tmp/$2"
    cp comprobar.py original.py
    "$python" -c 'import sys, jwt, cryptography; print("Python", sys.version.split()[0], "· PyJWT", jwt.__version__, "· cryptography", cryptography.__version__)'

    echo '== partes 1 y 4: emitir y leer'
    "$python" -B leer.py > salida 2>&1 && falla 'leyó tokens que no existen'
    grep -qx 'Faltan los tokens. Corré primero: python proveedor.py' salida || falla 'cambió el aviso de que faltan los tokens'
    "$python" -B proveedor.py
    "$python" -B proveedor.py > salida 2>&1 && falla 'emitió dos veces'
    grep -q 'Ya hay tokens' salida || falla 'cambió el aviso de que ya hay tokens'
    if grep -rq 'PRIVATE KEY' trabajo; then falla 'quedó guardada una clave privada'; fi
    "$python" -B leer.py | tee salida
    [[ $(grep -c '^Token ' salida) == 8 ]] || falla 'no hay ocho tokens'
    [[ $(grep -c 'at+jwt' salida) == 1 && $(grep -c '"regatas"' salida) == 1 && $(grep -c '/vela"' salida) == 1 ]] || falla 'los tokens no son los de la clase'
    "$python" -B leer.py c | grep -qx 'Token C' || falla 'leer.py no acepta una sola letra'
    "$python" -B leer.py Z > salida 2>&1 && falla 'leyó un token que no existe'

    echo '== parte 5: comprobar.py como se entrega'
    "$python" -B comprobar.py | tee salida
    [[ $(cut -d' ' -f2- salida | sort | uniq -c | tr -s ' ' | tr '\n' ',') == ' 6 acepta, 1 firma, 1 otro: ExpiredSignatureError,' ]] || falla 'la versión empezada no da lo que dice la clase'
    revisar 11 'comprobar.py como se entrega'

    escribir <<'PY'
def decidir(token, clave_publica, nonce_enviado):
    try:
        partes = jwt.decode_complete(
            token,
            clave_publica,
            algorithms=["ES384"],
            issuer=EMISOR,
            audience=CLIENTE,
            options={"require": ["exp"]},
        )
    except jwt.InvalidSignatureError:
        return "firma"
    except jwt.ExpiredSignatureError:
        return "vencido"
    except jwt.InvalidIssuerError:
        return "emisor"
    except jwt.InvalidAudienceError:
        return "destinatario"
    except jwt.InvalidTokenError as error:
        return "otro: " + type(error).__name__
    cabecera, campos = partes["header"], partes["payload"]
    if campos.get("nonce") != nonce_enviado:
        return "nonce"
    if cabecera.get("typ", "JWT").upper() != "JWT":
        return "tipo"
    return "acepta"
PY
    cp comprobar.py resuelto.py
    # De a un paso, como pide la práctica.
    "$python" - <<'PY'
import re
r = open("resuelto.py", encoding="utf-8").read()
nonce_y_tipo = r[r.index('    if campos.get("nonce")'):r.index('    return "acepta"')]
tres = r[r.index("    except jwt.ExpiredSignatureError"):r.index("    except jwt.InvalidTokenError")]
tipo = nonce_y_tipo[nonce_y_tipo.index("    if cabecera"):]
open("paso2.py", "w", encoding="utf-8").write(r.replace(nonce_y_tipo, "").replace(tres, ""))
open("paso3.py", "w", encoding="utf-8").write(r.replace(nonce_y_tipo, ""))
open("paso4a.py", "w", encoding="utf-8").write(r.replace(tipo, ""))
PY
    cp paso2.py comprobar.py; revisar 8 'con el paso 2'
    cp paso3.py comprobar.py; revisar 5 'con los pasos 2 y 3'
    cp paso4a.py comprobar.py; revisar 3 'con el nonce y sin el tipo'
    cp resuelto.py comprobar.py; revisar 0 'comprobar.py resuelto'
    "$python" -B comprobar.py | tee salida
    [[ $(cut -d' ' -f2- salida | sort | tr '\n' ' ') == 'acepta acepta destinatario emisor firma nonce tipo vencido ' ]] || falla 'los ocho tokens no dan lo que dice la clase'

    echo '== otras respuestas válidas: el verificador las tiene que aceptar'
    sed 's/cabecera.get("typ", "JWT").upper() != "JWT"/"at+jwt" in cabecera.get("typ", "").lower()/' resuelto.py > comprobar.py
    revisar 0 'busca at+jwt sin mirar mayúsculas'
    sed 's/"require": \["exp"\]/"require": ["exp", "iss", "aud", "nonce"]/; s/issuer=EMISOR/issuer=[EMISOR], leeway=60/' resuelto.py > comprobar.py
    revisar 0 'exige más campos y deja un minuto de margen'
    escribir <<'PY'
def decidir(token, clave_publica, nonce_enviado):
    if (jwt.get_unverified_header(token).get("typ") or "JWT") != "JWT":
        return "tipo"
    try:
        campos = jwt.decode(token, clave_publica, algorithms=["ES384"],
                            options={"require": ["exp"], "verify_aud": False})
    except jwt.ExpiredSignatureError:
        return "vencido"
    except jwt.InvalidTokenError:
        return "firma"
    if campos.get("iss") != EMISOR:
        return "emisor"
    destinatarios = campos.get("aud")
    if destinatarios not in (CLIENTE, [CLIENTE]):
        return "destinatario"
    return "acepta" if campos.get("nonce") == nonce_enviado else "nonce"
PY
    revisar 0 'compara a mano y mira el tipo primero'

    echo '== versiones con una falla: el verificador las tiene que ver'
    sed 's/"require": \["exp"\]//' resuelto.py > comprobar.py
    revisar 1 'no exige el vencimiento'
    sed 's/cabecera.get("typ", "JWT").upper() != "JWT"/cabecera.get("typ") == "at+jwt"/' resuelto.py > comprobar.py
    revisar 2 'conoce una sola forma de escribir el tipo'
    sed 's/campos.get("nonce") != nonce_enviado/"nonce" not in campos/' resuelto.py > comprobar.py
    revisar 1 'mira que haya nonce y no lo compara'
    sed 's/campos.get("nonce") != nonce_enviado/campos["nonce"] != nonce_enviado/' resuelto.py > comprobar.py
    revisar 1 'se corta si falta el nonce'
    sed '/audience=CLIENTE/d; s/"require": \["exp"\]/"require": ["exp"], "verify_aud": False/' resuelto.py > comprobar.py
    revisar 2 'no mira el destinatario'
    sed '/issuer=EMISOR/d' resuelto.py > comprobar.py
    revisar 2 'no mira el emisor'
    sed 's/cabecera.get("typ", "JWT").upper()/cabecera.get("typ", "").upper()/' resuelto.py > comprobar.py
    revisar 1 'rechaza un token sin tipo'
    sed 's/"require": \["exp"\]/"require": ["exp"], "verify_signature": False/' resuelto.py > comprobar.py
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó una versión que no mira la firma'
    grep -q '^REVISAR  uno firmado con otra clave' salida || falla 'no marcó la firma con otra clave'
    printf 'def decidir(:\n' > comprobar.py
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó un programa que no se puede leer'
    grep -q 'No pude leer comprobar.py: SyntaxError' salida || falla 'cambió el aviso del error de escritura'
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
