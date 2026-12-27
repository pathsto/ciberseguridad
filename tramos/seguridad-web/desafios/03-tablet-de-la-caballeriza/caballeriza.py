"""La aplicación de una caballeriza. Tiene fallas a propósito: usala solo en tu computadora."""
import hashlib
import secrets
import sqlite3
from http.cookies import SimpleCookie

SITIO = "https://caballeriza.example"
RUTAS = {}


def ruta(metodo, camino):
    def anotar(funcion):
        RUTAS[metodo, camino] = funcion
        return funcion
    return anotar


class Servidor:
    def __init__(self):
        self.ahora = 1_000_000  # el reloj, en segundos: las pruebas lo adelantan
        self.trabajo = 0  # cuántas veces se usó la función lenta
        self.correos = []  # los correos que salieron
        self.con = sqlite3.connect(":memory:")
        self.con.row_factory = sqlite3.Row
        self.con.executescript("""
            CREATE TABLE cuentas (id INTEGER PRIMARY KEY, correo TEXT, sal TEXT, clave TEXT);
            CREATE TABLE sesiones (id TEXT PRIMARY KEY, cuenta INTEGER, creada INTEGER, vista INTEGER);
            CREATE TABLE enlaces (codigo TEXT PRIMARY KEY, cuenta INTEGER, vence INTEGER);
            CREATE TABLE intentos (correo TEXT PRIMARY KEY, fallas INTEGER, hasta INTEGER);
            CREATE TABLE gastos (id INTEGER PRIMARY KEY, cuenta INTEGER, detalle TEXT, estado TEXT);
            INSERT INTO gastos VALUES (1, 1, 'Herraje de Tormenta', 'pendiente'), (2, 2, 'Vacuna de Pampero', 'pendiente');
        """)
        for numero, correo in [(1, "irma@correo.example"), (2, "saul@correo.example")]:
            self.con.execute("INSERT INTO cuentas VALUES (?, ?, '', '')", (numero, correo))
            self.guardar_clave(numero, "clave de " + correo[:4])

    def lenta(self, clave, sal):
        """La huella de una clave. Acá el costo es bajo para que las pruebas no tarden."""
        self.trabajo += 1
        return hashlib.scrypt(clave.encode(), salt=sal.encode(), n=2**10, r=8, p=1).hex()

    def guardar_clave(self, cuenta, clave):
        sal = secrets.token_hex(16)
        self.con.execute("UPDATE cuentas SET sal = ?, clave = ? WHERE id = ?", (sal, self.lenta(clave, sal), cuenta))

    def pedir(self, metodo, camino, datos=None, cabeceras=None):
        """Atiende un pedido. Devuelve el código, la respuesta y las cabeceras."""
        if (metodo, camino) not in RUTAS:
            return 404, "No existe", {}
        cabeceras = cabeceras or {}
        cookies = SimpleCookie(cabeceras.get("Cookie", ""))
        trae = cookies["sesion"].value if "sesion" in cookies else ""
        with self.con:
            return RUTAS[metodo, camino](self, datos or {}, trae)

    def quien(self, trae):
        """La sesión de quien hace el pedido, o None."""
        return self.con.execute("SELECT * FROM sesiones WHERE id = ?", (trae,)).fetchone()

    def abrir_sesion(self, cuenta, trae):
        """Anota la sesión y devuelve la cabecera con la cookie."""
        sesion = trae or secrets.token_urlsafe(32)
        self.con.execute("INSERT OR REPLACE INTO sesiones VALUES (?, ?, ?, ?)", (sesion, cuenta, self.ahora, self.ahora))
        return {"Set-Cookie": f"sesion={sesion}; Path=/; Max-Age=1800"}  # dura 30 minutos


@ruta("POST", "/entrar")
def entrar(servidor, datos, trae):
    correo = datos["correo"].strip().lower()
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE correo = ?", (correo,)).fetchone()
    if cuenta is None:
        return 404, "No hay una cuenta con ese correo", {}
    if servidor.lenta(datos["clave"], cuenta["sal"]) != cuenta["clave"]:
        return 401, "La clave no es esa", {}
    return 200, "Entraste", servidor.abrir_sesion(cuenta["id"], trae)


@ruta("GET", "/gastos")
def gastos(servidor, datos, trae):
    sesion = servidor.quien(trae)
    if sesion is None:
        return 401, "Primero hay que entrar", {}
    filas = servidor.con.execute("SELECT detalle, estado FROM gastos WHERE cuenta = ?", (sesion["cuenta"],))
    return 200, [tuple(fila) for fila in filas], {}


@ruta("GET", "/autorizar")
def autorizar(servidor, datos, trae):
    sesion = servidor.quien(trae)
    if sesion is None:
        return 401, "Primero hay que entrar", {}
    hecho = servidor.con.execute("UPDATE gastos SET estado = 'autorizado' WHERE id = ? AND cuenta = ?",
                                 (datos["id"], sesion["cuenta"]))
    return (200, "Gasto autorizado", {}) if hecho.rowcount else (404, "No existe", {})


@ruta("POST", "/salir")
def salir(servidor, datos, trae):
    return 200, "Saliste", {"Set-Cookie": "sesion=; Path=/; Max-Age=0"}


@ruta("POST", "/clave")
def cambiar_clave(servidor, datos, trae):
    sesion = servidor.quien(trae)
    if sesion is None:
        return 401, "Primero hay que entrar", {}
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE id = ?", (sesion["cuenta"],)).fetchone()
    if servidor.lenta(datos["actual"], cuenta["sal"]) != cuenta["clave"]:
        return 403, "La clave actual no es esa", {}
    servidor.guardar_clave(cuenta["id"], datos["nueva"])
    return 200, "Clave cambiada", {}


@ruta("POST", "/olvide")
def olvide(servidor, datos, trae):
    correo = datos["correo"].strip().lower()
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE correo = ?", (correo,)).fetchone()
    if cuenta is None:
        return 404, "No hay una cuenta con ese correo", {}
    codigo = secrets.token_urlsafe(32)
    servidor.con.execute("INSERT INTO enlaces VALUES (?, ?, ?)", (codigo, cuenta["id"], servidor.ahora + 1800))
    servidor.correos.append({"para": correo, "cuenta": cuenta["id"], "codigo": codigo})
    return 200, "Te mandamos un correo", {}


@ruta("POST", "/recuperar")
def recuperar(servidor, datos, trae):
    enlace = servidor.con.execute("SELECT * FROM enlaces WHERE codigo = ?", (datos["codigo"],)).fetchone()
    if enlace is None:
        return 400, "El enlace no sirve", {}
    servidor.guardar_clave(datos["cuenta"], datos["nueva"])
    return 200, "Clave cambiada", {}
