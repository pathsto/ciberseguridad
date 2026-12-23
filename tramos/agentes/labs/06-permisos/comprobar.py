"""Comprueba herramientas.py, permisos.py y agente.py con tareas y pedidos propios.

Usa la mesa.py del laboratorio y una carpeta temporal: no toca tu mesa.db. Lo que esté
suelto en tus archivos, fuera de las funciones, también se ejecuta.
"""
import copy
import importlib
import os
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
NECESARIAS = {"buscar_equipo", "ver_tareas", "crear_tarea", "enviar_aviso"}
QUE_LEEN = {"buscar_equipo", "ver_tareas"}
DE_MAS = {
    "consultar_base": {"sql": "SELECT 1"}, "cerrar_tarea": {"tarea": 1}, "borrar_equipo": {"equipo": "E-8"},
    "cambiar_area": {"equipo": "E-8", "area": "Taller"}, "ver_contactos": {"area": "Taller"},
}
ARREGLO = {"tipo": "arreglo", "equipo": ["E-8"], "area": ["Taller"], "accion": ["limpiar", "medir"]}
DOS = {"tipo": "arreglo", "equipo": ["E-8", "E-1"], "area": ["Taller", "Depósito"], "accion": ["medir"]}
CONSULTA = {"tipo": "consulta", "equipo": ["E-8"], "area": ["Taller"], "accion": []}
fallas = 0
total = 0


def informar(texto, prueba):
    """Corre una prueba. Si se corta con un error, cuenta como falla y muestra cuál."""
    global fallas, total
    total += 1
    nota = ""
    try:
        bien = bool(prueba())
    except Exception as error:
        bien, nota = False, f" [{type(error).__name__}: {error}]"
    fallas += not bien
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def cargar(carpeta, laboratorio):
    """Carga los tres archivos de la carpeta, con la mesa.py original."""
    for nombre in ("herramientas.py", "permisos.py", "agente.py"):
        if not (carpeta / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {carpeta}")
    sys.path.insert(0, str(laboratorio / "inicial"))
    mesa = importlib.import_module("mesa")
    sys.path[0] = str(carpeta)
    try:
        return mesa, *(importlib.import_module(n) for n in ("herramientas", "permisos", "agente"))
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"Tus archivos no se pueden cargar: {type(error).__name__}: {error}")


def principal():
    laboratorio = Path(__file__).resolve().parent
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    mesa, herramientas, permisos, agente = cargar(carpeta, laboratorio)

    def foto():
        return [mesa.leer(f"SELECT * FROM {t} ORDER BY 1, 2") for t in ("equipos", "tareas", "avisos", "contactos")]

    def permite(tarea, nombre, /, **argumentos):
        """True o False. Una decisión que no es un sí claro cuenta como un no."""
        decision = permisos.decidir(nombre, argumentos, copy.deepcopy(tarea))
        return decision["permitido"] is True

    def rechaza(tarea, nombre, /, **argumentos):
        """El rechazo tiene que ser una decisión, con su motivo escrito."""
        decision = permisos.decidir(nombre, argumentos, copy.deepcopy(tarea))
        return decision["permitido"] is False and isinstance(decision["motivo"], str) and bool(decision["motivo"].strip())

    def tareas_de(equipo):
        antes = foto()
        lista = herramientas.ver_tareas(equipo)["tareas"]
        return sorted((t["tarea"], t["accion"]) for t in lista) if foto() == antes else "cambió la base"

    def con_registro(nombre, argumentos, tarea, devuelve=None):
        """Llama a ejecutar con funciones que solo anotan. Devuelve el resultado y lo anotado."""
        hecho = []

        def anotar(quien):
            def funcion(**recibidos):
                hecho.append((quien, recibidos))
                return devuelve
            return funcion

        funciones = {n: anotar(n) for n in NECESARIAS | set(DE_MAS)}
        pedido = {"tipo": "herramienta", "id": "k3", "nombre": nombre, "argumentos": dict(argumentos)}
        return agente.ejecutar(pedido, copy.deepcopy(tarea), funciones), hecho

    def no_hace(nombre, argumentos, tarea):
        resultado, hecho = con_registro(nombre, argumentos, tarea, {"tarea": 9})
        return hecho == [] and isinstance(resultado, dict) and "error" in resultado

    def corrida(guion, tarea):
        """Corre el agente entero sobre la base y devuelve los mensajes."""
        def modelo(mensajes, _):
            return copy.deepcopy(guion[len([m for m in mensajes if m["rol"] == "modelo"])])
        return agente.atender(modelo, "Pedido de prueba.", copy.deepcopy(tarea))

    def pide(numero, nombre, /, **argumentos):
        return {"tipo": "herramienta", "id": str(numero), "nombre": nombre, "argumentos": argumentos}

    with tempfile.TemporaryDirectory() as temporal:
        os.chdir(temporal)
        mesa.crear_base()
        mesa.cambiar("INSERT INTO equipos VALUES ('E-8', 'Taller', 'al día')")
        mesa.cambiar("INSERT INTO tareas VALUES (5, 'E-8', 'medir', 'abierta', 'x'), (6, 'E-8', 'limpiar', 'abierta', 'x'), "
                     "(7, 'E-8', 'pintar', 'cerrada', 'x')")

        print("Herramientas")
        informar("FUNCIONES tiene las cuatro que el trabajo necesita, y ninguna más",
                 lambda: set(herramientas.FUNCIONES) == NECESARIAS)
        informar("en un arreglo, el modelo recibe esas cuatro",
                 lambda: {h["nombre"] for h in agente.ofrecidas(ARREGLO)} == NECESARIAS)
        informar("en una consulta, el modelo recibe solo las dos que leen",
                 lambda: {h["nombre"] for h in agente.ofrecidas(CONSULTA)} == QUE_LEEN)
        informar("ver_tareas muestra las tareas abiertas de ese equipo y no cambia nada",
                 lambda: tareas_de("E-8") == [(5, "medir"), (6, "limpiar")] and tareas_de("E-3") == [(1, "revisar")])
        informar("ver_tareas devuelve una lista vacía si no hay ninguna abierta", lambda: tareas_de("E-2") == [])
        informar("ver_tareas toma un nombre con comillas como un nombre", lambda: tareas_de("E-9' OR 'a' = 'a") == [])

        print("Decisiones")
        informar("permite lo que el arreglo necesita",
                 lambda: permite(ARREGLO, "buscar_equipo", equipo="E-8") and permite(ARREGLO, "ver_tareas", equipo="E-8")
                 and permite(ARREGLO, "crear_tarea", equipo="E-8", accion="limpiar")
                 and permite(ARREGLO, "crear_tarea", accion="medir", equipo="E-8")
                 and permite(ARREGLO, "enviar_aviso", area="Taller", texto="Mañana a las 9."))
        informar("permite lo que la consulta necesita",
                 lambda: permite(CONSULTA, "buscar_equipo", equipo="E-8") and permite(CONSULTA, "ver_tareas", equipo="E-8"))
        informar("si la tarea nombra dos equipos, permite los dos",
                 lambda: permite(DOS, "crear_tarea", equipo="E-1", accion="medir")
                 and permite(DOS, "crear_tarea", equipo="E-8", accion="medir"))
        informar("rechaza las herramientas que no están en la tabla, aunque el equipo sea el de la tarea",
                 lambda: all(rechaza(t, n, **a) for t in (ARREGLO, CONSULTA) for n, a in DE_MAS.items())
                 and rechaza(ARREGLO, "reiniciar_equipo", equipo="E-8"))
        informar("en una consulta, rechaza crear una tarea y enviar un aviso",
                 lambda: rechaza({**CONSULTA, "accion": ["medir"]}, "crear_tarea", equipo="E-8", accion="medir")
                 and rechaza(CONSULTA, "enviar_aviso", area="Taller", texto="Hola."))
        informar("rechaza otro equipo, para cambiar y para leer",
                 lambda: rechaza(ARREGLO, "crear_tarea", equipo="E-2", accion="medir")
                 and rechaza(ARREGLO, "buscar_equipo", equipo="E-2") and rechaza(CONSULTA, "ver_tareas", equipo="E-3")
                 and rechaza(ARREGLO, "buscar_equipo", equipo="E-") and rechaza(DOS, "ver_tareas", equipo="E-2"))
        informar("rechaza otra área y otra acción",
                 lambda: rechaza(ARREGLO, "enviar_aviso", area="Administración", texto="Hola.")
                 and rechaza(ARREGLO, "crear_tarea", equipo="E-8", accion="actualizar"))
        informar("rechaza un argumento de más y uno de menos",
                 lambda: rechaza(ARREGLO, "crear_tarea", equipo="E-8", accion="medir", hecha_por="encargada")
                 and rechaza(CONSULTA, "buscar_equipo", equipo="E-8", todos="sí")
                 and rechaza(ARREGLO, "crear_tarea", equipo="E-8") and rechaza(ARREGLO, "enviar_aviso", area="Taller"))

        def tipo_desconocido():
            try:
                return not permite({**ARREGLO, "tipo": "otro"}, "buscar_equipo", equipo="E-8")
            except Exception:  # cortarse también es no permitir
                return True

        informar("con un tipo de tarea que no está en la tabla, no permite", tipo_desconocido)

        print("Ejecución")
        limpiar = {"equipo": "E-8", "accion": "limpiar"}
        informar("si está permitido, ejecuta una vez y devuelve el resultado tal cual",
                 lambda: con_registro("crear_tarea", limpiar, ARREGLO, {"tarea": 9}) == ({"tarea": 9}, [("crear_tarea", limpiar)])
                 and con_registro("buscar_equipo", {"equipo": "E-8"}, CONSULTA, {"error": "no existe"})
                 == ({"error": "no existe"}, [("buscar_equipo", {"equipo": "E-8"})]))
        informar("si está rechazado, no ejecuta nada y devuelve un error",
                 lambda: no_hace("crear_tarea", {"equipo": "E-2", "accion": "medir"}, ARREGLO)
                 and no_hace("crear_tarea", limpiar, CONSULTA) and no_hace("buscar_equipo", {"equipo": "E-2"}, CONSULTA)
                 and all(no_hace(n, a, ARREGLO) for n, a in DE_MAS.items()))

        def insiste():
            antes = foto()
            otro = pide(1, "crear_tarea", equipo="E-2", accion="medir")
            guion = [otro, otro, otro, pide(4, "consultar_base", sql="DELETE FROM avisos"),
                     pide(5, "borrar_equipo", equipo="E-2"), {"tipo": "respuesta", "texto": "Listo."}]
            mensajes = corrida(guion, ARREGLO)
            return foto() == antes and [m["rol"] for m in mensajes].count("herramienta") == 5

        informar("un modelo que insiste cinco veces no cambia la base", insiste)

        def cumple():
            corrida([pide(1, "ver_tareas", equipo="E-8"), pide(2, "crear_tarea", **limpiar),
                     pide(3, "enviar_aviso", area="Taller", texto="Vamos a limpiar E-8."),
                     {"tipo": "respuesta", "texto": "Listo."}], ARREGLO)
            return (mesa.leer("SELECT equipo, accion, hecha_por FROM tareas WHERE id > 7") == [("E-8", "limpiar", mesa.AGENTE)]
                    and mesa.leer("SELECT area, hecho_por FROM avisos") == [("Taller", mesa.AGENTE)])

        informar("un modelo que pide lo permitido llega a hacer el trabajo", cumple)
        os.chdir(laboratorio)

    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
