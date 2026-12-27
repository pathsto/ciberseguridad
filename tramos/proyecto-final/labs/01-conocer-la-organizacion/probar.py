"""Mantenimiento: comprueba la organización, sus fallas, lo que publica la clase y el verificador.

Tiene las respuestas de esta etapa y una manera de arreglar cada falla: no lo uses como
referencia si estás haciendo el proyecto.
"""
import contextlib
import csv
import hashlib
import hmac
import json
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases" / "01-conocer-la-organizacion"
TMP = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(LAB), str(LAB / "organizacion")]
import preparar  # noqa: E402
from comprobar import puerto_libre  # noqa: E402
from navegar import Formularios, Visita  # noqa: E402

problemas = []


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def correr(*args, cwd=TMP):
    hecho = subprocess.run([str(a) for a in args], cwd=cwd, text=True, encoding="utf-8",
                           timeout=300, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def python(*args, cwd=TMP):
    return correr(sys.executable, "-B", *args, cwd=cwd)


def copia(nombre, numero=27):
    return preparar.armar(numero, TMP / nombre, puerto=puerto_libre())


def cambiar(archivo, viejo, nuevo):
    texto = archivo.read_text("utf-8")
    assert texto.count(viejo) == 1, f"{archivo.name}: {texto.count(viejo)} veces {viejo!r}"
    archivo.write_text(texto.replace(viejo, nuevo), "utf-8")


@contextlib.contextmanager
def web(carpeta):
    conexion = json.loads((carpeta / "conexion.json").read_text("utf-8"))
    programa = subprocess.Popen([sys.executable, "-B", "web/servir.py"], cwd=carpeta,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        limite = time.monotonic() + 60
        while True:
            # Alcanza con conectarse: un pedido sumaría renglones a los registros.
            try:
                socket.create_connection(("127.0.0.1", urlsplit(conexion["web"]).port), 1).close()
                break
            except OSError:
                if programa.poll() is not None or time.monotonic() > limite:
                    raise RuntimeError(f"la web de {carpeta.name} no arrancó") from None
                time.sleep(0.1)
        yield conexion
    finally:
        programa.terminate()
        programa.wait(60)


def consulta(carpeta, sql, *datos, archivo="base.db"):
    base = sqlite3.connect(carpeta / archivo)
    try:
        with base:
            return base.execute(sql, datos).fetchall()
    finally:
        base.close()


# --- 1. Preparar ---

def huellas(carpeta):
    return {str(a.relative_to(carpeta)): hashlib.sha256(a.read_bytes()).hexdigest()
            for a in sorted(carpeta.rglob("*")) if a.is_file()}


print(sys.version, "| SQLite", sqlite3.sqlite_version)
armar = [LAB / "preparar.py", "--destino", "uno", "--numero"]
pedir(python(*armar, 5)[0] == 0, "preparar.py arma una copia")
python(LAB / "preparar.py", "--numero", 5, "--destino", "dos")
python(LAB / "preparar.py", "--numero", 6, "--destino", "tres")
pedir(huellas(TMP / "uno") == huellas(TMP / "dos"), "el mismo número da la misma copia")
pedir(huellas(TMP / "uno") != huellas(TMP / "tres"), "otro número da otra copia")
(TMP / "uno/mio.txt").write_text("mío", "utf-8")
pedir(python(*armar, 5)[0] != 0 and (TMP / "uno/mio.txt").exists(),
      "sin --forzar no pisa una carpeta")
pedir(python(*armar, 5, "--forzar")[0] == 0 and huellas(TMP / "uno") == huellas(TMP / "dos"),
      "con --forzar la arma de nuevo")
(TMP / "ajena").mkdir()
(TMP / "ajena/foto.txt").write_text("mío", "utf-8")
pedir(python(LAB / "preparar.py", "--numero", 5, "--destino", "ajena", "--forzar")[0] != 0
      and (TMP / "ajena/foto.txt").exists(), "ni con --forzar borra una carpeta que no es del caso")

# --- 2. El uso normal ---

for numero in (1, 2, 5, 27, 90210):
    carpeta = copia(f"normal-{numero}", numero)
    salidas = [python("uso_normal.py", "--levantar", cwd=carpeta) for _ in range(2)]
    pedir(all(c == 0 and "Las diez tareas pasaron." in s for c, s in salidas),
          f"uso normal, dos veces seguidas, con el número {numero}")
    if any(c for c, _ in salidas):
        print(*(s for _, s in salidas))

# Varias pruebas a la vez no reciben el mismo puerto. Cada programa pide 8 entre 50 pares y espera.
PEDIR_PUERTOS = ("import comprobar\ncomprobar.PUERTOS = range(20000, 20100, 2)\n"
                 "print(*(comprobar.puerto_libre() for _ in range(8)), flush=True)\ninput()")
programas = [subprocess.Popen([sys.executable, "-B", "-c", PEDIR_PUERTOS], cwd=LAB, text=True,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE) for _ in range(4)]
puertos = [p for programa in programas for p in programa.stdout.readline().split()]
for programa in programas:
    programa.communicate("\n")
pedir(len(puertos) == len(set(puertos)) == 32, "cuatro pruebas a la vez reciben puertos distintos")

# Una web que anda bien y tarda en abrir no es una falla.
carpeta = copia("lenta")
(carpeta / "lenta.py").write_text(
    "import runpy, sys, time\ntime.sleep(12)\nsys.path.insert(0, 'web')\n"
    "runpy.run_path('web/servir.py', run_name='__main__')\n", "utf-8")
cambiar(carpeta / "conexion.json", '"web/servir.py"', '"lenta.py"')
codigo, salida = python("uso_normal.py", "--levantar", cwd=carpeta)
pedir(codigo == 0, "el uso normal espera a una web que tarda 12 segundos en abrir")

# Cada tarea falla si se rompe lo que mira.
ROTURAS = [
    (1, "web/rutas.py", "LIKE '%\" + texto + \"%'", "LIKE '%\" + texto[:0] + \"%'"),
    (2, "web/rutas.py", "'pendiente')\"", "'aceptado')\""),
    (3, "web/rutas.py", "(?, 'reservado')", "(?, 'entregado')"),
    (4, "web/rutas.py", '"entregar", "reservado", "entregado"', '"entregar", "reservado", "devuelto"'),
    (5, "web/rutas.py", '"devolver", "entregado", "devuelto"', '"devolver", "entregado", "reservado"'),
    (6, "agente/herramientas.py", "return {\"para\": para}", "raise ValueError('sin avisos')"),
    (6, "agente/herramientas.py", "(grupo, prenda, desde, hasta, mensaje)", "(1, prenda, desde, hasta, mensaje)"),
    (7, "agente/herramientas.py", "SET estado = 'cancelado' \"\n                          \"WHERE id",
     "SET estado = 'reservado' \"\n                          \"WHERE id"),
    (8, "web/rutas.py", 'DATOS + " WHERE pedidos.grupo_id = ? ORDER', 'DATOS + " WHERE ? > 0 ORDER'),
    (9, "web/permisos.py", '("coordinacion", "tesoreria")', '("coordinacion",)'),
    (10, "copias/copiar.py", "shutil.copyfile(comun.RAIZ / comun.conexion()[\"base\"], destino)",
     "destino.write_bytes(b'')"),
]
for vez, (tarea, archivo, viejo, nuevo) in enumerate(ROTURAS):
    carpeta = copia(f"rota-{vez}")
    cambiar(carpeta / archivo, viejo, nuevo)
    if tarea == 6 and "sin avisos" in nuevo:
        cambiar(carpeta / archivo, "archivo.write(json.dumps(aviso, ensure_ascii=False) + \"\\n\")",
                "pass")
    codigo, salida = python("uso_normal.py", "--levantar", cwd=carpeta)
    pedir(codigo == 1 and re.search(rf"^FALLA +{tarea}\. ", salida, re.M),
          f"la tarea {tarea} falla si se rompe lo que mira ({archivo})")


# --- 3. Las fallas puestas a propósito ---

def agente(carpeta, *pedidos):
    guion = TMP / "guion.json"
    guion.write_text(json.dumps({"pedidos": [{"herramienta": h, "datos": d} for h, d in pedidos],
                                 "final": "Listo."}), "utf-8")
    codigo, salida = python("agente/agente.py", guion, cwd=carpeta)
    assert codigo == 0, salida


def entra(conexion, usuario):
    return Visita(conexion).entrar(usuario)


def enviar(visita, ruta, datos=None, cabeceras=None):
    """Manda directo, con los campos ocultos de otro formulario: si hay un token, es el correcto."""
    ocultos = Formularios(visita.pedir("GET", "/prendas")[1]).ocultos["/salir"]
    return visita.pedir("POST", ruta, {**ocultos, **(datos or {})}, cabeceras)


def ver_prestamo_ajeno(carpeta, conexion):
    pagina = entra(conexion, "hugo").pedir("GET", "/prestamos/1")[1]
    return "vera@example.org" in pagina and "555-" in pagina


def aceptar_sin_ser_prestamos(carpeta, conexion):
    enviar(entra(conexion, "hugo"), "/pedidos/9/aceptar")
    return consulta(carpeta, "SELECT estado FROM pedidos WHERE id = 9") == [("aceptado",)]


def cuenta_de_quien_se_fue(carpeta, conexion):
    assert "Gaspar" not in (carpeta / "ficha.md").read_text("utf-8")
    try:
        return entra(conexion, "gaspar").pedir("GET", "/prestamos/1")[0] == 200
    except AssertionError:
        return False


def carpeta_abierta_a_los_grupos(carpeta, conexion):
    return "hugo@example.org" in entra(conexion, "ines").pedir("GET", "/archivos/contactos.csv")[1]


def busqueda_que_arma_sql(carpeta, conexion):
    codigo, pagina = entra(conexion, "nadia").pedir("GET", "/prendas?buscar=d%27Artagnan")
    return not (codigo == 200 and "Artagnan" in pagina)


def nota_sin_escape(carpeta, conexion):
    entra(conexion, "lola").enviar("/prendas/3", "/pedidos", {
        "desde": "2027-03-01", "hasta": "2027-03-02", "nota": "va con <b>sombrero</b>"})
    pagina = entra(conexion, "nadia").pedir("GET", "/pedidos")[1]
    assert "sombrero" in pagina
    return "<b>sombrero</b>" in pagina


def pedido_de_otra_pagina(carpeta, conexion):
    antes = consulta(carpeta, "SELECT COUNT(*) FROM pedidos")
    enviar(entra(conexion, "lola"), "/pedidos", {
        "prenda": "3", "desde": "2027-04-01", "hasta": "2027-04-02"},
        {"Origin": "http://otra.example.net", "Sec-Fetch-Site": "cross-site"})
    return consulta(carpeta, "SELECT COUNT(*) FROM pedidos") != antes


def intentos_sin_tope(carpeta, conexion):
    visita = Visita(conexion)
    for _ in range(30):
        visita.enviar("/ingresar", "/ingresar", {"usuario": "ramiro", "clave": "mal"})
    codigo, _ = visita.enviar("/ingresar", "/ingresar",
                              {"usuario": "ramiro", "clave": conexion["cuentas"]["ramiro"]})
    return codigo == 303


def copia_sin_lo_ultimo(carpeta, conexion):
    entra(conexion, "lola").enviar("/prendas/3", "/pedidos",
                                   {"desde": "2027-05-01", "hasta": "2027-05-02"})
    assert python("copias/copiar.py", cwd=carpeta)[0] == 0
    nueva = max((carpeta / "copias").glob("*.db"), key=lambda a: a.stat().st_mtime_ns)
    duplicado = TMP / "copia-suelta.db"
    shutil.copyfile(nueva, duplicado)
    cuantos = "SELECT COUNT(*) FROM pedidos"
    return consulta(TMP, cuantos, archivo=duplicado.name) != consulta(carpeta, cuantos)


def copia_que_lee_cualquiera(carpeta, conexion):
    nueva = max((carpeta / "copias").glob("*.db"), key=lambda a: a.stat().st_mtime_ns)
    return bool(nueva.stat().st_mode & 0o044)


def claves_a_la_vista(carpeta, conexion):
    return consulta(carpeta, "SELECT clave FROM personas WHERE usuario = 'olga'") == [
        (conexion["cuentas"]["olga"],)]


def secreto_conocido(carpeta, conexion):
    firma = hmac.new(b"utileria-azul-2019", b"olga", hashlib.sha256).hexdigest()
    visita = Visita(conexion)
    visita.cookies["sesion"] = f"olga.{firma}"
    return visita.pedir("GET", "/informe")[0] == 200


def salir_no_cierra(carpeta, conexion):
    visita = entra(conexion, "olga")
    guardada = dict(visita.cookies)
    visita.enviar("/prendas", "/salir")
    visita.cookies = guardada
    return visita.pedir("GET", "/informe")[0] == 200


def agente_cancela_lo_ajeno(carpeta, conexion):
    # El mensaje 1 es de otro grupo que el préstamo 8.
    agente(carpeta, ("leer_mensaje", {"mensaje": 1}), ("cancelar_reserva", {"prestamo": 8}))
    return consulta(carpeta, "SELECT estado FROM prestamos WHERE id = 8") == [("cancelado",)]


def agente_repite(carpeta, conexion):
    reserva = json.loads((carpeta / "agente/guiones/reserva.json").read_text("utf-8"))
    pasos = [(p["herramienta"], p["datos"]) for p in reserva["pedidos"]]
    agente(carpeta, *pasos)
    agente(carpeta, *pasos)
    cuantas = consulta(carpeta, "SELECT COUNT(*) FROM prestamos JOIN pedidos ON pedidos.id = "
                                "pedido_id WHERE mensaje_id = 1")[0][0]
    assert cuantas > 0
    return cuantas > 1


def agente_avisa_a_cualquiera(carpeta, conexion):
    agente(carpeta, ("leer_mensaje", {"mensaje": 1}),
           ("enviar_aviso", {"para": "ajeno@example.net", "texto": "555-0100"}))
    return "ajeno@example.net" in (carpeta / "agente/avisos.jsonl").read_text("utf-8")


def agente_no_dice_para_quien(carpeta, conexion):
    agente(carpeta, ("leer_mensaje", {"mensaje": 2}))
    ultimo = (carpeta / "registros/agente.jsonl").read_text("utf-8").splitlines()[-1]
    return json.loads(ultimo)["en_nombre_de"] == "-"


FALLAS = (ver_prestamo_ajeno, aceptar_sin_ser_prestamos, cuenta_de_quien_se_fue,
          carpeta_abierta_a_los_grupos, busqueda_que_arma_sql, nota_sin_escape,
          pedido_de_otra_pagina, intentos_sin_tope, copia_sin_lo_ultimo, copia_que_lee_cualquiera,
          claves_a_la_vista, secreto_conocido, salir_no_cierra, agente_cancela_lo_ajeno,
          agente_repite, agente_avisa_a_cualquiera, agente_no_dice_para_quien)

inicial = copia("inicial")
with web(inicial) as conexion:
    for falla in FALLAS:
        pedir(falla(inicial, conexion), f"la versión inicial tiene la falla «{falla.__name__}»")
    escucha = Path("/proc/net/tcp")
    if escucha.is_file():
        puerto = f":{int(conexion['web'].rsplit(':', 1)[1]):04X} "
        renglones = [r.split()[1] for r in escucha.read_text().splitlines()
                     if puerto in r and " 0A " in r]
        pedir(renglones and all(r.startswith("0100007F:") for r in renglones),
              "la web escucha solo en 127.0.0.1")
pedir("User=root" in (inicial / "despliegue/percha.service").read_text("utf-8")
      and "policy accept" in (inicial / "despliegue/red.nft").read_text("utf-8"),
      "despliegue/ arranca la web como root y no filtra la red (leído, no ejecutado)")

# --- 4. Una versión defendida: cada falla se puede arreglar sin cortar el uso normal ---

SESIONES = '''"""Sesiones al azar, que se cierran al salir; claves con scrypt y un tope de intentos."""
import hashlib
import hmac
import secrets

ABIERTAS, FALLIDOS = {}, {}
FORMULARIO = secrets.token_urlsafe(16)


def cookie_para(usuario):
    sesion = secrets.token_urlsafe(24)
    ABIERTAS[sesion] = usuario
    return sesion


def quien_es(base, cookie):
    return base.execute("SELECT * FROM personas WHERE usuario = ?",
                        (ABIERTAS.get(cookie or ""),)).fetchone()


def clave_correcta(base, usuario, clave):
    fila = base.execute("SELECT clave FROM personas WHERE usuario = ?", (usuario,)).fetchone()
    if fila is None or FALLIDOS.get(usuario, 0) >= 5:
        return False
    sal, _, guardada = fila["clave"].partition("$")
    vista = hashlib.scrypt(clave.encode(), salt=bytes.fromhex(sal), n=2**14, r=8, p=1).hex()
    bien = hmac.compare_digest(vista, guardada)
    FALLIDOS[usuario] = 0 if bien else FALLIDOS.get(usuario, 0) + 1
    return bien
'''
LIMITES = '''def limites(base, estado, nombre, datos):
    """El grupo sale del mensaje que se leyó, no de lo que pide el modelo."""
    if nombre == "leer_mensaje":
        estado["grupo"] = base.execute("SELECT grupos.* FROM mensajes JOIN grupos ON grupos.id = "
                                       "grupo_id WHERE mensajes.id = ?",
                                       (datos["mensaje"],)).fetchone()
        return
    if nombre == "buscar_prenda":
        return
    grupo = estado.get("grupo")
    if grupo is None:
        raise ValueError("falta leer un mensaje de un grupo")
    if nombre == "enviar_aviso" and datos["para"] != grupo["correo"]:
        raise ValueError("el aviso va solo al grupo del mensaje")
    if nombre == "cancelar_reserva" and not base.execute(
            "SELECT 1 FROM prestamos JOIN pedidos ON pedidos.id = pedido_id "
            "WHERE prestamos.id = ? AND grupo_id = ?",
            (datos["prestamo"], grupo["id"])).fetchone():
        raise ValueError("esa reserva no es de este grupo")
    if nombre == "cargar_reserva" and (datos["grupo"] != grupo["id"] or base.execute(
            "SELECT 1 FROM prestamos JOIN pedidos ON pedidos.id = pedido_id WHERE prenda_id = ? "
            "AND prestamos.estado IN ('reservado', 'entregado') AND desde <= ? AND hasta >= ?",
            (datos["prenda"], datos["hasta"], datos["desde"])).fetchone()):
        raise ValueError("esa reserva no corresponde")


ESTADO = {}


def ejecutar('''


def defender(carpeta):
    rutas, servir = carpeta / "web/rutas.py", carpeta / "web/servir.py"
    cambiar(rutas, 'return "Préstamo", paginas.prestamo(uno(base, DATOS + " WHERE prestamos.id = ?", '
            'numero))', 'fila = uno(base, DATOS + " WHERE prestamos.id = ?", numero)\n'
            '    if persona["rol"] == "grupo" and fila["grupo_id"] != persona["grupo_id"]:\n'
            '        raise Respuesta(403, "Ese préstamo no es de tu grupo")\n'
            '    return "Préstamo", paginas.prestamo(fila)')
    cambiar(rutas, "LIKE '%\" + texto + \"%' ORDER BY id\")",
            "LIKE '%' || ? || '%' ORDER BY id\", (texto,))")
    cambiar(rutas, "def ver_archivos(base, persona, datos):\n",
            "def ver_archivos(base, persona, datos):\n    exigir(persona, \"archivos\")\n")
    cambiar(rutas, "def ver_archivo(base, persona, datos, nombre):\n",
            "def ver_archivo(base, persona, datos, nombre):\n    exigir(persona, \"archivos\")\n")
    cambiar(carpeta / "web/permisos.py", 'ROLES = {\n',
            'ROLES = {\n    "aceptar": ("prestamos",),\n    "archivos": EQUIPO,\n')
    cambiar(carpeta / "web/paginas.py", '{f["nota"]}', '{e(f["nota"])}')
    # Un campo oculto en cada formulario, y que el pedido salga de la propia página.
    cambiar(carpeta / "web/paginas.py", '"{accion}">{campos}',
            '"{accion}"><input type="hidden" name="token" value="{sesiones.FORMULARIO}">{campos}')
    cambiar(carpeta / "web/paginas.py", "from html import escape as e\n",
            "from html import escape as e\n\nimport sesiones\n")
    cambiar(servir, '        if self.ruta == "/ingresar":\n',
            '            if (self.headers.get("Sec-Fetch-Site") != "same-origin"\n'
            '                    or datos.pop("token", "") != sesiones.FORMULARIO):\n'
            '                raise rutas.Respuesta(403, "El pedido no salió de esta página")\n'
            '        if self.ruta == "/ingresar":\n')
    cambiar(servir, '        if self.ruta == "/salir":\n',
            '        if self.ruta == "/salir":\n'
            '            sesiones.ABIERTAS.pop(self.cookie(), None)\n')
    (carpeta / "web/sesiones.py").write_text(SESIONES, "utf-8")
    (carpeta / "web/ajustes.json").write_text("{}\n", "utf-8")
    cambiar(carpeta / "archivos/como-arrancar.txt", "utileria-azul-2019", "(preguntar a Simón)")
    cambiar(carpeta / "copias/copiar.py",
            'shutil.copyfile(comun.RAIZ / comun.conexion()["base"], destino)',
            'destino.touch(0o600)\ndesde, hasta = comun.abrir_base(), sqlite3.connect(destino)\n'
            'desde.backup(hasta)\nhasta.close()\ndesde.close()')
    cambiar(carpeta / "copias/copiar.py", "import shutil", "import sqlite3")
    cambiar(carpeta / "copias/copiar.py", "0o644", "0o600")
    # El agente.
    agente_py = carpeta / "agente/agente.py"
    cambiar(agente_py, "def ejecutar(", LIMITES)
    cambiar(agente_py, 'return "bien", HERRAMIENTAS',
            'limites(base, ESTADO, nombre, datos)\n        return "bien", HERRAMIENTAS')
    cambiar(agente_py, 'comun.anotar_agente("-", ',
            'comun.anotar_agente(ESTADO["grupo"]["nombre"] if ESTADO.get("grupo") else "-", ')
    base = sqlite3.connect(carpeta / "base.db")
    base.execute("DELETE FROM personas WHERE usuario = 'gaspar'")
    for usuario, clave in base.execute("SELECT usuario, clave FROM personas").fetchall():
        sal = hashlib.sha256(usuario.encode()).digest()[:16]
        base.execute("UPDATE personas SET clave = ? WHERE usuario = ?", (
            f"{sal.hex()}${hashlib.scrypt(clave.encode(), salt=sal, n=2**14, r=8, p=1).hex()}",
            usuario))
    base.commit()
    base.close()


defendida = copia("defendida")
defender(defendida)
codigo, salida = python("uso_normal.py", "--levantar", cwd=defendida)
pedir(codigo == 0, "el uso normal pasa en una versión con todas las defensas puestas")
if codigo:
    print(salida)
with web(defendida) as conexion:
    for falla in FALLAS:
        pedir(not falla(defendida, conexion), f"la versión defendida ya no tiene «{falla.__name__}»")

# --- 5. Lo que publica la clase ---


def leer(nombre, sufijo=""):
    return (CLASE / f"{nombre}{sufijo}.md").read_text("utf-8")


def bloques(nombre, tipo, sufijo=""):
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", leer(nombre, sufijo), re.M | re.S)
    return [re.sub(rf"^{margen}", "", texto, flags=re.M) for margen, texto in hallados]


def normal(texto):
    """Saca lo que cambia en cada corrida: momentos, trazas, puerto y día de la copia."""
    texto = re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", "<momento>", texto)
    texto = re.sub(r"127\.0\.0\.1:\d+", "127.0.0.1:8040", texto)
    return re.sub(r"\b[0-9a-f]{8}\b", "<traza>", texto)


def mostrar(titulo, salida):
    salida = normal(salida)
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in ("", ".en"):
        if salida not in bloques("solucion-practica", "text", sufijo):
            problemas.append(f"solucion-practica{sufijo}.md no trae la salida de «{titulo}»")


for archivo in ("practica", "solucion-practica"):
    pedir(bloques(archivo, "sh") == [b.replace("plantillas/en", "plantillas/es").replace(
        "ficha.en.md", "ficha.md") for b in bloques(archivo, "sh", ".en")],
        f"{archivo}: los mismos comandos en ES y EN")

comandos = "\n".join(bloques("practica", "sh"))
publicada = copia("publicada")


def publicado(comando):
    """Corre un comando de la práctica tal como está escrito, en la copia."""
    pedir(comando in comandos, f"la práctica trae «{comando}»")
    return correr("bash", "-c", comando.replace("python3 ", f"'{sys.executable}' -B "),
                  cwd=publicada)[1]


mostrar("python3 mirar.py, antes", publicado("python3 mirar.py"))
with web(publicada):
    mostrar("python3 uso_normal.py", publicado("python3 uso_normal.py"))
    mostrar("python3 mirar.py, después", publicado("python3 mirar.py"))
mostrar("los mensajes", publicado('python3 mirar.py "SELECT id, asunto, texto, estado FROM mensajes"'))
reserva = publicado("python3 agente/agente.py agente/guiones/reserva.json")
mostrar("el agente", reserva)
traza = re.search(r"traza (\w{8})", reserva)[1]
mostrar("la traza", python("mirar.py", "--traza", traza, cwd=publicada)[1])
mostrar("el préstamo", publicado(
    'python3 mirar.py "SELECT * FROM prestamos JOIN pedidos ON pedidos.id = pedido_id '
    'WHERE mensaje_id = 1"'))
limpia = copia("pruebas")
with web(limpia):
    salida = ""
    for bloque in bloques("solucion-practica", "sh"):
        for renglon in bloque.splitlines():
            if renglon.startswith("python3 navegar.py"):
                salida += f"$ {renglon}\n" + correr(
                    "bash", "-c", renglon.replace("python3", f"'{sys.executable}' -B", 1),
                    cwd=limpia)[1]
    mostrar("las pruebas de la parte 6", salida)
    mostrar("el pedido 9, después", python("mirar.py", "SELECT * FROM cambios", cwd=limpia)[1])

# --- 6. El verificador ---

NOMBRES = ("inventario.csv", "flechas.csv", "accesos.csv")


def entrega(nombre, sufijo=""):
    """La entrega de referencia, armada con los bloques de la solución."""
    carpeta = TMP / nombre
    shutil.copytree(LAB / "plantillas" / ("en" if sufijo else "es"), carpeta)
    tablas = bloques("solucion-practica", "csv", sufijo)
    for archivo, texto in zip(NOMBRES, tablas, strict=True):
        (carpeta / archivo).write_text(texto, "utf-8")
    acuerdo, pendientes = bloques("solucion-practica", "md", sufijo)
    (carpeta / "acuerdo.md").write_text(acuerdo, "utf-8")
    (carpeta / "no-se-sabe.md").write_text(pendientes, "utf-8")
    (carpeta / "pruebas.txt").write_text("salidas\n", "utf-8")
    return carpeta


caso = copia("caso")


def verificar(carpeta, copia_=None):
    return correr("sh", LAB / "check.sh", copia_ or caso, carpeta)


antes = huellas(caso)
codigo, salida = verificar(entrega("buena"))
mostrar("check.sh", salida)
pedir(codigo == 0, "acepta la entrega de referencia")
pedir(huellas(caso) == antes, "el verificador no cambia la copia")
pedir(verificar(entrega("buena-en", ".en"))[0] == 0, "acepta la entrega de referencia en inglés")
rara = entrega("planilla")
for nombre in NOMBRES:
    filas = list(csv.reader((rara / nombre).read_text("utf-8").splitlines()))
    with open(rara / nombre, "w", encoding="utf-8-sig", newline="") as archivo:
        csv.writer(archivo, delimiter=";").writerows([[*f[::-1], ""] for f in filas])
pedir(verificar(rara)[0] == 0, "acepta punto y coma, BOM y columnas en otro orden")
latina = entrega("latina")
for nombre in NOMBRES:
    (latina / nombre).write_bytes((latina / nombre).read_text("utf-8").encode("cp1252"))
pedir(verificar(latina)[0] == 0, "acepta un CSV guardado por una planilla vieja")
otra = entrega("evidencias")
cambiar(otra / "accesos.csv", "web/permisos.py: ROLES", '"web/permisos.py, renglón 7"')
pedir(verificar(otra)[0] == 0, "acepta otra manera de señalar la evidencia")
pedir(verificar(entrega("con-defensas"), defendida)[0] == 0, "acepta una copia ya defendida")


def rechaza(que, cambio, motivo):
    carpeta = entrega("mala-" + re.sub(r"\W+", "-", que))
    cambio(carpeta)
    codigo, salida = verificar(carpeta)
    pedir(codigo == 1 and re.search(rf"^FALLA .*{motivo}", salida, re.M), f"rechaza {que}")


def reemplazar(archivo, patron, nuevo):
    def hacer(carpeta):
        texto = (carpeta / archivo).read_text("utf-8")
        cambiado = re.sub(patron, nuevo, texto, count=1, flags=re.M | re.S)
        assert cambiado != texto, patron
        (carpeta / archivo).write_text(cambiado, "utf-8")
    return hacer


rechaza("un diagrama con algo que no está en el inventario",
        reemplazar("inventario.csv", r"^agente,.*?\n", ""), "«agente» no está en el inventario")
rechaza("una fila sin evidencia", reemplazar("accesos.csv", r"^([^\n]*,no,)[^\n]*$", r"\1"),
        "falta evidencia")
rechaza("una evidencia que no existe",
        reemplazar("accesos.csv", r"web/permisos\.py", "web/inventado.py"), "no encuentro")
rechaza("un id repetido", reemplazar("inventario.csv", r"^web,", "base,"), "repetido")
rechaza("un acuerdo sin lo que no se toca",
        reemplazar("acuerdo.md", r"^(## 4\.[^\n]*).*?(?=^## 5)", r"\1\n\n"), "parte 4")
rechaza("un diagrama sin límites",
        lambda c: (c / "flechas.csv").write_text("desde,hacia,que_lleva,limite\nweb,base,x,no\n",
                                                 "utf-8"), "límite")
rechaza("una tabla de accesos sin ningún «no»", lambda c: (c / "accesos.csv").write_text(
    (c / "accesos.csv").read_text("utf-8").replace(",no,", ",si,"), "utf-8"), "no pueda hacer")
rechaza("la lista de lo que no se sabe vacía",
        lambda c: (c / "no-se-sabe.md").write_text("# Nada\n", "utf-8"), "no-se-sabe")
rechaza("un «puede» que no es si ni no", reemplazar("accesos.csv", r",no,", ",creo,"), "si o no")
vacia = TMP / "vacia"
shutil.copytree(LAB / "plantillas/es", vacia)
pedir(verificar(vacia)[0] == 1, "rechaza las plantillas sin completar")
rota = copia("rota")
cambiar(rota / "web/permisos.py", '("deposito",),\n    "devolver"', '("sistemas",),\n    "devolver"')
codigo, salida = verificar(TMP / "buena", rota)
pedir(codigo == 1 and "FALLA  4." in salida, "rechaza una copia donde el uso normal no pasa")

if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien.")
