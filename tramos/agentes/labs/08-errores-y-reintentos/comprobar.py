"""Comprueba tu mesa.py y tu agente.py, con una mesa y unas fallas propias.

Trabaja en una carpeta temporal: no toca tus bases. Mira qué hacen tus funciones, no
cómo están escritas.
"""
import importlib
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
DEMASIADOS = 200
total = fallas = 0


class Corte(BaseException):
    """Hace de corte de luz."""


class MesaDePrueba:
    """Una mesa que falla según un plan: una palabra por intento. La última se repite."""

    def __init__(self, plan):
        self.plan, self.claves, self.tareas, self.sucesos = plan, [], [], []

    def funciones(self):
        return {"crear_tarea": self.crear_tarea, "buscar_por_clave": self.buscar_por_clave}

    def esperar(self, segundos):
        self.sucesos.append(segundos)

    def esperas(self):
        """Lo que se esperó antes del primer intento y entre un intento y el siguiente."""
        tramos, suma = [], 0
        for suceso in self.sucesos:
            if suceso == "intento":
                tramos.append(suma)
                suma = 0
            else:
                suma += suceso
        return tramos

    def crear_tarea(self, equipo, accion, clave=None):
        self.sucesos.append("intento")
        self.claves.append(clave)
        if len(self.claves) > DEMASIADOS:
            print("FALLA tu programa repite sin parar: no llega a un tope de intentos", flush=True)
            os._exit(1)
        que = self.plan[min(len(self.claves), len(self.plan)) - 1]
        if que == "ocupada":
            raise sys.modules["mesa"].Ocupada("ahora no")
        if que == "rechaza":
            raise sys.modules["mesa"].Rechazo(f"no existe el equipo {equipo}")
        if que == "perdida":
            raise TimeoutError("sin respuesta")
        resultado = self.buscar_por_clave(clave) if clave is not None else None
        if resultado is None:
            self.tareas.append((clave, equipo, accion))
            resultado = {"tarea": 40 + len(self.tareas)}
        if que == "muda":
            raise TimeoutError("sin respuesta")
        if que == "corte":
            raise Corte()
        return resultado

    def buscar_por_clave(self, clave):
        for numero, tarea in enumerate(self.tareas, 41):
            if tarea[0] == clave:
                return {"tarea": numero}
        return None


def limpiar():
    """Bases de cero, como en una corrida nueva."""
    for base in ("mesa.db", "agente.db"):
        Path(base).unlink(missing_ok=True)
    sys.modules["mesa"].crear_base()


def reiniciar():
    """Carga otra vez los dos archivos: lo que estaba solo en la memoria se pierde."""
    for nombre in ("mesa", "agente"):
        sys.modules.pop(nombre, None)
    importlib.invalidate_caches()
    importlib.import_module("mesa")
    return importlib.import_module("agente")


def clave_en_otro_proceso(corrida, numero):
    """La clave que da un Python recién abierto, como después de un corte de verdad."""
    codigo = ("import sys; sys.path.insert(0, '.'); sys.dont_write_bytecode = True; import agente; "
              "print(agente.clave_del_paso(sys.argv[1], int(sys.argv[2])))")
    r = subprocess.run([sys.executable, "-I", "-c", codigo, corrida, str(numero)],
                       capture_output=True, text=True, timeout=30)
    if r.returncode:
        raise RuntimeError("al abrir Python de nuevo, " + (r.stderr.strip().splitlines() or ["se cortó"])[-1])
    return r.stdout.splitlines()[-1]


def paso(plan, corrida="c", numero=1):
    limpiar()
    prueba = MesaDePrueba(plan)
    argumentos = {"equipo": "T-7", "accion": "pintar"}
    resultado = sys.modules["agente"].hacer_paso(corrida, numero, argumentos, prueba.funciones(), prueba.esperar)
    return prueba, resultado if isinstance(resultado, dict) else {}


def una_clave(prueba):
    return len(set(prueba.claves)) == 1 and prueba.claves[0] is not None


def deriva(resultado, se_hizo):
    dicho = str(resultado.get("se_hizo", "")).strip(" .").lower()
    return bool(resultado.get("derivar")) and dicho == se_hizo and "tarea" not in resultado


def contar():
    con = sqlite3.connect("mesa.db")
    filas = con.execute("SELECT count(*) FROM tareas").fetchone()[0]
    con.close()
    return filas


def informar(texto, prueba):
    """Corre una prueba, que devuelve si está bien, y lo cuenta en un renglón."""
    global total, fallas
    total += 1
    nota = ""
    try:
        bien = bool(prueba())
    except Exception as error:
        bien, nota = False, f" [{type(error).__name__}: {error}]"
    fallas += not bien
    print("bien " if bien else "FALLA", texto + nota, flush=True)


# La mesa

def misma_clave():
    limpiar()
    crear = sys.modules["mesa"].crear_tarea
    primera, segunda = crear("E-1", "limpiar", "k"), crear("E-1", "limpiar", "k")
    return primera == segunda and "tarea" in primera and contar() == 1


def otra_clave():
    limpiar()
    crear = sys.modules["mesa"].crear_tarea
    return crear("E-1", "limpiar", "k") != crear("E-1", "limpiar", "z") and contar() == 2


def unica():
    limpiar()
    con = sqlite3.connect("mesa.db")
    try:
        for _ in range(2):
            con.execute("INSERT INTO tareas (equipo, accion, clave) VALUES ('E-1', 'limpiar', 'k')")
    except sqlite3.IntegrityError as error:
        return "clave" in str(error)
    finally:
        con.close()
    return False


def rechaza():
    limpiar()
    try:
        sys.modules["mesa"].crear_tarea("E-9", "limpiar", "k")
    except sys.modules["mesa"].Rechazo:
        return contar() == 0
    return False


# El programa

def clave_guardada():
    limpiar()
    antes = sys.modules["agente"].clave_del_paso("c", 1)
    return antes is not None and str(antes) == clave_en_otro_proceso("c", 1)


def claves_distintas():
    limpiar()
    de = sys.modules["agente"].clave_del_paso
    return len({de("c", 1), de("c", 2), de("d", 1)}) == 3


def a_la_primera():
    p, r = paso(["bien"])
    return r == {"tarea": 41} and una_clave(p) and len(p.claves) == 1 and p.esperas() == [0]


def ocupada_un_rato():
    p, r = paso(["ocupada", "ocupada", "bien"])
    return r == {"tarea": 41} and una_clave(p) and len(p.claves) == 3


def crecen():
    p, _ = paso(["ocupada"])
    e = p.esperas()
    return e[0] == 0 and len(e) == 4 and 0 < e[1] < e[2] < e[3]


def rechazo_no_se_repite():
    p, r = paso(["rechaza"])
    return len(p.claves) == 1 and "T-7" in str(r.get("error", "")) and "derivar" not in r


def siempre_ocupada():
    p, r = paso(["ocupada"])
    return len(p.claves) == 4 and deriva(r, "no")


def muda():
    p, r = paso(["muda", "bien"])
    return r == {"tarea": 41} and una_clave(p) and len(p.tareas) == 1


def siempre_muda():
    p, r = paso(["muda"])
    return r == {"tarea": 41} and una_clave(p) and len(p.tareas) == 1


def nunca_aparece():
    p, r = paso(["perdida"])
    return len(p.claves) == 4 and una_clave(p) and deriva(r, "no se sabe")


def duda_y_despues_ocupada():
    p, r = paso(["perdida", "ocupada"])
    return len(p.claves) == 4 and deriva(r, "no se sabe")


def corte():
    limpiar()
    prueba = MesaDePrueba(["corte", "bien"])
    argumentos = {"equipo": "T-7", "accion": "pintar"}
    try:
        sys.modules["agente"].hacer_paso("c", 1, argumentos, prueba.funciones(), prueba.esperar)
    except Corte:
        pass
    if not prueba.claves or str(prueba.claves[0]) != clave_en_otro_proceso("c", 1):
        return False  # con otra clave, la mesa tomaría un pedido nuevo
    resultado = reiniciar().hacer_paso("c", 1, argumentos, prueba.funciones(), prueba.esperar)
    return resultado == {"tarea": 41} and una_clave(prueba) and len(prueba.tareas) == 1


def dos_iguales():
    limpiar()
    mesa = sys.modules["mesa"]
    pide = {"tipo": "herramienta", "nombre": "crear_tarea", "argumentos": {"equipo": "E-1", "accion": "limpiar"}}
    guion = [{**pide, "id": "1"}, {**pide, "id": "2"}, {"tipo": "respuesta", "texto": "Listo."}]
    turno = iter(guion)
    funciones = {"crear_tarea": mesa.crear_tarea, "buscar_por_clave": mesa.buscar_por_clave}
    sys.modules["agente"].atender(lambda mensajes, herramientas: dict(next(turno)), "Dos.", [], funciones,
                                  "c", lambda segundos: None)
    return contar() == 2


PRUEBAS = [
    ("mesa: la misma clave dos veces deja una tarea y devuelve el mismo número", misma_clave),
    ("mesa: dos claves con el mismo contenido dejan dos tareas", otra_clave),
    ("mesa: la base misma rechaza una clave repetida (UNIQUE)", unica),
    ("mesa: un equipo que no existe se sigue rechazando", rechaza),
    ("clave: el mismo paso tiene la misma clave aunque el programa arranque de nuevo", clave_guardada),
    ("clave: otro paso u otra corrida tienen otra clave", claves_distintas),
    ("paso: si contesta bien, hace un solo intento, con clave y sin esperar", a_la_primera),
    ("paso: si está ocupada un rato, repite con la misma clave hasta que contesta", ocupada_un_rato),
    ("paso: espera antes de cada repetición, y cada vez más", crecen),
    ("paso: un rechazo no se repite y vuelve como error, con el motivo", rechazo_no_se_repite),
    ("paso: si sigue ocupada, deriva después de cuatro intentos y dice que no se hizo", siempre_ocupada),
    ("paso: si la mesa crea y no contesta, queda una sola tarea", muda),
    ("paso: si nunca contesta, pregunta por el estado y encuentra la tarea", siempre_muda),
    ("paso: si nunca contesta y la tarea no aparece, deriva y dice que no se sabe", nunca_aparece),
    ("paso: un timeout y después ocupada: tampoco se sabe", duda_y_despues_ocupada),
    ("paso: si se corta después de mandar el pedido, al retomar queda una sola tarea", corte),
    ("todo junto: dos pedidos iguales del modelo dejan dos tareas", dos_iguales),
]


def principal():
    origen = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for nombre in ("agente.py", "mesa.py"):
        if not (origen / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {origen}")
    vuelta = os.getcwd()
    temporal = tempfile.mkdtemp()
    try:
        for archivo in origen.glob("*.py"):
            shutil.copy(archivo, temporal)
        os.chdir(temporal)
        sys.path.insert(0, temporal)
        try:
            agente = reiniciar()
        except Exception as error:  # incluye los errores de escritura
            sys.exit(f"No se puede cargar tu programa: {type(error).__name__}: {error}")
        for nombre in ("clave_del_paso", "hacer_paso", "atender"):
            if not callable(getattr(agente, nombre, None)):
                sys.exit(f"agente.py no tiene la función {nombre}")
        for texto, prueba in PRUEBAS:
            informar(texto, prueba)
    finally:
        os.chdir(vuelta)
        shutil.rmtree(temporal, ignore_errors=True)
    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
