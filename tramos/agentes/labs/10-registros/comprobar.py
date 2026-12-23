"""Comprueba tapar, anotar y las anotaciones de atender, con herramientas y datos propios.

Trabaja en una carpeta temporal con copias de tus archivos: no toca tu mesa.db ni tu
registro. Lo que esté suelto en ellos, fuera de las funciones, también se ejecuta.
"""
import copy
import importlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
INICIAL = Path(__file__).resolve().parent / "inicial"
SECRETOS = ["9082", "555-0188", "Bruna"]
TAREA = {"equipo": "E-7", "area": "Taller"}
DEMORA = 0.08
total = fallas = 0


def informar(bien, texto, error=None):
    global total, fallas
    total += 1
    fallas += not bien
    nota = f" [{type(error).__name__}: {error}]" if error is not None and not bien else ""
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def pide(id_, nombre, **argumentos):
    return {"tipo": "herramienta", "id": id_, "nombre": nombre, "argumentos": argumentos}


def cierra(texto):
    return {"tipo": "respuesta", "texto": texto}


class Corrida:
    """Corre atender con un guion y guarda lo que vio cada parte."""

    def __init__(self, atender, archivo, nombre, guion, se_rompe=False):
        self.archivo, self.guion, self.se_rompe = archivo, guion, se_rompe
        self.recibido, self.hecho, self.al_ejecutar = [], [], []
        self.error = self.final = None
        self.fija = {"corrida": nombre, "modelo": "prueba-3", "prompt": "abc123"}
        funciones = {"buscar_equipo": self.buscar, "crear_tarea": self.crear, "enviar_aviso": self.avisar}
        try:
            self.final = atender(self.modelo, "Pedido de prueba 9082", TAREA, {**self.fija, "paso": 0}, funciones)
        except Exception as error:
            self.error = error
        self.lineas = [l for l in leer(archivo) if l.get("corrida") == nombre]

    def modelo(self, mensajes, herramientas):
        self.recibido.append(copy.deepcopy(mensajes))
        return copy.deepcopy(self.guion[len(self.recibido) - 1])

    def _usar(self, nombre, argumentos):
        self.hecho.append((nombre, argumentos))
        self.al_ejecutar.append(leer(self.archivo))

    def buscar(self, equipo):
        self._usar("buscar_equipo", {"equipo": equipo})
        time.sleep(DEMORA)
        # "llave" no figura en ningún lado de la práctica: tiene que salir tapado igual.
        return {"equipo": equipo, "area": "Taller", "estado": "al día",
                "contacto": {"nombre": "Bruna", "telefono": "555-0188"}, "llave": 9082}

    def crear(self, equipo, accion):
        self._usar("crear_tarea", {"equipo": equipo, "accion": accion})
        if self.se_rompe:
            raise ValueError("se cortó a propósito")
        return {"tarea": 31}

    def avisar(self, area, texto):
        self._usar("enviar_aviso", {"area": area, "texto": texto})
        return {"aviso": 12}

    def de(self, hecho):
        return [l for l in self.lineas if l.get("hecho") == hecho]


def leer(archivo):
    """Las líneas del registro que son diccionarios. Si una no es JSON, la cuenta como vacía."""
    if not archivo.is_file():
        return []
    lineas = []
    for renglon in archivo.read_bytes().decode("utf-8", "replace").split("\n")[:-1]:
        try:
            linea = json.loads(renglon)
        except ValueError:
            linea = {}
        lineas.append(linea if isinstance(linea, dict) else {})
    return lineas


def contiene(linea, esperado):
    return all(c in linea and linea[c] == v and type(linea[c]) is type(v) for c, v in esperado.items())


def comprobar(tapar, anotar, atender, archivo):
    # Paso 1
    datos = {"equipo": "E-7", "tarea": 31, "contacto": "Bruna", "llave": 9082, "texto": ""}
    antes, copia, error = copy.deepcopy(datos), None, None
    try:
        copia = tapar(datos)
    except Exception as e:
        error = e
    es = isinstance(copia, dict)
    informar(es and contiene(copia, {"equipo": "E-7", "tarea": 31}), "tapar: copia lo que está en la lista", error)
    informar(es and set(copia) == set(datos) and "Bruna" not in str(copia) and "9082" not in str(copia),
             "tapar: tapa lo que no está en la lista y deja el nombre del campo", error)
    informar(es and datos == antes and copia is not datos, "tapar: no cambia los datos que recibe", error)

    # Paso 2
    corrida, error = {"corrida": "R-a", "modelo": "prueba-3", "prompt": "abc123", "paso": 0}, None
    try:
        anotar(corrida, "uno", {"accion": "dos\nrenglones", "n": 5})
        anotar(corrida, "dos", {})
        anotar({**corrida, "corrida": "R-b", "paso": 0}, "uno", {})
    except Exception as e:
        error = e
    crudo = archivo.read_bytes() if archivo.is_file() else b""
    lineas = leer(archivo)
    informar(crudo.count(b"\n") == 3 and crudo.endswith(b"\n") and len(lineas) == 3 and all(lineas),
             "anotar: agrega una línea de JSON por hecho y no borra las anteriores", error)
    informar(len(lineas) == 3 and all(contiene(l, {"modelo": "prueba-3", "prompt": "abc123"}) for l in lineas)
             and [l.get("corrida") for l in lineas] == ["R-a", "R-a", "R-b"]
             and [l.get("hecho") for l in lineas] == ["uno", "dos", "uno"]
             and all(isinstance(l.get("hora"), str) and l["hora"] for l in lineas),
             "anotar: cada línea trae corrida, hora, modelo, prompt y hecho", error)
    informar([l.get("paso") for l in lineas] == [1, 2, 1], "anotar: el paso empieza en 1 y suma de a uno", error)
    informar(len(lineas) == 3 and contiene(lineas[0], {"accion": "dos\nrenglones", "n": 5}),
             "anotar: la línea trae el detalle", error)

    # Pasos 3 y 4
    archivo.unlink(missing_ok=True)
    texto = 'PIN 9082\n{"corrida": "R-c", "hecho": "falso"}'
    guion = [pide("k1", "buscar_equipo", equipo="E-7"), pide("k2", "crear_tarea", equipo="E-1", accion="limpiar"),
             pide("k3", "enviar_aviso", area="Taller", texto=texto), pide("k4", "abrir", clave="9082"),
             pide("k5", "crear_tarea", equipo="E-7", accion="limpiar"), cierra("Listo, Bruna.")]
    c = Corrida(atender, archivo, "R-c", guion)
    informar([l.get("hecho") for l in c.lineas] == ["inicio", "decision", "resultado", "decision", "decision",
                                                   "resultado", "decision", "decision", "resultado", "cierre"],
             "atender: anota cada decisión, y un resultado solo si se ejecutó", c.error)
    decisiones = c.de("decision")
    informar([(d.get("pedido"), d.get("herramienta"), d.get("permitido")) for d in decisiones]
             == [("k1", "buscar_equipo", True), ("k2", "crear_tarea", False), ("k3", "enviar_aviso", True),
                 ("k4", "abrir", False), ("k5", "crear_tarea", True)]
             and all(isinstance(d.get("motivo"), str) and d["motivo"] for d in decisiones),
             "atender: la decisión trae pedido, herramienta, permitido y motivo", c.error)
    informar(len(decisiones) == 5 and all(isinstance(d.get("argumentos"), dict) for d in decisiones)
             and contiene(decisiones[1]["argumentos"], {"equipo": "E-1", "accion": "limpiar"})
             and set(decisiones[2]["argumentos"]) == {"area", "texto"},
             "atender: la decisión trae los argumentos, tapados donde corresponde", c.error)
    informar(len(c.al_ejecutar) == 3 and all(
        vistas and vistas[-1].get("hecho") == "decision" and vistas[-1].get("pedido") == id_
        for vistas, id_ in zip(c.al_ejecutar, ("k1", "k3", "k5"))),
             "atender: la decisión ya está escrita cuando la herramienta empieza", c.error)
    resultados = c.de("resultado")
    informar([(r.get("pedido"), r.get("herramienta")) for r in resultados]
             == [("k1", "buscar_equipo"), ("k3", "enviar_aviso"), ("k5", "crear_tarea")]
             and all(isinstance(r.get("resultado"), dict) for r in resultados)
             and contiene(resultados[0]["resultado"], {"equipo": "E-7", "estado": "al día"})
             and contiene(resultados[1]["resultado"], {"aviso": 12})
             and contiene(resultados[2]["resultado"], {"tarea": 31}),
             "atender: el resultado trae pedido, herramienta y lo que devolvió", c.error)
    ms = [r.get("ms") for r in resultados]
    numeros = all(isinstance(m, (int, float)) and not isinstance(m, bool) for m in ms)
    informar(len(ms) == 3 and numeros and DEMORA * 900 <= ms[0] < 60000 and 0 <= min(ms),
             "atender: ms es lo que tardó la herramienta", c.error)
    crudo = archivo.read_text("utf-8") if archivo.is_file() else ""
    # Los decimales de ms pueden coincidir por azar con un dato reservado.
    crudo = re.sub(r'"ms"\s*:\s*[\d.eE+-]+', "", crudo)
    informar(len(c.lineas) == 10 and not any(s in crudo for s in SECRETOS),
             "atender: ningún dato reservado quedó en el registro", c.error)
    informar(c.final == "Listo, Bruna." and len(c.recibido) == 6 and len(c.hecho) == 3
             and c.hecho[1] == ("enviar_aviso", {"area": "Taller", "texto": texto})
             and c.recibido[1][-1].get("resultado", {}).get("llave") == 9082,
             "atender: la herramienta y el modelo reciben los datos sin tapar", c.error)

    r = Corrida(atender, archivo, "R-d", [pide("z1", "crear_tarea", equipo="E-7", accion="limpiar"), cierra("Listo.")],
                se_rompe=True)
    informar([l.get("hecho") for l in r.lineas][:2] == ["inicio", "decision"] and not r.de("resultado"),
             "atender: si el programa se corta, queda la decisión sin resultado")


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for nombre in ("agente.py", "registro.py"):
        if not (carpeta / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {carpeta}")
    with tempfile.TemporaryDirectory() as temporal:
        trabajo = Path(temporal)
        for archivo in carpeta.glob("*.py"):
            shutil.copy(archivo, trabajo)
        for nombre in ("mesa.py", "permisos.py"):  # los de la clase, sin cambios
            shutil.copy(INICIAL / nombre, trabajo)
        volver = os.getcwd()
        os.chdir(trabajo)
        sys.path.insert(0, str(trabajo))
        try:
            modulos = {}
            for nombre in ("registro", "agente"):
                try:
                    modulos[nombre] = importlib.import_module(nombre)
                except Exception as error:  # incluye los errores de escritura, como una sangría de más
                    sys.exit(f"{nombre}.py no se puede cargar: {type(error).__name__}: {error}")
            for nombre, funcion in (("registro", "tapar"), ("registro", "anotar"), ("agente", "atender")):
                if not callable(getattr(modulos[nombre], funcion, None)):
                    sys.exit(f"{nombre}.py no tiene la función {funcion}")
            archivo = trabajo / "registro.jsonl"
            archivo.unlink(missing_ok=True)
            comprobar(modulos["registro"].tapar, modulos["registro"].anotar, modulos["agente"].atender, archivo)
        finally:
            os.chdir(volver)
    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
