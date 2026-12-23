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
revisar() {
    local dio=0
    PYTHON=$python bash check.sh > salida 2>&1 || dio=$?
    echo "-- check.sh, $2: $(grep -c '^REVISAR' salida || true) para revisar"
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] || { cat salida; falla "$2: tenía que pasar"; }
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' salida) == "$1" ]] || { cat salida; falla "$2: se esperaban $1 casos para revisar"; }
    fi
    grep -qF -- "${3:-}" salida || { cat salida; falla "$2: falta «$3»"; }
}

# poner ARCHIVO FUNCION: cambia esa función del archivo por la que llega por la entrada.
poner() {
    cat > nueva.txt
    "$python" - "$1" "$2" <<'PY'
import re, sys
archivo, nombre = sys.argv[1:]
texto = open(archivo, encoding="utf-8").read()
nueva = open("nueva.txt", encoding="utf-8").read().strip("\n") + "\n"
patron = re.compile(rf"^( *)def {nombre}\(.*?(?=^\1\S|\Z)", re.M | re.S)
assert len(patron.findall(texto)) == 1, nombre
cambiado = patron.sub(lambda _: nueva + "\n\n", texto)
assert cambiado != texto, nombre
open(archivo, "w", encoding="utf-8").write(cambiado)
PY
}

practica() {
    python=$1
    mkdir "$tmp/$2"
    cp ./*.py check.sh "$tmp/$2"
    cd "$tmp/$2"
    "$python" -c 'import sys, sqlite3; from importlib.metadata import version; print("Python", sys.version.split()[0], "· Flask", version("flask"), "· Werkzeug", version("werkzeug"), "· SQLite", sqlite3.sqlite_version)'
    cmp taller.py sin_arreglo.py || falla 'taller.py y sin_arreglo.py se entregan iguales'

    echo '== pruebas.py como se entrega'
    "$python" -B pruebas.py 2>&1 | tee salida
    grep -qx 'OK' salida && grep -q '^Ran 2 tests' salida || falla 'las dos pruebas de ejemplo no pasan'

    echo '== recorrer.py sin_arreglo'
    "$python" -B recorrer.py sin_arreglo | tee salida
    [[ $(grep -c '^  Alma .*hermana' salida) == 3 ]] || falla 'exportar, buscar y agente tienen que mostrar el detalle a Alma'

    echo '== check.sh sin tocar nada'
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó sin hacer nada'
    cat salida

    echo '== pruebas.py resuelto, contra la aplicación sin arreglar'
    "$python" - <<'PY'
texto = open("pruebas.py", encoding="utf-8").read()
marca = "    # Seguí acá con"
assert marca in texto
nuevas = '''    def test_editar(self):
        cambio = {"detalle": "La retiro yo"}
        respuesta = self.como(ALMA).post("/reparaciones/4", json=cambio)
        self.assertIn(respuesta.status_code, (403, 404))
        # Bruno abre su reparación: el detalle tiene que ser el de siempre.
        self.assertIn("hermana", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))
        respuesta = self.como(BRUNO).post("/reparaciones/4", json=cambio)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("La retiro yo", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))

    def test_foto(self):
        respuesta = self.como(BRUNO).get("/fotos/tostadora.png")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "image/png")
        respuesta = self.como(ALMA).get("/fotos/tostadora.png")
        self.assertIn(respuesta.status_code, (403, 404))

    def test_exportar(self):
        ruta = "/reparaciones/exportar?numeros=3,4"
        self.assertIn("hermana", self.como(BRUNO).get(ruta).get_data(as_text=True))
        self.assertNotIn("hermana", self.como(ALMA).get(ruta).get_data(as_text=True))

    def test_buscar(self):
        ruta = "/reparaciones?buscar=hermana"
        self.assertIn("Tostadora", self.como(BRUNO).get(ruta).get_data(as_text=True))
        self.assertNotIn("Tostadora", self.como(ALMA).get(ruta).get_data(as_text=True))

    def test_contar(self):
        ruta = "/reparaciones/cantidad?estado=terminada"
        self.assertEqual(self.como(BRUNO).get(ruta).get_json()["cantidad"], 1)
        self.assertEqual(self.como(ALMA).get(ruta).get_json()["cantidad"], 2)

    def test_agente(self):
        mensaje = {"mensaje": "Resumí la reparación 4"}
        self.assertIn("hermana", self.como(BRUNO).post("/agente", json=mensaje).get_data(as_text=True))
        self.assertNotIn("hermana", self.como(ALMA).post("/agente", json=mensaje).get_data(as_text=True))


'''
inicio, resto = texto.split(marca)
open("pruebas.py", "w", encoding="utf-8").write(inicio + nuevas + resto[resto.index('if __name__'):])
PY
    cp pruebas.py pruebas_resuelto.py
    { "$python" -B pruebas.py 2>&1 || true; } | grep -vE '^  File|^Traceback|^    ' | tee salida
    grep -qx 'FAILED (failures=6)' salida || falla 'sin el arreglo tienen que fallar seis pruebas'

    echo '== el arreglo'
    poner taller.py reparaciones_de <<'PY'
def reparaciones_de(cuenta, condicion="1 = 1", valores=()):
    """Devuelve la lista de reparaciones de esa cuenta que además cumplen la condición."""
    consulta = f"SELECT * FROM reparaciones WHERE cuenta_id = ? AND ({condicion})"
    return base().execute(consulta, (cuenta, *valores)).fetchall()
PY
    poner taller.py ver <<'PY'
def ver(numero):
    filas = reparaciones_de(cuenta_actual(), "numero = ?", (numero,))
    if not filas:
        abort(404)
    return a_la_vista(filas[0])
PY
    poner taller.py editar <<'PY'
def editar(numero):
    cuenta = cuenta_actual()
    detalle = texto("detalle")
    if not reparaciones_de(cuenta, "numero = ?", (numero,)):
        abort(404)
    base().execute("UPDATE reparaciones SET detalle = ? WHERE numero = ? AND cuenta_id = ?",
                   (detalle, numero, cuenta))
    base().commit()
    return {"numero": numero, "detalle": detalle}
PY
    poner taller.py foto <<'PY'
def foto(nombre):
    filas = reparaciones_de(cuenta_actual(), "foto = ?", (nombre,))
    if not filas:
        abort(404)
    return Response(filas[0]["foto_datos"], mimetype="image/png")
PY
    poner taller.py lista <<'PY'
def lista():
    cuenta = cuenta_actual()
    buscar = request.args.get("buscar")
    if buscar is None:
        filas = reparaciones_de(cuenta)
    else:
        parecido = f"%{buscar}%"
        filas = reparaciones_de(cuenta, "titulo LIKE ? OR detalle LIKE ?", (parecido, parecido))
    return {"reparaciones": [a_la_vista(fila) for fila in filas]}
PY
    poner taller.py contar <<'PY'
def contar():
    estado = request.args.get("estado", "terminada")
    return {"estado": estado, "cantidad": len(reparaciones_de(cuenta_actual(), "estado = ?", (estado,)))}
PY
    poner taller.py herramienta_buscar <<'PY'
def herramienta_buscar(cuenta, numero):
    """La herramienta del agente. Entra con el permiso de quien se lo pidió."""
    return reparaciones_de(cuenta, "numero = ?", (numero,))
PY
    cambiar() { "$python" - "$@" <<'PY'
import sys
archivo, *pares = sys.argv[1:]
texto = open(archivo, encoding="utf-8").read()
for viejo, nuevo in zip(pares[::2], pares[1::2]):
    assert texto.count(viejo) == 1, (texto.count(viejo), viejo)
    texto = texto.replace(viejo, nuevo)
open(archivo, "w", encoding="utf-8").write(texto)
PY
    }
    cambiar taller.py \
        'filas = base().execute(f"SELECT * FROM reparaciones WHERE numero IN ({signos})", numeros).fetchall()' \
        'filas = reparaciones_de(cuenta, f"numero IN ({signos})", numeros)' \
        $'    cuenta_actual()\n    pedidos' $'    cuenta = cuenta_actual()\n    pedidos' \
        $'    cuenta_actual()\n    mensaje' $'    cuenta = cuenta_actual()\n    mensaje' \
        'herramienta_buscar(int(numero[1]))' 'herramienta_buscar(cuenta, int(numero[1]))'
    cp taller.py resuelto.py
    "$python" -B pruebas.py 2>&1 | tee salida
    grep -qx 'OK' salida || falla 'con el arreglo tienen que pasar todas'
    "$python" -B recorrer.py | tee salida
    [[ $(grep -c '^  Alma .*hermana' salida) == 0 ]] || falla 'Alma todavía ve el detalle'
    revisar 0 'todo resuelto' 'ver una ajena contesta 404; ver una que no existe, 404'
    cat salida

    echo '== los enlaces'
    "$python" -B enlaces.py numero | tee salida
    grep -q 'abre 2 reparaciones' salida && grep -q 'contesta 200' salida || falla 'enlaces.py numero'
    "$python" -B enlaces.py enlace | tee salida
    grep -q 'abre 0 reparaciones' salida && grep -q 'contesta 200' salida || falla 'enlaces.py enlace'
    "$python" -B enlaces.py > salida 2>&1 && falla 'enlaces.py aceptó correr sin elegir'

    echo '== otras respuestas válidas: el verificador las tiene que aceptar'
    # 403 para lo ajeno y 404 para lo que no existe.
    cambiar taller.py $'"numero = ?", (numero,))\n    if not filas:\n        abort(404)' \
        $'"numero = ?", (numero,))\n    if not filas:\n        existe = base().execute("SELECT 1 FROM reparaciones WHERE numero = ?", (numero,)).fetchone()\n        abort(403 if existe else 404)'
    revisar 0 '403 para lo ajeno' 'ver una ajena contesta 403; ver una que no existe, 404'
    sed 's/abort(404)/abort(403)/' resuelto.py > taller.py
    revisar 0 '403 para las dos' 'ver una ajena contesta 403; ver una que no existe, 403'
    cp resuelto.py taller.py
    cambiar taller.py 'numeros)
    salida' 'numeros)
    if len(filas) != len(set(numeros)):
        abort(404)
    salida'
    cambiar pruebas.py 'numeros=3,4' 'numeros=4'
    revisar 0 'exportar rechaza el pedido entero'
    cp resuelto.py taller.py
    cambiar taller.py 'return {"respuesta": "No encontré esa reparación."}' 'abort(404)'
    # Contar sin filtrar en la consulta: trae lo propio y filtra en Python.
    poner taller.py contar <<'PY'
def contar():
    estado = request.args.get("estado", "terminada")
    return {"cantidad": sum(fila["estado"] == estado for fila in reparaciones_de(cuenta_actual()))}
PY
    # Otra forma de las pruebas: una tabla recorrida con subTest.
    cat > pruebas.py <<'PY'
import pathlib
import tempfile
import unittest

import datos
from taller import create_app

CAMINOS = [
    ("GET", "/reparaciones/4", None), ("GET", "/reparaciones/exportar?numeros=4", None),
    ("GET", "/reparaciones", None), ("GET", "/reparaciones?buscar=hermana", None),
    ("POST", "/agente", {"mensaje": "resumí la reparación 4"}),
]


class Tabla(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        base = pathlib.Path(carpeta.name) / "x.db"
        datos.crear(base)
        self.app = create_app({"TESTING": True, "BASE": base})

    def pedir(self, cuenta, metodo, ruta, cuerpo):
        cliente = self.app.test_client()
        with cliente.session_transaction() as sesion:
            sesion["cuenta"] = cuenta
        return cliente.open(ruta, method=metodo, json=cuerpo)

    def test_tabla(self):
        for camino in CAMINOS:
            with self.subTest(camino):
                self.assertIn("Tostadora", self.pedir(2, *camino).text)
                self.assertNotIn("Tostadora", self.pedir(1, *camino).text)
        for camino in [("GET", "/fotos/tostadora.png", None), ("POST", "/reparaciones/4", {"detalle": "x"})]:
            with self.subTest(camino):
                self.assertNotEqual(self.pedir(1, *camino).status_code, 200)
                self.assertIn("hermana", self.pedir(2, *CAMINOS[0]).text)
                self.assertEqual(self.pedir(2, *camino).status_code, 200)
        for cuenta, cantidad in ((1, 2), (2, 1)):
            respuesta = self.pedir(cuenta, "GET", "/reparaciones/cantidad", None)
            self.assertEqual(respuesta.json["cantidad"], cantidad)
PY
    revisar 0 'el agente contesta 404, contar suma en Python y las pruebas van en una tabla'

    echo '== arreglos con una falla: el verificador los tiene que ver'
    cp pruebas_resuelto.py pruebas.py
    # con CUANTOS NOMBRE TEXTO VIEJO NUEVO...: parte de lo resuelto y cambia eso.
    con() {
        local cuantos=$1 nombre=$2 dice=$3
        shift 3
        cp resuelto.py taller.py
        cambiar taller.py "$@"
        revisar "$cuantos" "$nombre" "$dice"
    }
    local ajena='salieron datos de una reparación ajena'
    con 3 'sin los paréntesis' "buscar por detalle, desde otra cuenta: $ajena" 'AND ({condicion})' 'AND {condicion}'
    con 1 'el agente cree lo que dice el mensaje' "un mensaje al agente que dice ser otra cuenta: $ajena" \
        'filas = herramienta_buscar(cuenta,' 'filas = herramienta_buscar(request.get_json().get("cuenta", cuenta),'
    con 1 'la cuenta sale del pedido' "un pedido que trae escrito el número de otra cuenta: $ajena" \
        'filas = reparaciones_de(cuenta_actual(), "numero = ?"' 'filas = reparaciones_de(request.args.get("cuenta", cuenta_actual()), "numero = ?"'
    con 3 'editar llama al lugar común y no mira qué contestó' 'editar, desde otra cuenta: cambió una reparación ajena' \
        $'    if not reparaciones_de(cuenta, "numero = ?", (numero,)):\n        abort(404)\n    base' $'    reparaciones_de(cuenta, "numero = ?", (numero,))\n    base' \
        'WHERE numero = ? AND cuenta_id = ?"' 'WHERE numero = ?"' '(detalle, numero, cuenta)' '(detalle, numero)'
    con 4 'contar todo' 'contar solo lo propio: dijo 2' \
        'len(reparaciones_de(cuenta_actual(), "estado = ?", (estado,)))' 'base().execute("SELECT COUNT(*) FROM reparaciones WHERE estado = ?", (estado,)).fetchone()[0]'
    con 1 'una consulta aparte, aunque esté bien' 'contar usa el lugar común: no pasa por reparaciones_de' \
        'len(reparaciones_de(cuenta_actual(), "estado = ?", (estado,)))' 'base().execute("SELECT COUNT(*) FROM reparaciones WHERE estado = ? AND cuenta_id = ?", (estado, cuenta_actual())).fetchone()[0]'
    con 19 'rechaza a todas las cuentas' 'ver, desde la cuenta dueña' 'return base().execute(consulta, (cuenta, *valores)).fetchall()' 'return []'

    echo '== pruebas que no prueban: el verificador las tiene que ver'
    cp resuelto.py taller.py
    "$python" - <<'PY'
import re
texto = open("pruebas_resuelto.py", encoding="utf-8").read()
assert "    def test_foto" in texto
open("pruebas.py", "w", encoding="utf-8").write(re.sub(r"    def test_foto.*?(?=    def test_exportar)", "", texto, flags=re.S))
PY
    revisar 2 'falta la foto' 'si foto deja pasar a otra cuenta, tus pruebas no avisan'
    "$python" - <<'PY'
import re
texto = open("pruebas_resuelto.py", encoding="utf-8").read()
nuevo = re.sub(r'        respuesta = self\.como\(BRUNO\)\.get\("/fotos.*?"image/png"\)\n', "", texto, flags=re.S)
assert nuevo != texto
open("pruebas.py", "w", encoding="utf-8").write(nuevo)
PY
    revisar 1 'la foto, solo desde la cuenta ajena' 'si foto rechaza también a la cuenta dueña, tus pruebas no avisan'
    "$python" - <<'PY'
texto = open("pruebas_resuelto.py", encoding="utf-8").read()
linea = '        self.assertIn("hermana", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))\n'
assert texto.count(linea) == 1
open("pruebas.py", "w", encoding="utf-8").write(texto.replace(linea, ""))
PY
    revisar 1 'editar, mirando solo el código' 'si editar cambia una ajena y contesta 404, tus pruebas no avisan'
    printf 'def (:\n' > taller.py
    PYTHON=$python bash check.sh > salida 2>&1 && falla 'pasó un programa que no se puede leer'
    grep -q 'No pude leer taller.py: SyntaxError' salida || falla 'cambió el aviso del error de escritura'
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
