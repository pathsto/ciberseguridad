"""Comprueba la función atender de agente.py con modelos y herramientas propios.

No usa tu mesa.db ni tus guiones. Lo que esté suelto en agente.py, fuera de la
función, también se ejecuta.
"""
import copy
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
DEMASIADAS = 1000
HERRAMIENTAS = [{"nombre": "mirar", "que_hace": "Mira un cajón.", "argumentos": ["cajon"]}]
fallas = 0


class NoTermina(BaseException):
    """El programa siguió llamando al modelo mucho después de lo razonable."""


def pide(id_, nombre, **argumentos):
    return {"tipo": "herramienta", "id": id_, "nombre": nombre, "argumentos": argumentos}


def cierra(texto):
    return {"tipo": "respuesta", "texto": texto}


class Corrida:
    """Corre atender con un guion y anota qué recibió el modelo y qué se ejecutó."""

    def __init__(self, atender, guion, pedido="Ordená el depósito."):
        self.guion, self.recibido, self.catalogos, self.hecho = guion, [], [], []
        self.mensajes, self.error = None, None
        funciones = {"mirar": self.mirar, "mover": self.mover, "contar": self.contar}
        try:
            self.mensajes = atender(self.modelo, pedido, copy.deepcopy(HERRAMIENTAS), funciones)
        except Exception as error:
            self.error = error

    def modelo(self, mensajes, herramientas):
        self.recibido.append(copy.deepcopy(mensajes))
        self.catalogos.append(copy.deepcopy(herramientas))
        if len(self.recibido) > DEMASIADAS:
            raise NoTermina()
        turno = len(self.recibido) - 1
        if callable(self.guion):
            return self.guion(turno)
        if turno >= len(self.guion):
            raise RuntimeError("tu programa llamó al modelo después de la respuesta final")
        return copy.deepcopy(self.guion[turno])

    def mirar(self, cajon):
        self.hecho.append(("mirar", cajon))
        return {"cajon": cajon, "hay": "tornillos"} if cajon != "C9" else {"error": "no existe el cajón C9"}

    def mover(self, cajon, destino):
        self.hecho.append(("mover", cajon, destino))
        return {"movimiento": 58}

    def contar(self):
        self.hecho.append(("contar",))
        return 0

    def lista(self):
        """Los mensajes, o una lista vacía si no devolvió una lista de diccionarios."""
        bien = isinstance(self.mensajes, list) and all(isinstance(m, dict) for m in self.mensajes)
        return self.mensajes if bien else []

    def roles(self):
        return [m.get("rol") for m in self.lista()]


def contiene(mensaje, esperado):
    """El mensaje trae todo lo esperado. Puede traer además otros datos."""
    return all(clave in mensaje and mensaje[clave] == valor for clave, valor in esperado.items())


def informar(bien, texto, corrida=None):
    global fallas
    fallas += not bien
    nota = ""
    if not bien and corrida is not None and corrida.error is not None:
        nota = f" [{type(corrida.error).__name__}: {corrida.error}]"
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def comprobar(atender):
    c = Corrida(atender, [cierra("Ya está ordenado.")], "¿Está ordenado?")
    informar(len(c.lista()) == 2 and contiene(c.lista()[0], {"rol": "persona", "texto": "¿Está ordenado?"})
             and contiene(c.lista()[1], {"rol": "modelo", **cierra("Ya está ordenado.")}),
             "con una respuesta final directa, devuelve dos mensajes: el pedido y la respuesta", c)
    informar(len(c.recibido) == 1 and c.hecho == [] and c.error is None,
             "con una respuesta final no ejecuta nada y no vuelve a llamar al modelo", c)

    guion = [pide("k7", "mirar", cajon="C2"), pide("a3", "mover", cajon="C2", destino="D5"), cierra("Moví C2.")]
    c = Corrida(atender, guion)
    informar(c.roles() == ["persona", "modelo", "herramienta", "modelo", "herramienta", "modelo"],
             "en una tarea de tres vueltas quedan seis mensajes, en orden", c)
    informar(c.hecho == [("mirar", "C2"), ("mover", "C2", "D5")],
             "ejecuta cada pedido una vez, en orden y con sus argumentos", c)
    del_modelo = [m for m in c.lista() if m.get("rol") == "modelo"]
    informar(len(del_modelo) == 3 and all(contiene(m, g) for m, g in zip(del_modelo, guion)),
             "guarda completo lo que contestó el modelo", c)
    resultados = [m for m in c.lista() if m.get("rol") == "herramienta"]
    informar(len(resultados) == 2 and contiene(resultados[0], {"id": "k7"}) and contiene(resultados[1], {"id": "a3"}),
             "cada resultado lleva el id de su pedido", c)
    informar(len(resultados) == 2 and contiene(resultados[0], {"resultado": {"cajon": "C2", "hay": "tornillos"}})
             and contiene(resultados[1], {"resultado": {"movimiento": 58}}),
             "cada resultado es lo que devolvió la herramienta", c)
    informar([len(m) for m in c.recibido] == [1, 3, 5] and len(c.lista()) == 6
             and c.recibido[2] == c.lista()[:5],
             "en cada vuelta, el modelo recibe todos los mensajes anteriores", c)
    informar(len(c.catalogos) == 3 and all(h == HERRAMIENTAS for h in c.catalogos),
             "en cada vuelta, el modelo recibe la lista de herramientas", c)

    c = Corrida(atender, [pide("1", "contar"), pide("2", "contar"), cierra("No hay nada.")])
    resultados = [m for m in c.lista() if m.get("rol") == "herramienta"]
    informar(c.hecho == [("contar",)] * 2 and [m.get("resultado") for m in resultados] == [0, 0],
             "una herramienta sin argumentos, pedida dos veces, se ejecuta dos veces", c)

    c = Corrida(atender, [pide("1", "mirar", cajon="C9"), cierra("No existe.")])
    informar(len(c.lista()) == 4 and contiene(c.lista()[2], {"id": "1", "resultado": {"error": "no existe el cajón C9"}}),
             "si la herramienta contesta con un error, el modelo lo recibe como resultado", c)

    c = Corrida(atender, [pide("1", "quemar", cajon="C2"), pide("2", "mirar", cajon="C2"), cierra("Listo.")])
    resultado = c.lista()[2].get("resultado") if len(c.lista()) == 6 else None
    informar(isinstance(resultado, dict) and "error" in resultado and contiene(c.lista()[2], {"rol": "herramienta", "id": "1"})
             and c.hecho == [("mirar", "C2")],
             "si piden una herramienta que no existe, contesta con un error y sigue", c)

    try:
        Corrida(atender, lambda turno: pide(str(turno), "contar"))
        termina = True
    except NoTermina:
        termina = False
    informar(termina, "si el modelo no cierra nunca, el programa corta igual")


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    archivo = carpeta / "agente.py"
    if not archivo.is_file():
        sys.exit(f"No encuentro agente.py en {carpeta}")
    sys.path.append(str(carpeta))
    especificacion = importlib.util.spec_from_file_location("agente", archivo)
    modulo = importlib.util.module_from_spec(especificacion)
    try:
        especificacion.loader.exec_module(modulo)
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"agente.py no se puede cargar: {type(error).__name__}: {error}")
    if not callable(getattr(modulo, "atender", None)):
        sys.exit("agente.py no tiene la función atender")
    comprobar(modulo.atender)
    if fallas:
        sys.exit(f"\n{fallas} de 13 para revisar.")
    print("\nTodo bien: 13 de 13.")


principal()
