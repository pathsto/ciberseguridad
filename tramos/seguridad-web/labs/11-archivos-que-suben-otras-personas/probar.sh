#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Copia el laboratorio a una carpeta temporal, instala ahí Flask y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga Flask, y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }

# revisar CUANTOS NOMBRE [TEXTO]: check.sh tiene que marcar esa cantidad de casos y mostrar ese texto.
# Lo que no coincide queda anotado y la prueba sigue, para ver todo en una sola corrida.
revisar() {
    local dio=0 marca
    PYTHON=$python bash check.sh > salida 2>&1 || dio=$?
    marca=$(grep -c '^REVISAR' salida || true)
    echo "-- check.sh, $2: $marca para revisar"
    if [[ $marca != "$1" || $dio != $(( $1 > 0 )) ]] || ! grep -qF -- "${3:-}" salida; then
        echo "MAL: se esperaban $1 casos y el texto «${3:-}»" | tee -a mal
        grep -v '^bien' salida || true
    fi
}

# cambiar ARCHIVO VIEJO NUEVO [VIEJO NUEVO...]: cada texto viejo tiene que estar una sola vez.
cambiar() {
    "$python" - "$@" <<'PY2'
import sys
archivo, *pares = sys.argv[1:]
texto = open(archivo, encoding="utf-8").read()
for viejo, nuevo in zip(pares[::2], pares[1::2]):
    assert texto.count(viejo) == 1, (texto.count(viejo), viejo)
    texto = texto.replace(viejo, nuevo)
open(archivo, "w", encoding="utf-8").write(texto)
PY2
}

# poner ARCHIVO FUNCION: cambia esa función del archivo por la que llega por la entrada.
poner() {
    cat > nueva.txt
    "$python" - "$1" "$2" <<'PY2'
import re, sys
archivo, nombre = sys.argv[1:]
texto = open(archivo, encoding="utf-8").read()
nueva = open("nueva.txt", encoding="utf-8").read().strip("\n") + "\n"
patron = re.compile(rf"^def {nombre}\(.*?(?=^\S|\Z)", re.M | re.S)
assert len(patron.findall(texto)) == 1, nombre
open(archivo, "w", encoding="utf-8").write(patron.sub(lambda _: nueva + "\n\n", texto))
PY2
}

# escribir_pruebas: completa pruebas.py con las de la solución.
escribir_pruebas() {
    "$python" - <<'PY2'
texto = open("pruebas.py", encoding="utf-8").read()
marca = "    # Parte 4:"
assert texto.count(marca) == 1
nuevas = '''    def test_texto(self):
        for contenido in (b"Esto es un texto", PAGINA):
            antes = self.en_disco()
            respuesta = self.subir(ALMA, 1, "notas.png", contenido)
            self.assertEqual(respuesta.status_code, 415)
            self.assertEqual(self.en_disco(), antes)

    def test_puntos(self):
        respuesta = self.subir(ALMA, 1, "../logo.png", FOTO)
        self.assertEqual(self.en_disco()["publica/logo.png"], datos.LOGO)
        self.assertEqual(self.pedir(ALMA, respuesta).data, FOTO)

    def test_iguales(self):
        otra = datos.imagen(60, 160, 80)
        de_alma = self.subir(ALMA, 1, "pantalla.png", FOTO)
        de_bruno = self.subir(BRUNO, 2, "pantalla.png", otra)
        self.assertEqual(self.pedir(ALMA, de_alma).data, FOTO)
        self.assertEqual(self.pedir(BRUNO, de_bruno).data, otra)

    def test_grande(self):
        antes = self.en_disco()
        respuesta = self.subir(ALMA, 1, "enorme.png", datos.imagen(1, 2, 3, lado=1000, nivel=0))
        self.assertEqual(respuesta.status_code, 413)
        self.assertEqual(self.en_disco(), antes)

    def test_cupo(self):
        for _ in range(taller.CUPO_ARCHIVOS):
            self.assertEqual(self.subir(ALMA, 1, "radio.png", FOTO).status_code, 201)
        antes = self.en_disco()
        self.assertEqual(self.subir(ALMA, 1, "radio.png", FOTO).status_code, 409)
        self.assertEqual(self.en_disco(), antes)
        # El cupo es de cada cuenta: Bruno todavía puede.
        self.assertEqual(self.subir(BRUNO, 2, "radio.png", FOTO).status_code, 201)

    def test_ajena(self):
        subida = self.subir(ALMA, 1, "radio.png", FOTO)
        respuesta = self.pedir(BRUNO, subida)
        self.assertIn(respuesta.status_code, (403, 404))
        self.assertNotEqual(respuesta.data, FOTO)

    def test_tipo(self):
        # Una foto de verdad que dice ser una página.
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "radio.png", FOTO, tipo="text/html"))
        self.assertEqual(respuesta.mimetype, "image/png")
        self.assertEqual(respuesta.headers.get("X-Content-Type-Options"), "nosniff")
        self.assertFalse(respuesta.headers.get("Content-Disposition", "").startswith("attachment"))

    def test_presupuesto(self):
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "presupuesto.pdf", pdf(), tipo="application/pdf"))
        self.assertEqual(respuesta.data, pdf())
        self.assertTrue(respuesta.headers.get("Content-Disposition", "").startswith("attachment"))


'''
inicio, resto = texto.split(marca)
open("pruebas.py", "w", encoding="utf-8").write(inicio + nuevas + resto[resto.index("if __name__"):])
PY2
}

practica() {
    python=$1
    mkdir "$tmp/$2"
    cp ./*.py check.sh "$tmp/$2"
    cd "$tmp/$2"
    "$python" -c 'import sys, sqlite3; from importlib.metadata import version; print("Python", sys.version.split()[0], "· Flask", version("flask"), "· Werkzeug", version("werkzeug"), "· SQLite", sqlite3.sqlite_version)'
    cmp taller.py sin_arreglo.py || falla 'taller.py y sin_arreglo.py se entregan iguales'

    echo '== generar.py'
    "$python" -B generar.py | tee salida
    [[ $(ls trabajo/archivos | wc -l) == 10 ]] || falla 'no escribió los diez archivos'
    echo '== rutas.py'
    "$python" -B rutas.py | tee salida
    grep -qE '^\.\./fotos-viejas/radio\.png .* sí +no$' salida || falla 'rutas.py: la carpeta vecina'
    [[ $(tail -n 1 salida) == *publica/logo.png* ]] || falla 'rutas.py: borrar «../» una vez'

    echo '== pruebas.py como se entrega'
    { "$python" -B pruebas.py 2>&1 || true; } | grep -vE '^  File|^Traceback|^    ' | tee salida
    grep -qx 'FAILED (failures=1)' salida && grep -q '^FAIL: test_permiso' salida || falla 'tenía que fallar solo test_permiso'
    echo '== recorrer.py sin_arreglo'
    "$python" -B recorrer.py sin_arreglo | tee salida
    grep -q 'el logo del taller: CAMBIADO' salida || falla 'el logo tenía que cambiar'
    grep -q '^igual-1 .*NO es el que se envió' salida || falla 'la segunda pantalla tenía que tapar a la primera'
    echo '== check.sh sin tocar nada'
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó sin hacer nada'
    cat salida

    echo '== pruebas.py resuelto, contra la aplicación sin arreglar'
    escribir_pruebas
    cp pruebas.py pruebas_resuelto.py
    { "$python" -B pruebas.py 2>&1 || true; } | grep -vE '^  File|^Traceback|^    ' | cut -c1-200 | tee salida
    grep -qx 'FAILED (failures=9)' salida || falla 'sin el arreglo tienen que fallar nueve pruebas, sin errores'

    echo '== el arreglo, parte 4'
    poner taller.py tipo_permitido <<'PY2'
def tipo_permitido(nombre, contenido):
    """Devuelve el tipo de la lista que le toca al archivo, o None si no se acepta."""
    extension = pathlib.PurePath(nombre).suffix.lower()
    if extension not in PERMITIDOS:
        return None
    tipo, primeros = PERMITIDOS[extension]
    return tipo if contenido.startswith(primeros) else None
PY2
    poner taller.py subir <<'PY2'
def subir(numero):
    """Recibe un archivo para una reparación y lo guarda."""
    cuenta = cuenta_actual()
    if reparacion_de(cuenta, numero) is None:
        abort(404)
    archivo = request.files.get("archivo")
    if archivo is None or not archivo.filename:
        abort(400)
    contenido = archivo.read()
    tipo = tipo_permitido(archivo.filename, contenido)
    if tipo is None:
        abort(415)
    usado = usado_por(cuenta)
    if usado["archivos"] >= CUPO_ARCHIVOS or usado["bytes"] + len(contenido) > CUPO_BYTES:
        abort(409)
    guardado = "archivos/" + secrets.token_hex(16)
    lugar(guardado).write_bytes(contenido)
    return {"archivo": anotar(numero, cuenta, archivo.filename, tipo, len(contenido), guardado)}, 201
PY2
    cambiar taller.py 'SESSION_COOKIE_SAMESITE="Lax",' 'SESSION_COOKIE_SAMESITE="Lax", MAX_CONTENT_LENGTH=MAXIMO_POR_PEDIDO,'
    { "$python" -B pruebas.py 2>&1 || true; } | grep -vE '^  File|^Traceback|^    ' | cut -c1-200 | tee salida
    grep -qx 'FAILED (failures=3)' salida || falla 'con la parte 4 tienen que fallar las tres de la parte 5'
    echo '== el arreglo, parte 5'
    poner taller.py devolver <<'PY2'
def devolver(numero):
    """Devuelve un archivo por su número, solo a la cuenta dueña de la reparación."""
    cuenta = cuenta_actual()
    fila = base().execute("SELECT * FROM archivos WHERE numero = ?", (numero,)).fetchone()
    if fila is None or reparacion_de(cuenta, fila["reparacion"]) is None:
        abort(404)
    respuesta = send_file(lugar(fila["guardado"]), mimetype=fila["tipo"],
                          as_attachment=fila["tipo"] not in IMAGENES,
                          download_name=f"archivo-{numero}" + TERMINACION.get(fila["tipo"], ""))
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta
PY2
    cp taller.py resuelto.py
    "$python" -B pruebas.py 2>&1 | tee salida
    grep -qx 'OK' salida && grep -q '^Ran 10 tests' salida || falla 'con el arreglo tienen que pasar las diez'
    "$python" -B recorrer.py | tee salida
    grep -q 'el logo del taller: el de siempre' salida || falla 'el logo cambió'
    grep -q 'NO es el que se envió' salida && falla 'un archivo tapó a otro'
    grep -q '^mezcla .*200 image/png' salida || falla 'la mezcla tenía que pasar'
    revisar 0 'todo resuelto'
    cat salida

    if [[ $2 != primera ]]; then
        echo '== en el navegador'
        "$python" -B navegador.py || falla 'el navegador'
        echo '== mirar.py'
        "$python" -B mirar.py > salida 2>&1 & local servidor=$!
        for _ in $(seq 50); do curl -s -o /dev/null http://127.0.0.1:8018/ && break; sleep 0.2; done
        curl -s http://127.0.0.1:8018/ | grep -q 'texto: no entró (415)' || { kill "$servidor"; cat salida; falla 'mirar.py no contesta'; }
        kill "$servidor"; wait "$servidor" 2>/dev/null || true
    fi

    # Cada variante corre en su propia copia, hasta cuatro a la vez. Los informes salen en orden.
    variantes=0
    aparte() {
        while (( $(jobs -rp | wc -l) >= 4 )); do wait -n || true; done
        variantes=$((variantes + 1))
        local lugar="variante-$variantes"
        mkdir "$lugar"
        cp ./*.py check.sh "$lugar"
        (cd "$lugar"; "$@") > "$lugar/informe" 2>&1 || echo "MAL: $* no terminó" >> "$lugar/mal" &
    }
    # con CUANTOS NOMBRE TEXTO VIEJO NUEVO...: parte de lo resuelto y cambia eso.
    con() {
        local cuantos=$1 nombre=$2 dice=$3
        shift 3
        cambiar taller.py "$@"
        revisar "$cuantos" "$nombre" "$dice"
    }
    # Más estricto: rechaza los nombres con «/» y los tipos que no coinciden. Sus pruebas también cambian.
    estricto() {
        cambiar taller.py '    if tipo is None:' '    if tipo is None or tipo != archivo.mimetype or "/" in archivo.filename:'
        cambiar pruebas.py '        self.assertEqual(self.pedir(ALMA, respuesta).data, FOTO)' '        self.assertEqual(respuesta.status_code, 415)' \
            'respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "radio.png", FOTO, tipo="text/html"))' \
            $'self.assertEqual(self.subir(ALMA, 1, "radio.png", FOTO, tipo="text/html").status_code, 415)\n        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "radio.png", FOTO))'
        revisar 0 'rechaza nombres con «/» y tipos que no coinciden'
    }
    # sin NOMBRE TEXTO [CUANTOS]: borra esa prueba.
    sin() {
        "$python" - "$1" <<'PY2'
import re, sys
texto = open("pruebas.py", encoding="utf-8").read()
nuevo = re.sub(rf"    def {sys.argv[1]}\(.*?(?=    def |if __name__)", "", texto, flags=re.S)
assert nuevo != texto
open("pruebas.py", "w", encoding="utf-8").write(nuevo)
PY2
        revisar "${3:-1}" "sin $1" "si $2, tus pruebas no avisan"
    }
    roto() {
        printf 'def (:\n' > taller.py
        PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó un programa que no se puede leer'
        grep 'No pude leer taller.py: SyntaxError' salida
    }

    # Otras respuestas válidas: el verificador las tiene que aceptar.
    aparte con 0 'otro nombre al azar y la extensión de la lista' '' \
        'secrets.token_hex(16)' 'secrets.token_urlsafe(24) + pathlib.PurePath(archivo.filename).suffix.lower()'
    aparte con 0 'nosniff en todas las respuestas' '' \
        'respuesta.headers["Cache-Control"]' $'respuesta.headers["X-Content-Type-Options"] = "nosniff"\n        respuesta.headers["Cache-Control"]' \
        $'    respuesta.headers["X-Content-Type-Options"] = "nosniff"\n    return respuesta\n\n\ndef publico' $'    return respuesta\n\n\ndef publico'
    aparte con 0 'el PDF como application/octet-stream' '' \
        'mimetype=fila["tipo"],' 'mimetype=fila["tipo"] if fila["tipo"] in IMAGENES else "application/octet-stream",'
    aparte con 0 '403 para lo ajeno' '' \
        $'if reparacion_de(cuenta, numero) is None:\n        abort(404)' $'if reparacion_de(cuenta, numero) is None:\n        abort(403)' \
        $'fila["reparacion"]) is None:\n        abort(404)' $'fila["reparacion"]) is None:\n        abort(403)'
    aparte con 0 'una subcarpeta por cuenta' '' \
        '"archivos/" + secrets.token_hex(16)' 'f"archivos/{cuenta}/" + secrets.token_hex(16)' \
        'lugar(guardado).write_bytes' $'lugar(guardado).parent.mkdir(exist_ok=True)\n    lugar(guardado).write_bytes'
    aparte estricto
    # Arreglos con una falla: el verificador los tiene que ver.
    aparte con 6 'sin mirar los primeros bytes' 'no entra: un texto llamado .png' 'contenido.startswith(primeros)' 'True'
    aparte con 1 'la extensión sin pasar a minúsculas' 'una foto .JPG, en mayúsculas' '.suffix.lower()' '.suffix'
    aparte con 7 'el nombre que llegó, en la carpeta privada' 'en el disco lleva el nombre que llegó' \
        'secrets.token_hex(16)' 'archivo.filename'
    aparte con 7 'en la carpeta pública' 'el nombre y el lugar en el disco: no quedó en archivos/' '"archivos/" + secrets' '"publica/fotos/" + secrets'
    aparte con 2 'sin tamaño máximo' 'el tamaño máximo: contestó 201' ', MAX_CONTENT_LENGTH=MAXIMO_POR_PEDIDO' ''
    aparte con 2 'un cupo de once' 'el cupo de 10 archivos: contestó 201' 'usado["archivos"] >= CUPO_ARCHIVOS' 'usado["archivos"] > CUPO_ARCHIVOS'
    aparte con 1 'sin cupo de bytes' 'el cupo de 5.000.000 de bytes: contestó 201' ' or usado["bytes"] + len(contenido) > CUPO_BYTES' ''
    aparte con 13 'guarda antes de mirar el tipo' 'contestó 415 y guardó algo igual' \
        '    tipo = tipo_permitido' $'    lugar("archivos/x").write_bytes(contenido)\n    tipo = tipo_permitido'
    aparte con 2 'devuelve a cualquiera' 'devolver solo a la cuenta dueña: a otra cuenta le contestó 200' \
        ' or reparacion_de(cuenta, fila["reparacion"]) is None' ''
    aparte con 4 'todo se descarga' 'tendría que verse, no descargarse' 'fila["tipo"] not in IMAGENES' 'True'
    aparte con 2 'el tipo declarado' 'una foto que dice ser otra cosa: volvió como text/html' \
        'archivo.filename, tipo, len' 'archivo.filename, archivo.mimetype, len'
    # Pruebas que no prueban: el verificador las tiene que ver.
    aparte sin test_permiso 'acepta un archivo para una reparación ajena'
    aparte sin test_texto 'acepta algo que no empieza como una foto ni un PDF' 2
    aparte sin test_puntos 'guarda con el nombre que llegó cuando trae «../»'
    aparte sin test_iguales 'guarda con el nombre que llegó cuando es un nombre común'
    aparte sin test_grande 'acepta un pedido de más de 2.000.000 de bytes'
    aparte sin test_cupo 'no mira el cupo'
    aparte sin test_ajena 'devuelve un archivo a otra cuenta'
    aparte sin test_tipo 'devuelve el tipo que dijo quien lo subió' 2
    aparte sin test_presupuesto 'muestra el PDF en lugar de descargarlo'
    aparte roto
    wait
    echo "== $variantes variantes del trabajo, buenas y malas"
    local n
    for n in $(seq "$variantes"); do
        cat "variante-$n/informe"
        cat "variante-$n/mal" >> mal 2>/dev/null || true
    done
    [[ ! -s mal ]] || falla "$(wc -l < mal) comprobaciones no dieron lo esperado"
    echo "== $2: bien"
}

if [[ -n ${PYTHON:-} ]]; then
    (practica "$PYTHON" propia)
else
    # A la vez: la versión más nueva de Flask 3.1, que es la que instala la clase, y la primera.
    entorno() {
        python3 -m venv "$tmp/entorno-$1"
        "$tmp/entorno-$1/bin/python" -m pip install --quiet --disable-pip-version-check --only-binary=:all: "$2"
        practica "$tmp/entorno-$1/bin/python" "$1"
    }
    (entorno nueva 'Flask==3.1.*') > "$tmp/nueva.txt" 2>&1 & uno=$!
    (entorno primera 'Flask==3.1.0') > "$tmp/primera.txt" 2>&1 & dos=$!
    dio=0
    wait "$uno" || dio=1
    wait "$dos" || dio=1
    cat "$tmp/nueva.txt" "$tmp/primera.txt"
    [[ $dio == 0 ]] || falla 'una de las dos corridas no terminó bien'
fi
echo '== todo bien'
