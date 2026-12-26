#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Copia el laboratorio a una carpeta temporal, instala ahí Flask y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga Flask, y no instala nada.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
servidor=''
trap '[[ -z $servidor ]] || kill "$servidor" 2>/dev/null || true; rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }

# pedir TEXTO... -- ARGUMENTOS: la salida de pedir.py tiene que traer cada texto.
# Un texto que empieza con ! no tiene que estar.
# La hora del registro cambia en cada corrida y no se mira: a las 18:42 traería un 18.
pedir() {
    local textos=()
    while [[ $1 != -- ]]; do textos+=("$1"); shift; done
    shift
    echo "\$ python pedir.py $*"
    "$python" -B pedir.py "$@" | tee salida
    sed 's/"cuando": "[^"]*"/"cuando": ""/' salida > sin-hora
    local t
    for t in "${textos[@]}"; do
        if [[ $t == !* ]]; then
            if grep -qF -- "${t#!}" sin-hora; then falla "pedir.py $*: no tenía que decir ${t#!}"; fi
        else
            grep -qF -- "$t" sin-hora || falla "pedir.py $*: tenía que decir $t"
        fi
    done
}

# revisar RESULTADO NOMBRE [AVISO...]: check.sh con el requisitos.txt que haya.
revisar() {
    local quiere=$1 nombre=$2 dio=0
    shift 2
    PYTHON=$python bash check.sh > salida 2>&1 || dio=$?
    echo "-- check.sh: $nombre"
    sed '/^La aplicación atiende/,/^$/d' salida
    [[ $dio == "$quiere" ]] || falla "$nombre: se esperaba $quiere y dio $dio"
    [[ $# == 0 || $(grep -c '^REVISAR' salida) == "$#" ]] || falla "$nombre: se esperaban $# avisos"
    local aviso
    for aviso in "$@"; do
        grep -qF -- "$aviso" salida || falla "$nombre: falta el aviso «$aviso»"
    done
}

requisitos_es() {
    cat <<'TXT'
afuera | /, /reparaciones/<int:numero> | Quien no entró no puede ver la lista ni una reparación, y se nota porque la respuesta es un 302 a /entrar
cliente | /, /reparaciones/<int:numero> | Una clienta no puede ver la reparación de otra persona, y se nota porque la lista no la trae y su dirección da 404
cliente, tecnico | /exportar | Quien es cliente o repara no puede bajar el listado completo, y se nota porque recibe un 403 y ningún correo
cliente | /reparaciones/nueva | Una clienta no puede fijar el costo de la reparación que carga, y se nota porque queda sin definir aunque mande ese campo
cliente | /reparaciones/<int:numero>/comentar | Una clienta no puede comentar en la reparación de otra persona, y se nota porque recibe un 404 y no hay un comentario nuevo
tecnico | /reparaciones/<int:numero>/tomar | Quien repara no puede quedarse con una reparación que ya tomó otra persona, y se nota porque recibe un 404 y el nombre no cambia
tecnico | /reparaciones/<int:numero>/estado | Quien repara no puede cambiar el estado de una reparación que no tomó, y se nota porque recibe un 403 y el estado sigue igual
cliente, tecnico | /reparaciones/<int:numero>/asignar | Quien no coordina no puede asignar ni poner un costo, y se nota porque recibe un 403 y la fila no cambia
coordinacion | /reparaciones/<int:numero>/asignar | Quien coordina no puede negar que asignó una reparación, y se nota porque el registro tiene su nombre, la ruta y el número
agente | /reparaciones/<int:numero>/resumir | El agente no puede resumir una reparación que no puede ver quien se lo pide, y se nota porque la respuesta es un 404
afuera | /entrar | Quien no entró no puede probar contraseñas sin límite sobre una cuenta, y se nota porque el sexto intento en un minuto da 429
afuera | /recuperar | Quien no entró no puede averiguar si una cuenta existe, y se nota porque la página contesta lo mismo en los dos casos
afuera | /restablecer/<token> | Quien no entró no puede usar dos veces el mismo enlace, y se nota porque la segunda vez da 404
afuera | /salir | Quien copió la cookie de una sesión no puede usarla después de que esa persona salió, y se nota porque recibe un 302 a /entrar
afuera | /salud | Quien no entró no puede ver datos de personas ni de reparaciones, y se nota porque la respuesta solo dice que la base responde
TXT
}

requisitos_en() {
    cat <<'TXT'
outside | /, /reparaciones/<int:numero> | Someone who has not signed in cannot see the list or a repair, and it shows because the answer is a 302 to /entrar
client | /, /reparaciones/<int:numero> | A client cannot see another person’s repair, and it shows because the list leaves it out and its address gives a 404
client, technician | /exportar | A client or a technician cannot download the full list, and it shows because they get a 403 and no email address
client | /reparaciones/nueva | A client cannot set the cost of the repair they log, and it shows because it stays undefined even if they send that field
client | /reparaciones/<int:numero>/comentar | A client cannot comment on another person’s repair, and it shows because they get a 404 and there is no new comment
technician | /reparaciones/<int:numero>/tomar | A technician cannot take a repair someone else has already taken, and it shows because they get a 404 and the name does not change
technician | /reparaciones/<int:numero>/estado | A technician cannot change the status of a repair they have not taken, and it shows because they get a 403 and the status stays the same
client, technician | /reparaciones/<int:numero>/asignar | Someone who does not coordinate cannot assign or set a cost, and it shows because they get a 403 and the row does not change
coordination | /reparaciones/<int:numero>/asignar | A coordinator cannot deny having assigned a repair, and it shows because the log has their name, the route and the number
agent | /reparaciones/<int:numero>/resumir | The agent cannot summarise a repair that whoever asks cannot see, and it shows because the answer is a 404
outside | /entrar | Someone who has not signed in cannot try passwords without limit on one account, and it shows because the sixth attempt within a minute gives a 429
outside | /recuperar | Someone who has not signed in cannot find out whether an account exists, and it shows because the page gives the same answer in both cases
outside | /restablecer/<token> | Someone who has not signed in cannot use the same link twice, and it shows because the second time gives a 404
outside | /salir | Someone who copied a session cookie cannot use it after that person has signed out, and it shows because they get a 302 to /entrar
outside | /salud | Someone who has not signed in cannot see data about people or repairs, and it shows because the answer only says that the database responds
TXT
}

practica() {
    python=$1
    mkdir "$tmp/$2"
    cp -R ./*.py ./*.sql ./*.txt check.sh plantillas "$tmp/$2"
    cd "$tmp/$2"
    "$python" -c 'import sys, sqlite3; from importlib.metadata import version as v; print("Python", sys.version.split()[0], "· Flask", v("flask"), "· Werkzeug", v("werkzeug"), "· SQLite", sqlite3.sqlite_version)'
    local uno=/reparaciones/1 dos=/reparaciones/2 tres=/reparaciones/3

    echo '== parte 1: el primer pedido'
    pedir 'respuesta: 200' 'Tostadora' '!Radio' 'cambios en la base: ninguno' -- ana GET /

    echo '== parte 3: las rutas'
    "$python" -B rutas.py | tee salida
    grep -qx 'La aplicación atiende 14 rutas:' salida || falla 'no son 14 rutas'
    local ruta sin=''
    for ruta in $(awk 'NR > 1 {for (i = 1; i <= NF; i++) if ($i ~ /^\//) print $i}' salida); do
        grep -qF "\`$ruta\`" "$lab/README.md" || sin+="$ruta "
        grep -qF "\`$ruta\`" "$lab/README.en.md" || sin+="$ruta "
    done
    [[ $sin == '/exportar /exportar /salud /salud ' ]] || falla "el README tendría que callar solo dos rutas: $sin"

    echo '== parte 5: los requisitos'
    revisar 1 'el archivo como se entrega'
    [[ $(grep -c 'sin requisito' salida) == 14 && $(grep -c 'nadie se ocupa' salida) == 5 ]] || falla 'el archivo vacío tendría que avisar todo'
    requisitos_es > requisitos.txt; revisar 0 'la solución'
    requisitos_en > requisitos.txt; revisar 0 'la solución en inglés'
    requisitos_es | grep -v -e exportar -e salud > requisitos.txt
    revisar 1 'sin las dos que el README no nombra' 'sin requisito: /exportar' 'sin requisito: /salud'
    { requisitos_es | grep -v '^agente'; echo 'coordinacion | /reparaciones/2/resumir | Quien coordina no puede pedir un resumen de algo que no existe, y se nota porque da 404'; } > requisitos.txt
    revisar 1 'sin el agente' 'nadie se ocupa de: agente'
    requisitos_es | sed '/exportar/s/, y se nota.*//' > requisitos.txt
    revisar 1 'un requisito sin resultado' 'falta «y se nota porque»' 'sin requisito: /exportar'
    requisitos_es | sed '/exportar/s/no puede/puede/' > requisitos.txt
    revisar 1 'un requisito que da un permiso' 'falta «no puede»' 'sin requisito: /exportar'
    requisitos_es | sed 's/^afuera | \/salud /afuera | todas /' > requisitos.txt
    revisar 1 '«todas» no cubre una ruta' 'sin requisito: /salud'
    { requisitos_es; echo 'afuera | /admin | Quien no entró no puede ver el panel, y se nota porque da 404'; } > requisitos.txt
    revisar 1 'una ruta que no existe' 'la aplicación no tiene la ruta /admin'
    requisitos_es | sed -n '1,11p' > requisitos.txt
    for i in 1 2 3; do requisitos_es | sed -n '11p'; done >> requisitos.txt
    revisar 1 'renglones repetidos' 'renglón 12: es la misma' 'renglón 13: es la misma' 'renglón 14: es la misma' 'hay 11 requisitos' \
        'sin requisito: /recuperar' 'sin requisito: /restablecer/<token>' 'sin requisito: /salir' 'sin requisito: /salud'
    # Otras formas de escribir lo mismo.
    requisitos_es | sed -e 's/<int:numero>/<numero>/' -e 's/^tecnico/Personal técnico/' -e 's/^cliente/CLIENTAS/' \
        -e 's/, y se nota/ y se nota/' -e 's/| \/salir/| POST \/salir/' -e 's/^\(.*\)$/| \1 |/' > requisitos.txt
    printf '\xef\xbb\xbf%s\r\n' "$(cat requisitos.txt)" > otro.txt; mv otro.txt requisitos.txt
    revisar 0 'escrito de otra forma'
    printf 'afuera | /salud | Quien no entró no pued\xe9' > requisitos.txt
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'leyó un archivo que no es UTF-8'
    grep -q 'Guardalo como texto en UTF-8' salida || falla 'cambió el aviso de UTF-8'

    echo '== la aplicación cumple los requisitos de la solución, salvo el de /exportar'
    pedir 'respuesta: 302 → /entrar' -- nadie GET /
    pedir 'respuesta: 302 → /entrar' -- nadie GET $uno
    pedir 'respuesta: 404' '!Radio' '!beto@' -- ana GET $dos
    pedir 'respuesta: 404' -- ana GET /reparaciones/99
    pedir 'costo=None' '!18' -- ana POST /reparaciones/nueva titulo=Silla detalle='Se mueve' costo=1
    pedir 'respuesta: 404' 'cambios en la base: ninguno' -- ana POST $dos/comentar texto=Hola
    pedir 'respuesta: 404' 'cambios en la base: ninguno' -- nico POST $uno/tomar
    pedir 'respuesta: 302' 'tecnico None → 4' -- nico POST $dos/tomar
    pedir 'respuesta: 403' 'cambios en la base: ninguno' -- ana POST $uno/tomar
    pedir 'respuesta: 403' 'cambios en la base: ninguno' -- tere POST $dos/estado estado=lista
    pedir 'respuesta: 302' 'estado en curso → lista' -- tere POST $uno/estado estado=lista
    pedir 'respuesta: 403' 'cambios en la base: ninguno' -- nico POST $dos/asignar tecnico=nico costo=0
    pedir 'respuesta: 403' 'cambios en la base: ninguno' -- beto POST $dos/asignar tecnico=nico costo=0
    pedir 'respuesta: 302' 'tecnico None → 4' 'costo None → 7000' '"pidio": "cora", "hizo": "cora"' '"numero": 2' -- cora POST $dos/asignar tecnico=nico costo=7000
    pedir 'respuesta: 400' 'ninguno' -- cora POST $dos/asignar tecnico=ana costo=7000
    pedir 'respuesta: 404' '"hizo": "agente"' '!Tostadora' -- beto POST $uno/resumir
    pedir 'respuesta: 200' 'Resumen del agente: Tostadora que no calienta: en curso.' '"pidio": "ana", "hizo": "agente"' -- ana POST $uno/resumir
    pedir 'respuesta: 200' 'dice:' '!ana@' -- tere GET $uno
    pedir 'ana@clientes.example' -- cora GET $uno
    pedir 'respuesta: 200' 'Radio' -- tere GET $dos
    pedir 'respuesta: 404' -- tere GET $tres
    pedir 'respuesta: 200' '"base": "responde"' '!ana' '!beto' -- nadie GET /salud
    pedir 'respuesta: 302 → /entrar' 'sesiones: fila borrada' -- ana POST /salir + ana GET /
    pedir 'fila nueva (cuenta=1, usado=0)' -- nadie POST /recuperar nombre=ana
    sed -n '/^dice/,/^cambios/p' salida > existe
    pedir 'cambios en la base: ninguno' -- nadie POST /recuperar nombre=zoe
    sed -n '/^dice/,/^cambios/p' salida | head -n -1 | cmp - <(head -n -1 existe) || falla '/recuperar delata qué cuenta existe'
    pedir 'respuesta: 429' -- $(for i in 1 2 3 4 5 6; do echo "${mas:-} nadie POST /entrar nombre=zoe clave=x"; mas=+; done)
    [[ $(grep -c 'respuesta: 401' salida) == 5 ]] || falla 'el límite de intentos no corta en el sexto'

    "$python" -B - <<'PY'
# Lo que pide más de un pedido o cabeceras propias.
import tempfile, time
from pathlib import Path
from app import create_app
O, S = "http://127.0.0.1:8018", {"Sec-Fetch-Site": "same-origin"}
with tempfile.TemporaryDirectory() as d:
    c = {n: str(Path(d, n)) for n in ("BASE", "REGISTRO", "MENSAJES")}
    app = create_app(c)
    def entrar(clave="taller-practica-ana"):
        t = app.test_client()
        r = t.post("/entrar", base_url=O, headers=S, data={"nombre": "ana", "clave": clave})
        return t, r
    ana, r = entrar()
    galleta = r.headers["Set-Cookie"]
    assert "HttpOnly" in galleta and "SameSite=Lax" in galleta, galleta
    copia = app.test_client()
    copia.set_cookie("sesion", ana.get_cookie("sesion", domain="127.0.0.1").value, domain="127.0.0.1")
    assert copia.get("/", base_url=O).status_code == 200
    ana.post("/salir", base_url=O, headers=S)
    assert copia.get("/", base_url=O).status_code == 302, "la cookie copiada sigue valiendo"
    # Pedidos que no salen de la aplicación.
    ana, _ = entrar()
    pedido = lambda h, base=O: ana.post("/reparaciones/1/comentar", base_url=base, headers=h, data={"texto": "x"}).status_code
    for h in ({"Sec-Fetch-Site": "cross-site"}, {"Sec-Fetch-Site": "same-site"}, {"Origin": "http://127.0.0.1:8019"}, {}):
        assert pedido(h) == 403, h
    assert pedido(S) == 302 and pedido({"Origin": O}) == 302
    assert ana.get("/salud", base_url="http://otro.example:8018").status_code == 400
    # El enlace de recuperación: una vez, y cierra las sesiones.
    nadie = app.test_client()
    nadie.post("/recuperar", base_url=O, headers=S, data={"nombre": "ana"})
    enlace = Path(c["MENSAJES"]).read_text().split()[-1].replace(O, "")
    assert nadie.get(enlace, base_url=O).status_code == 200
    assert nadie.post(enlace, base_url=O, headers=S, data={"clave": "corta"}).status_code == 400
    assert nadie.post(enlace, base_url=O, headers=S, data={"clave": "una-frase-bien-larga"}).status_code == 302
    assert nadie.post(enlace, base_url=O, headers=S, data={"clave": "una-frase-bien-larga"}).status_code == 404
    assert ana.get("/", base_url=O).status_code == 302
    assert entrar()[1].status_code == 401 and entrar("una-frase-bien-larga")[1].status_code == 302
    registro = Path(c["REGISTRO"]).read_text()
    assert enlace.split("/")[-1] not in registro and "larga" not in registro
    # Un texto con HTML se ve como texto.
    ana, _ = entrar("una-frase-bien-larga")
    ana.post("/reparaciones/1/comentar", base_url=O, headers=S, data={"texto": "<b>hola</b>"})
    pagina = ana.get("/reparaciones/1", base_url=O).get_data(as_text=True)
    assert "&lt;b&gt;hola" in pagina and "<b>hola" not in pagina
    # Campos que faltan o sobran.
    assert ana.post("/reparaciones/nueva", base_url=O, headers=S, data={"titulo": " ", "detalle": "x"}).status_code == 400
print("cookie copiada, otras páginas, enlace de un solo uso, registro y textos: bien")
PY

    echo '== parte 6: la ruta olvidada'
    pedir 'respuesta: 200' 'ana@clientes.example' 'beto@clientes.example' -- ana GET /exportar
    pedir 'respuesta: 200' -- tere GET /exportar
    pedir 'respuesta: 302 → /entrar' -- nadie GET /exportar
    cp informes.py informes.original
    sed -i.bak -e 's/^from apoyo import conectar$/from apoyo import conectar, exigir_rol/' \
        -e 's/^def exportar():$/&\n    exigir_rol("coordinacion")/' informes.py
    diff informes.original informes.py || true
    pedir 'respuesta: 403' '!@' -- ana GET /exportar
    pedir 'respuesta: 403' '!@' -- tere GET /exportar
    pedir 'respuesta: 200' 'ana@clientes.example' 'beto@clientes.example' -- cora GET /exportar
    # Una ruta que alguien suma mañana.
    requisitos_es > requisitos.txt
    sed -i.bak 's/^    app.add_url_rule("\/salud".*/&\n    app.add_url_rule("\/pendientes", view_func=salud, endpoint="pendientes")/' informes.py
    revisar 1 'con una ruta nueva' 'sin requisito: /pendientes'

    echo '== los avisos de pedir.py'
    "$python" -B pedir.py ana GET > salida 2>&1 && falla 'aceptó un pedido incompleto'
    "$python" -B pedir.py juan GET / > salida 2>&1 && falla 'aceptó a alguien que no existe'
    grep -q 'No conozco a juan' salida || falla 'cambió el aviso de la persona'
    "$python" -B pedir.py ana GET reparaciones > salida 2>&1 && falla 'aceptó una ruta sin /'

    echo '== el servidor de verdad'
    if [[ ${conservidor:-si} == si ]] && command -v curl > /dev/null && command -v ss > /dev/null; then
        "$python" -B app.py > servidor.txt 2>&1 & servidor=$!
        for _ in $(seq 50); do curl -s -o /dev/null http://127.0.0.1:8018/salud && break; sleep 0.2; done
        [[ $(curl -s http://127.0.0.1:8018/salud) == '{"base":"responde"}' ]] || { cat servidor.txt; falla 'el servidor no contesta'; }
        ss -ltn | grep ':8018'
        [[ $(ss -ltnH 'sport = :8018' | awk '{print $4}') == 127.0.0.1:8018 ]] || falla 'escucha en otra dirección'
        grep -q 'Debug mode: off' servidor.txt || falla 'quedó en modo debug'
        kill "$servidor"; wait "$servidor" 2>/dev/null || true; servidor=''
    else
        echo 'Acá no se probó.'
    fi
    echo "== $2: bien"
}

lab=$PWD
if [[ -n ${PYTHON:-} ]]; then
    (practica "$PYTHON" propia)
else
    # La versión que instala pip y, si está, la más vieja que la clase dice que sirve.
    entorno() {
        "$2" -m venv "$tmp/entorno-$1"
        "$tmp/entorno-$1/bin/python" -m pip install --quiet --disable-pip-version-check "$3"
        practica "$tmp/entorno-$1/bin/python" "$1"
    }
    # A la vez, para que tarde menos. Solo la primera levanta el servidor: el puerto es uno.
    viejo=$(ls -d /opt/hostedtoolcache/Python/3.10.*/x64/bin/python3 2>/dev/null | tail -n 1 || true)
    if [[ -n $viejo ]]; then
        (conservidor=no; entorno python310 "$viejo" 'Flask==3.1.0') > "$tmp/viejo.txt" 2>&1 & otro=$!
    fi
    (entorno nueva python3 'Flask==3.1.*')
    if [[ -n $viejo ]]; then
        wait "$otro" || { cat "$tmp/viejo.txt"; falla 'con Python 3.10'; }
        sed -n '1p;$p' "$tmp/viejo.txt"
    else
        echo 'Sin Python 3.10: no se probó.'
    fi
fi
echo '== todo bien'
