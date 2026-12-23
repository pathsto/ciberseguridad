"""Comprueba atender, de agente.py, y los números de topes.py.

Usa modelos, herramientas y relojes propios, y una base temporal: no toca tu mesa.db.
Lo que esté suelto en tus dos archivos, fuera de las funciones, también se ejecuta.
"""
import importlib.util
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
LAB = Path(__file__).resolve().parent
NOMBRES = ("vueltas", "iguales", "segundos", "costo")
DEMASIADAS = 300
TOTAL = 24
fallas = hechas = 0


class NoTermina(BaseException):
    """El programa siguió llamando al modelo mucho después de lo que permitían los topes."""


def informar(bien, texto, detalle=""):
    global fallas, hechas
    hechas += 1
    fallas += not bien
    print("bien " if bien else "FALLA", texto + (f" [{detalle}]" if detalle and not bien else ""), flush=True)


class Corrida:
    """Corre atender una vez y anota qué se llamó y qué se ejecutó."""

    def __init__(self, atender, guion, esperado=(), aviso=None, modelo=8, tarda=2, empieza=0, **topes):
        self.segundo, self.llamadas, self.hecho, self.recibido = empieza, 0, [], []
        self.fin, self.error = {}, ""
        self.guion, self.dura_modelo, self.tarda = guion, modelo, tarda
        todos = {nombre: float("inf") for nombre in NOMBRES}
        todos.update(topes)
        funciones = {"mirar_cajon": self.herramienta("mirar_cajon"), "guardar": self.herramienta("guardar")}

        def mirar():
            hecho = [a["cosa"] for n, a in self.hecho if n == "guardar"]
            return {"hecho": hecho, "falta": [c for c in esperado if c not in hecho]}

        try:
            fin = atender(self.modelo, "Ordená el depósito.", [], funciones, todos, lambda: self.segundo,
                          lambda: aviso is not None and self.segundo >= aviso, mirar)
            if isinstance(fin, dict):
                self.fin = fin
            else:
                self.error = "atender no devolvió un diccionario"
        except NoTermina:
            self.error = f"seguía a las {DEMASIADAS} vueltas"
        except Exception as error:
            self.error = f"{type(error).__name__}: {error}"

    def modelo(self, mensajes, herramientas):
        if self.llamadas == DEMASIADAS:
            raise NoTermina()
        self.llamadas += 1
        self.recibido.append(len(mensajes))
        self.ultimo = mensajes[-1]
        self.segundo += self.dura_modelo
        return self.guion(self.llamadas)

    def herramienta(self, nombre):
        def funcion(**argumentos):
            self.segundo += self.tarda
            self.hecho.append((nombre, argumentos))
            return {"numero": len(self.hecho)}
        return funcion

    def termina(self, estado, motivo=""):
        return (not self.error and self.fin.get("estado") == estado
                and motivo in str(self.fin.get("motivo", "")))

    def vio(self):
        if self.error:
            return self.error
        return f"terminó {self.fin.get('estado')} ({self.fin.get('motivo')}), {self.llamadas} vueltas, {len(self.hecho)} acciones"


def pide(vuelta, nombre, **argumentos):
    return {"tipo": "herramienta", "id": f"p{vuelta}", "nombre": nombre, "argumentos": argumentos}


def cierra(texto):
    return {"tipo": "respuesta", "texto": texto}


def distintas(vuelta):
    return pide(vuelta, "guardar", cosa=f"caja {vuelta}")


def hasta(cuantas, guion=distintas, texto="Listo."):
    """Un guion que hace esa cantidad de pedidos y cierra."""
    return lambda vuelta: guion(vuelta) if vuelta <= cuantas else cierra(texto)


def comprobar_atender(atender):
    def una(bien, texto, c):
        informar(not c.error and bien, texto, c.vio())

    # Cómo termina
    c = Corrida(atender, hasta(2), ["caja 1", "caja 2"])
    una(c.termina("cumplida") and c.fin.get("falta") == [] and c.fin.get("hecho") == ["caja 1", "caja 2"],
        "si el modelo cierra y no falta nada, es cumplida", c)
    c = Corrida(atender, hasta(1, texto="Guardé las dos cajas."), ["caja 1", "caja 2"])
    una(c.termina("derivada") and c.fin.get("falta") == ["caja 2"] and c.fin.get("hecho") == ["caja 1"],
        "si el modelo dice que cumplió y falta algo, es derivada, con lo hecho y lo que falta", c)
    c = Corrida(atender, hasta(1, texto="No pude."), ["caja 1"])
    una(c.termina("cumplida"), "si el modelo dice que no pudo y no falta nada, manda la base: cumplida", c)

    # Vueltas
    c = Corrida(atender, distintas, ["caja 1", "caja 9"], vueltas=5)
    una(c.termina("cortada", "vueltas") and c.llamadas == 5 and len(c.hecho) == 5,
        "con un tope de 5 vueltas, llama 5 veces al modelo, ejecuta lo de la quinta y corta", c)
    una(c.fin.get("hecho") == [f"caja {n}" for n in range(1, 6)] and c.fin.get("falta") == ["caja 9"],
        "al cortar, dice lo que quedó hecho y lo que falta", c)
    c = Corrida(atender, hasta(4), ["caja 4"], vueltas=5)
    una(c.termina("cumplida"), "una tarea que cierra justo en la quinta vuelta termina cumplida", c)
    c = Corrida(atender, hasta(5), ["caja 5"], vueltas=5)
    una(c.termina("cortada", "vueltas") and c.fin.get("falta") == [],
        "si corta antes de que el modelo cierre, es cortada aunque no falte nada", c)

    # Llamadas iguales
    c = Corrida(atender, lambda v: pide(v, "mirar_cajon", cajon="C2"), iguales=3)
    una(c.termina("cortada", "iguales") and len(c.hecho) == 3,
        "con un tope de 3 iguales, ejecuta 3 veces la misma llamada, aunque cambie el id, y corta", c)
    c = Corrida(atender, lambda v: pide(v, "mirar_cajon", cajon="C1" if v % 2 else "C2"), iguales=3)
    una(c.termina("cortada", "iguales") and len(c.hecho) == 6,
        "si alterna entre dos, cuenta el total de cada una y no las seguidas", c)
    c = Corrida(atender, lambda v: pide(v, "guardar", **({"cosa": "x", "en": "C1"} if v % 2 else {"en": "C1", "cosa": "x"})),
                iguales=3)
    una(c.termina("cortada", "iguales") and len(c.hecho) == 3,
        "los mismos argumentos en otro orden son la misma llamada", c)
    c = Corrida(atender, hasta(8, lambda v: pide(v, "guardar" if v % 2 else "mirar_cajon", cosa=f"n{(v + 1) // 2}")),
                ["n4"], iguales=1)
    una(c.termina("cumplida") and len(c.hecho) == 8,
        "otra herramienta u otros argumentos son otra llamada", c)

    # Segundos
    c = Corrida(atender, distintas, segundos=30)
    una(c.termina("cortada", "segundos") and c.llamadas == 3 and len(c.hecho) == 3,
        "con un tope de 30 segundos y vueltas de 10, no empieza la cuarta", c)
    c = Corrida(atender, distintas, segundos=27)
    una(c.termina("cortada", "segundos") and c.llamadas == 3 and len(c.hecho) == 2,
        "si el tiempo se acaba mientras el modelo contesta, no ejecuta lo que pidió", c)
    c = Corrida(atender, hasta(2), ["caja 2"], empieza=5000, segundos=60)
    una(c.termina("cumplida") and c.fin.get("segundos") == 28,
        "mide los segundos desde que empezó la corrida, no desde cero", c)

    # Costo
    c = Corrida(atender, distintas, costo=9)
    una(c.termina("cortada", "costo") and c.recibido == [1, 3, 5],
        "con un tope de costo de 9, gasta 1, 3 y 5 y corta antes de pasarse", c)
    c = Corrida(atender, distintas, costo=8)
    una(c.termina("cortada", "costo") and c.recibido == [1, 3],
        "si la llamada que sigue lo pasaría, no la hace", c)

    # Aviso
    c = Corrida(atender, distintas, aviso=0)
    una(c.termina("detenida") and c.llamadas == 0 and c.hecho == [],
        "si el aviso ya está al empezar, no llama al modelo", c)
    c = Corrida(atender, distintas, ["caja 3"], aviso=25)
    una(c.termina("detenida") and c.llamadas == 3 and len(c.hecho) == 2 and c.fin.get("falta") == ["caja 3"],
        "si el aviso llega mientras el modelo contesta, no ejecuta lo que pidió", c)
    c = Corrida(atender, distintas, aviso=29)
    una(c.termina("detenida") and c.llamadas == 3 and len(c.hecho) == 3,
        "si llega durante una acción, la acción termina y no hay otra vuelta", c)
    c = Corrida(atender, distintas, aviso=30, vueltas=3, segundos=30)
    una(c.termina("detenida"), "si coinciden el aviso y un tope, es detenida", c)

    # El ciclo sigue andando
    vistos = []

    def con_otra(vuelta):
        vistos.append(c2.ultimo)
        return pide(vuelta, "quemar", cosa="x") if vuelta == 1 else hasta(2)(vuelta)

    c2 = Corrida.__new__(Corrida)
    c2.__init__(atender, con_otra, ["caja 2"])
    resultados = [v.get("resultado") for v in vistos if isinstance(v, dict)][1:]
    una(c2.termina("cumplida") and len(resultados) == 2 and isinstance(resultados[0], dict) and "error" in resultados[0]
        and resultados[1] == {"numero": 1} and [c2.fin.get(k) for k in ("vueltas", "segundos", "costo")] == [3, 26, 9],
        "el modelo sigue recibiendo los resultados, y las cuentas dan lo que pasó", c2)


def comprobar_topes(atender, topes):
    # Los guiones y la mesa son los del laboratorio, no los de tu carpeta.
    sys.path.insert(0, str(LAB / "inicial"))
    import laboratorio
    import mesa

    def fin(caso, demora, solo=None):
        usados = topes if solo is None else {n: topes[n] if n == solo else float("inf") for n in NOMBRES}
        try:
            return laboratorio.correr(atender, caso, usados, demora=demora)["estado"]
        except laboratorio.CortaElLaboratorio:
            return "siguió"
        except Exception as error:
            return f"{type(error).__name__}: {error}"

    def mal(cortar, solo=None):
        casos = [(caso, 45, "cortada") for caso in cortar]
        casos += [("larga", 45, "cumplida"), ("espera", 45, "cumplida"), ("espera", 70, "cumplida")]
        salio = [(caso, demora, quiere, fin(caso, demora, solo)) for caso, demora, quiere in casos]
        return "; ".join(f"{caso}{' con demora 70' if demora == 70 else ''}: {es}"
                         for caso, demora, quiere, es in salio if es != quiere)

    with tempfile.TemporaryDirectory() as temporal:
        mesa.BASE = str(Path(temporal) / "mesa.db")
        tres = ["repite", "alterna", "avanza"]
        detalle = mal(tres)
        informar(not detalle, "tus topes juntos cortan tres casos y dejan terminar larga y espera", detalle)
        detalle = "; ".join(f"solo {n}: {m}" for n in ("vueltas", "segundos", "costo") for m in [mal(tres, n)] if m)
        informar(not detalle, "el de vueltas, el de segundos y el de costo, cada uno solo, también", detalle)
        detalle = mal(tres[:2], "iguales")
        informar(not detalle, "el de iguales, solo, corta repite y alterna y deja terminar larga y espera", detalle)


def cargar(carpeta, nombre, que):
    archivo = carpeta / f"{nombre}.py"
    if not archivo.is_file():
        sys.exit(f"No encuentro {nombre}.py en {carpeta}")
    especificacion = importlib.util.spec_from_file_location(f"tuyo_{nombre}", archivo)
    modulo = importlib.util.module_from_spec(especificacion)
    try:
        especificacion.loader.exec_module(modulo)
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"{nombre}.py no se puede cargar: {type(error).__name__}: {error}")
    if not hasattr(modulo, que):
        sys.exit(f"{nombre}.py no tiene {que}")
    return getattr(modulo, que)


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    atender = cargar(carpeta, "agente", "atender")
    topes = cargar(carpeta, "topes", "TOPES")
    if not (isinstance(topes, dict) and all(isinstance(topes.get(n), (int, float)) for n in NOMBRES)):
        sys.exit("TOPES tiene que tener un número en vueltas, iguales, segundos y costo")
    comprobar_atender(atender)
    comprobar_topes(atender, topes)
    assert hechas == TOTAL
    if fallas:
        sys.exit(f"\n{fallas} de {TOTAL} para revisar.")
    print(f"\nTodo bien: {TOTAL} de {TOTAL}.")


principal()
