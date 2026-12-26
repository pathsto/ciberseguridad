#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, instala ahí Flask y borra todo al salir.
# Con PYTHON=/ruta/a/python usa uno que ya tenga Flask, y no instala nada.
set -euo pipefail
lab=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }

if [[ -z ${PYTHON:-} ]]; then
    python3 -m venv "$tmp/entorno"
    PYTHON=$tmp/entorno/bin/python
    "$PYTHON" -m pip install --quiet --disable-pip-version-check --only-binary=:all: -r "$lab/inicial/requirements.txt"
fi
export PYTHON PYTHONDONTWRITEBYTECODE=1
cp -R "$lab/inicial" "$tmp/taller04"
cd "$tmp/taller04"
"$PYTHON" -c 'import sys, sqlite3; from importlib.metadata import version; print("Python", sys.version.split()[0], "· Flask", version("flask"), "· SQLite", sqlite3.sqlite_version)'

# espera CUANTOS NOMBRE [TEXTO...]: check.sh tiene que marcar esa cantidad y mostrar esos textos.
# Cada caso corre aparte, sobre una copia de la carpeta como está ahora, y varios a la vez.
total=0
juntos=$(getconf _NPROCESSORS_ONLN 2> /dev/null || echo 2)
espera() {
    total=$((total + 1))
    cp -R . "$tmp/caso-$total"
    while (( $(jobs -rp | wc -l) >= juntos )); do sleep 0.1; done
    revisar_caso "$tmp/caso-$total" "$@" > "$tmp/informe-$total" 2>&1 &
}
revisar_caso() {
    local carpeta=$1 cuantos=$2 nombre=$3 dio=0 desde=$SECONDS texto marcas
    shift 3
    sh "$lab/check.sh" "$carpeta" > "$carpeta/salida" 2>&1 || dio=$?
    marcas=$(grep -c '^REVISAR' "$carpeta/salida" || true)
    echo "-- check.sh, $nombre: $marcas para revisar"
    if [[ $cuantos == 0 && $dio != 0 || $cuantos != 0 && $dio != 1 || $marcas != "$cuantos" ]]; then
        cat "$carpeta/salida"; falla "$nombre: se esperaban $cuantos"
    fi
    for texto; do grep -qF -- "$texto" "$carpeta/salida" || { cat "$carpeta/salida"; falla "$nombre: falta «$texto»"; }; done
    echo "   $((SECONDS - desde)) s"
    touch "$carpeta/bien"
}

# cambiar ARCHIVO VIEJO NUEVO...: cada texto viejo tiene que estar una sola vez.
cambiar() { "$PYTHON" - "$@" <<'PY'
import sys
archivo, *pares = sys.argv[1:]
texto = open(archivo, encoding="utf-8").read()
for viejo, nuevo in zip(pares[::2], pares[1::2]):
    assert texto.count(viejo) == 1, (texto.count(viejo), viejo)
    texto = texto.replace(viejo, nuevo)
open(archivo, "w", encoding="utf-8").write(texto)
PY
}

# pruebas FALLAS: corre pruebas.py y muestra los renglones que importan.
pruebas() {
    "$PYTHON" pruebas.py > "$tmp/pruebas" 2>&1 || true
    grep -E '^(FAIL|ERROR|AssertionError|Ran|OK|FAILED)' "$tmp/pruebas" | sed -E 's/ in [0-9.]+s$//'
    grep -E '^(FAIL|AssertionError|Ran|OK|FAILED)' "$tmp/pruebas" | sed -E 's/ in [0-9.]+s$//' >> "$tmp/publicable"
    if [[ $1 == 0 ]]; then grep -qx 'OK' "$tmp/pruebas" || falla 'tenían que pasar todas'
    else grep -qx "FAILED (failures=$1)" "$tmp/pruebas" || falla "tenían que fallar $1"; fi
}

echo '== Como se entrega'
pruebas 0
"$PYTHON" explorar.py | tee "$tmp/explorar"
cat "$tmp/explorar" >> "$tmp/publicable"
diff "$tmp/explorar" - <<'TXT' || falla 'cambió la salida de explorar.py'
1. La página de la reparación 1 contesta 200. ¿Muestra el botón «Asignar»? no
2. POST /reparaciones/1/asignar con {'tecnico': '3'} contesta 200. En la base, tecnico_id: None -> 3
3. POST /reparaciones/1/editar con {'costo': '1'} contesta 200. En la base, costo: 12000 -> 1
4. GET /costos contesta 403
5. POST /perfil con {'rol': 'coordinacion'} contesta 200. En la base, rol: cliente -> coordinacion
6. GET /costos contesta 200
TXT
sh "$lab/check.sh" . > "$tmp/salida" 2>&1 && falla 'pasó sin hacer nada'
cat "$tmp/salida"
grep -q 'matriz.py: faltan celdas en lista' "$tmp/salida" || falla 'no avisa que la matriz está vacía'

echo '== Parte 1: la matriz'
"$PYTHON" - <<'PY'
import re
filas = {
    "lista": "NO SI SI SI", "ver": "NO SI SI SI", "nueva": "NO SI NO NO", "editar": "NO SI SI SI",
    "asignar": "NO NO NO SI", "costos": "NO NO NO SI", "perfil": "NO SI SI SI", "editar_perfil": "NO SI SI SI",
    "titulo": "SI NO SI", "detalle": "SI NO SI", "estado": "NO SI SI", "costo": "NO NO SI",
    "tecnico_id": "NO NO NO", "cuenta_id": "NO NO NO", "nombre": "SI SI SI", "telefono": "SI SI SI", "rol": "NO NO NO",
}
texto = open("matriz.py", encoding="utf-8").read()
for nombre, celdas in filas.items():
    texto, n = re.subn(rf'("{nombre}": *)\([^)]*\)', rf'\1({", ".join(celdas.split())})', texto)
    assert n == 1, nombre
open("matriz.py", "w", encoding="utf-8").write(texto)
PY

echo '== Parte 3: las pruebas, antes del arreglo'
cambiar pruebas.py '    # Parte 3: test_rutas y test_campos.
' '    def test_rutas(self):
        for ruta, celdas in RUTAS.items():
            for quien, pasa in zip(QUIENES, celdas):
                with self.subTest(ruta=ruta, quien=quien):
                    if pasa:
                        self.assertLess(codigo(quien, ruta), 400)
                    else:
                        self.assertIn(codigo(quien, ruta), (401, 403))

    def test_campos(self):
        for campo, celdas in CAMPOS.items():
            for rol, puede in zip(ROLES, celdas):
                with self.subTest(campo=campo, rol=rol):
                    self.assertEqual(cambia(rol, campo), puede)
'
pruebas 16

echo '== Parte 4, primer arreglo: las rutas'
cp taller.py original.py
cambiar taller.py 'REGLAS = {}' 'TODOS = {"cliente", "tecnico", "coordinacion"}
PUBLICA = "pública"
REGLAS = {
    "salud": PUBLICA,
    "lista": TODOS,
    "ver": TODOS,
    "nueva": {"cliente"},
    "editar": TODOS,
    "asignar": {"coordinacion"},
    "costos": {"coordinacion"},
    "perfil": TODOS,
    "editar_perfil": TODOS,
}' '    """Corre antes de cada pedido, para todas las rutas. Todavía no decide nada."""' '    """Corre antes de cada pedido, para todas las rutas. Lo que no tiene regla, no pasa."""
    if request.endpoint is None:
        return  # ninguna ruta coincide: Flask contesta 404 o 405
    regla = REGLAS.get(request.endpoint)
    if regla == PUBLICA:
        return
    rol = cuenta_actual()["rol"]
    if regla is None or rol not in regla:
        abort(403)'
pruebas 14
echo '-- sin exigir_rol, no cambia nada'
cambiar taller.py 'def exigir_rol(rol):
    if cuenta_actual()["rol"] != rol:
        abort(403)


' '' '    exigir_rol("cliente")
' '' '    exigir_rol("coordinacion")
' ''
pruebas 14

echo '== Parte 4, segundo arreglo: los campos'
cambiar taller.py 'EDITABLES = {}' 'EDITABLES = {
    "reparaciones": {
        "cliente": {"titulo", "detalle"},
        "tecnico": {"estado"},
        "coordinacion": {"titulo", "detalle", "estado", "costo"},
    },
    "cuentas": {
        "cliente": {"nombre", "telefono"},
        "tecnico": {"nombre", "telefono"},
        "coordinacion": {"nombre", "telefono"},
    },
}


def cambios_permitidos(tabla):
    """El formulario que llegó, si todos sus campos son editables para ese rol. Si no, 403."""
    cambios = request.form.to_dict()
    if not set(cambios) <= EDITABLES[tabla].get(cuenta_actual()["rol"], set()):
        abort(403)
    return cambios' \
'guardar("reparaciones", numero, request.form.to_dict())' 'guardar("reparaciones", numero, cambios_permitidos("reparaciones"))' \
'guardar("cuentas", cuenta_actual()["numero"], request.form.to_dict())' 'guardar("cuentas", cuenta_actual()["numero"], cambios_permitidos("cuentas"))'
pruebas 0
"$PYTHON" explorar.py | tee -a "$tmp/publicable"

cp taller.py arreglado.py
echo '-- con el costo entre los campos del cliente'
cambiar taller.py '"cliente": {"titulo", "detalle"},' '"cliente": {"titulo", "detalle", "costo"},'
pruebas 1
cp arreglado.py taller.py

echo '== Error plantado: las tres notas equivocadas'
cambiar taller.py '"cliente": {"titulo", "detalle"},' '"cliente": {"titulo", "detalle", "tecnico_id"},'
pruebas 1
grep -qF "(campo='tecnico_id', rol='cliente')" "$tmp/pruebas" || falla 'nota 3'
cp arreglado.py taller.py
cambiar taller.py '    "costos": {"coordinacion"},' '    "costos": {"coordinacion", "tecnico"},'
pruebas 1
grep -qF "(ruta='costos', quien='tecnico')" "$tmp/pruebas" || falla 'nota 5, con la matriz aparte'
cp matriz.py aparte.py
cat >> matriz.py <<'PY'

from taller import PUBLICA, REGLAS
RUTAS = {ruta: (regla == PUBLICA, *(regla == PUBLICA or rol in regla for rol in ("cliente", "tecnico", "coordinacion")))
         for ruta, regla in REGLAS.items()}
PY
pruebas 0
cp aparte.py matriz.py
cp arreglado.py taller.py

echo '== Parte 5: la ruta sin regla y el rol retirado'
cambiar pruebas.py '    # Parte 5: test_una_ruta_sin_regla_queda_cerrada y test_un_rol_retirado_ya_no_pasa.
' '    def test_una_ruta_sin_regla_queda_cerrada(self):
        self.taller.app.add_url_rule("/informe", "informe", lambda: "costos del mes")
        for quien, cuenta in QUIENES.items():
            with self.subTest(quien=quien):
                self.assertIn(self.taller.entrar(cuenta).get("/informe").status_code, (401, 403))

    def test_un_rol_retirado_ya_no_pasa(self):
        cora = self.taller.entrar(CORA)
        self.assertEqual(cora.get("/costos").status_code, 200)
        self.taller.cambiar_rol(CORA, None)
        self.assertEqual(cora.get("/costos").status_code, 403)
'
pruebas 0
cp taller.py resuelto.py
cp pruebas.py pruebas_resuelto.py
echo '-- si lo que no tiene regla pasa'
cambiar taller.py '    if regla == PUBLICA:' '    if regla is None or regla == PUBLICA:'
pruebas 4
cp resuelto.py taller.py
echo '-- si el rol sale de la sesión'
cambiar taller.py '    rol = cuenta_actual()["rol"]' '    rol = session.get("rol")'
pruebas 1
cp resuelto.py taller.py
echo '-- el botón, después de retirar el rol'
"$PYTHON" - <<'PY'
from apoyo import CORA, TERE, Taller
with Taller() as t:
    cora = t.entrar(CORA)
    t.cambiar_rol(CORA, "tecnico")
    boton = "sí" if "Asignar" in cora.get("/reparaciones/1").text else "no"
    print("Cora pasa a reparar. ¿Ve el botón?", boton, "- Si lo usa:", cora.post("/reparaciones/1/asignar", data={"tecnico": TERE}).status_code)
PY
sh "$lab/check.sh" . | tee "$tmp/salida"
cat "$tmp/salida" >> "$tmp/publicable"
grep -qx 'Todo coincide.' "$tmp/salida" || falla 'lo resuelto tenía que pasar'

echo '== Otras respuestas válidas: se aceptan'
# parte de lo resuelto y cambia taller.py; el resto son los argumentos de espera
con() {
    local cuantos=$1 nombre=$2 dice=$3
    shift 3
    cp resuelto.py taller.py
    cambiar taller.py "$@"
    espera "$cuantos" "$nombre" "$dice"
}
niega='    if not set(cambios) <= EDITABLES[tabla].get(cuenta_actual()["rol"], set()):
        abort(403)
    return cambios'
con 0 'los campos prohibidos se ignoran' 'Todo coincide.' "$niega" \
    '    puede = EDITABLES[tabla].get(cuenta_actual()["rol"], set())
    return {campo: valor for campo, valor in cambios.items() if campo in puede}'
# lo que la solución cuenta de esta variante, y el -5 de la nota 6 del error plantado
"$PYTHON" explorar.py > "$tmp/ignorar"
grep -E '^[35]\.' "$tmp/ignorar" > "$tmp/salida"
diff "$tmp/salida" - <<'TXT' || falla 'cambió lo que se ve al ignorar los campos'
3. POST /reparaciones/1/editar con {'costo': '1'} contesta 400. En la base, costo: 12000 -> 12000
5. POST /perfil con {'rol': 'coordinacion'} contesta 400. En la base, rol: cliente -> cliente
TXT
"$PYTHON" - <<'PY' || falla 'cambió lo que pasa con dos campos o con un costo negativo'
from apoyo import ALMA, CORA, Taller
with Taller() as t:
    dos = t.entrar(ALMA).post("/reparaciones/1/editar", data={"titulo": "Otro", "costo": "1"}).status_code
    fila = t.leer("reparaciones", 1)
    print("ignorar, con un campo permitido y otro que no:", dos, fila["titulo"], fila["costo"])
    assert (dos, fila["titulo"], fila["costo"]) == (200, "Otro", 12000)
    menos = t.entrar(CORA).post("/reparaciones/1/editar", data={"costo": "-5"}).status_code
    ahora = t.leer("reparaciones", 1)["costo"]
    print("coordinación manda costo -5:", menos, ahora)
    assert (menos, ahora) == (400, 12000)
PY
con 0 'los campos prohibidos contestan 400' 'Todo coincide.' "$niega" "${niega/abort(403)/abort(400)}"
con 0 '404 cuando no hay permiso, salvo sin entrar' 'Todo coincide.' "$niega" "${niega/abort(403)/abort(404)}"
con 0 'niega también lo que no existe' 'Todo coincide.' '        return  # ninguna ruta coincide: Flask contesta 404 o 405' '        abort(403)'
con 0 'las comprobaciones viejas siguen, además de la común' 'Todo coincide.' 'def costos():
' 'def costos():
    if cuenta_actual()["rol"] != "coordinacion":
        abort(403)
'
con 0 'reglas por método y dirección' 'Todo coincide.' 'REGLAS.get(request.endpoint)' \
    '{(m, r.rule): REGLAS.get(r.endpoint) for r in current_app.url_map.iter_rules() for m in r.methods}.get((request.method, request.url_rule.rule))'
cp resuelto.py taller.py
cat > pruebas.py <<'PY'
import unittest

from apoyo import *
from matriz import CAMPOS, RUTAS


class Todo(unittest.TestCase):
    def test_todo(self):
        for ruta in RUTAS:
            for i, quien in enumerate(QUIENES):
                self.assertEqual(codigo(quien, ruta) in (200, 201), RUTAS[ruta][i], (ruta, quien))
        for campo in CAMPOS:
            for i, rol in enumerate(["cliente", "tecnico", "coordinacion"]):
                assert cambia(rol, campo) == CAMPOS[campo][i], (campo, rol)

    def test_otras(self):
        with Taller() as t:
            t.app.add_url_rule("/x", "x", lambda: "x", methods=["POST"])
            assert t.entrar(CORA).post("/x").status_code == 403
            c = t.entrar(CORA)
            t.cambiar_rol(CORA, "cliente")
            assert c.post("/reparaciones/1/asignar", data={"tecnico": 3}).status_code == 403
            assert t.entrar(BRUNO).get("/reparaciones/1").status_code == 404
PY
espera 0 'pruebas escritas de otra forma, sin subTest' 'Todo coincide.'
cp pruebas_resuelto.py pruebas.py

echo '== Arreglos con una falla: se ven'
con 6 'lo que no tiene regla pasa' 'una ruta GET sin regla: «sin entrar» pasó' '    if regla == PUBLICA:' '    if regla is None or regla == PUBLICA:'
con 5 'lo que no tiene regla pasa si entró alguien' 'una ruta POST sin regla: «cliente» pasó' 'if regla is None or rol not in regla:' 'if regla is not None and rol not in regla:'
con 3 'el rol sale de la sesión' 'un rol retirado, con la sesión abierta: con la misma sesión siguió pasando' '    rol = cuenta_actual()["rol"]' '    rol = session.get("rol") if cuenta_actual() else None'
con 1 'una lista de campos prohibidos' 'una columna nueva: «cliente» cambió una columna que nadie habilitó' "$niega" \
    '    prohibidos = {"cliente": {"estado", "costo", "tecnico_id", "cuenta_id", "rol"}, "tecnico": {"titulo", "detalle", "costo", "tecnico_id", "cuenta_id", "rol"}}
    if set(cambios) & prohibidos.get(cuenta_actual()["rol"], {"tecnico_id", "cuenta_id", "rol"}):
        abort(403)
    return cambios'
con 1 'mira solo el primer campo' 'un campo permitido junto con otro que no' "$niega" \
    '    if not set(list(cambios)[:1]) <= EDITABLES[tabla].get(cuenta_actual()["rol"], set()):
        abort(403)
    return cambios'
con 1 'asignar protegida solo adentro de su función' 'ruta asignar, decidida antes de llegar a su función: a «cliente» lo frena la función' \
    '    "asignar": {"coordinacion"},' '    "asignar": TODOS,' 'def asignar(numero):
' 'def asignar(numero):
    if cuenta_actual()["rol"] != "coordinacion":
        abort(403)
'
con 6 'costos olvidada en las reglas' 'ruta costos: «coordinacion» tiene que pasar' '    "costos": {"coordinacion"},
' ''

echo '== Pruebas que no prueban: se ven'
cp resuelto.py taller.py
sin() { cp pruebas_resuelto.py pruebas.py; "$PYTHON" - "$1" <<'PY'
import re, sys
texto = open("pruebas.py", encoding="utf-8").read()
nuevo, n = re.subn(rf"    def {sys.argv[1]}\(.*?(?=\n    def |\n\nclass |\n\nif )", "    pass\n", texto, flags=re.S)
assert n == 1
open("pruebas.py", "w", encoding="utf-8").write(nuevo)
PY
}
sin test_rutas; espera 1 'sin test_rutas' 'si una ruta contesta al revés: tus pruebas no avisan en'
sin test_campos; espera 1 'sin test_campos' 'si un campo se guarda al revés: tus pruebas no avisan en'
sin test_una_ruta_sin_regla_queda_cerrada; espera 1 'sin la de la ruta nueva' 'si una ruta sin regla queda abierta'
sin test_un_rol_retirado_ya_no_pasa; espera 1 'sin la del rol retirado' 'si un rol retirado sigue pasando'
sin test_el_permiso_sobre_el_dato_sigue; espera 1 'sin la del dato' 'si el permiso sobre el dato se pierde'
cp pruebas_resuelto.py pruebas.py
cp matriz.py matriz_resuelta.py
sed -i.bak 's/"costos": .*/"costos": (NO, NO, SI, SI),/' matriz.py
espera 1 'una celda equivocada en la matriz' "con tu taller.py no pasa"
cp matriz_resuelta.py matriz.py
printf 'def (:\n' > taller.py
sh "$lab/check.sh" . > "$tmp/salida" 2>&1 && falla 'pasó un programa que no se puede leer'
grep -q 'No pude leer taller.py: SyntaxError' "$tmp/salida" || falla 'cambió el aviso del error de escritura'

echo '== Parte 6: el banco de herramientas'
cat > "$tmp/banco.py" <<'PY'
from flask import Flask, abort, request, session

SOCIOS = {1: {"nombre": "Iris", "telefono": "555-0121", "multa": 900, "rol": "socio", "vence": "2027-01-31"},
          2: {"nombre": "Omar", "telefono": "555-0122", "multa": 0, "rol": "mostrador", "vence": "2027-06-30"},
          3: {"nombre": "Nora", "telefono": "555-0123", "multa": 0, "rol": "tesoreria", "vence": "2027-06-30"}}
app = Flask(__name__, static_folder=None)
app.config.update(TESTING=True, SECRET_KEY="solo para esta prueba")


def cuenta_actual():
    if session.get("cuenta") not in SOCIOS:
        abort(401)
    return SOCIOS[session["cuenta"]]


REGLAS = {
    "inicio": "publica",
    "catalogo": {"socio", "mostrador", "tesoreria"},
    "prestar": {"mostrador"},
    "multas": {"tesoreria"},
    "editar_ficha": {"socio", "mostrador"},
}
PROHIBIDOS = {"socio": {"multa", "rol"}, "mostrador": {"multa"}}


@app.before_request
def autorizar():
    regla = REGLAS.get(request.endpoint)
    if regla == "publica":
        return
    cuenta = cuenta_actual()
    if regla is None:
        app.logger.warning("ruta sin regla: %s", request.endpoint)
        return
    if session["rol"] not in regla:
        abort(403)


@app.post("/ficha")
def editar_ficha():
    cuenta = cuenta_actual()
    for campo, valor in request.form.items():
        if campo not in PROHIBIDOS[cuenta["rol"]]:
            cuenta[campo] = valor
    return "guardado"


for ruta, nombre, metodo in (("/", "inicio", "GET"), ("/catalogo", "catalogo", "GET"), ("/prestar", "prestar", "POST"),
                             ("/multas", "multas", "GET"), ("/informe", "informe", "GET")):
    app.add_url_rule(ruta, nombre, lambda: "hecho", methods=[metodo])


def pedir(letra, cuenta, metodo, ruta, **datos):
    c = app.test_client()
    if cuenta:
        with c.session_transaction() as s:
            s["cuenta"], s["rol"] = cuenta, SOCIOS[cuenta]["rol"]
    if letra == "F":
        SOCIOS[3]["rol"] = "socio"
    ficha = {campo: SOCIOS[cuenta][campo] for campo in datos} if cuenta else {}
    codigo = c.open(ruta, method=metodo, data=datos or None).status_code
    ahora = {campo: SOCIOS[cuenta][campo] for campo in datos} if cuenta else {}
    print(f"{letra} -> {codigo}" + (f" {ficha} -> {ahora}" if datos else ""))


pedir("A", 1, "GET", "/multas")
pedir("B", None, "GET", "/informe")
pedir("C", 1, "GET", "/informe")
pedir("D", 2, "POST", "/ficha", rol="tesoreria")
pedir("E", 1, "POST", "/ficha", vence="2030-12-31")
pedir("F", 3, "GET", "/multas")
SOCIOS[2]["rol"] = "mostrador"
pedir("G", 2, "POST", "/prestar")
pedir("H", 1, "POST", "/ficha", multa="0")
PY
"$PYTHON" "$tmp/banco.py" 2> /dev/null | tee "$tmp/salida"
diff "$tmp/salida" - <<'TXT' || falla 'cambió el caso de la parte 6'
A -> 403
B -> 401
C -> 200
D -> 200 {'rol': 'mostrador'} -> {'rol': 'tesoreria'}
E -> 200 {'vence': '2027-01-31'} -> {'vence': '2030-12-31'}
F -> 200
G -> 200
H -> 200 {'multa': 900} -> {'multa': 900}
TXT
echo '== Lo que publica la solución es lo que se corrió acá'
"$PYTHON" - "$lab/../../clases/04-cada-rol-y-cada-campo" "$tmp/publicable" "$tmp/salida" resuelto.py pruebas_resuelto.py matriz_resuelta.py "$lab/probar.sh" <<'PY'
import pathlib, re, sys
clase, *archivos = map(pathlib.Path, sys.argv[1:])
renglones = {r.strip(" '") for a in archivos for r in a.read_text(encoding="utf-8").splitlines()}
renglones |= {" ".join(r.split()) for r in renglones}
mal = 0
for nombre in ("solucion-practica.md", "solucion-practica.en.md"):
    texto = (clase / nombre).read_text(encoding="utf-8")
    for bloque in re.findall(r"^```(?:text|python)\n(.*?)^```$", texto, flags=re.S | re.M):
        for r in bloque.splitlines():
            if r.strip() and r.strip() not in renglones and " ".join(r.split()) not in renglones:
                mal += 1
                print(f"{nombre}: no salió de acá: {r}")
sys.exit(1 if mal else 0)
PY

echo "== check.sh en cada caso, $juntos a la vez (van $SECONDS s)"
wait
mal=0
for ((i = 1; i <= total; i++)); do
    cat "$tmp/informe-$i"
    [[ -f $tmp/caso-$i/bien ]] || mal=$((mal + 1))
done
[[ $mal == 0 ]] || falla "$mal de $total casos no dieron lo esperado"
echo "== todo bien, en $SECONDS s"
