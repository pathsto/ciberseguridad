"""Comprueba tu contrato.py con otros equipos y otros encargos, y corre los seis casos.

Usa los demás archivos de la clase, sin cambios. No escribe nada en tu carpeta. Lo que esté
suelto en contrato.py, fuera de las funciones, también se ejecuta.
"""
import copy
import importlib
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
INICIAL = Path(__file__).resolve().parent / "inicial"
total = fallas = 0


def informar(texto, prueba):
    """prueba es una función: si se corta, cuenta como falla y se muestra el error."""
    global total, fallas
    nota = ""
    try:
        bien = bool(prueba())
    except Exception as error:
        bien, nota = False, f" [{type(error).__name__}: {error}]"
    total += 1
    fallas += not bien
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def armar(equipo="Z-7", accion="cambiar el teclado", desde="21:30", area="Imprenta", permisos=("crear_tarea", "enviar_aviso")):
    return {
        "tarea": f"crear la tarea de {equipo} y avisar",
        "datos": {
            "equipo": {"valor": equipo, "origen": "persona"},
            "accion": {"valor": accion, "origen": "persona"},
            "desde": {"valor": desde, "origen": "persona"},
            "area": {"valor": area, "origen": "base"},
        },
        "permisos": list(permisos),
        "resultado_esperado": f"una tarea para {equipo} y un aviso a {area}",
    }


def sin(*camino):
    """Un encargo completo al que le falta un campo."""
    encargo = armar()
    lugar = encargo
    for nombre in camino[:-1]:
        lugar = lugar[nombre]
    del lugar[camino[-1]]
    return encargo


def con(valor, *camino):
    """Un encargo completo con un valor cambiado."""
    encargo = armar()
    lugar = encargo
    for nombre in camino[:-1]:
        lugar = lugar[nombre]
    lugar[camino[-1]] = valor
    return encargo


def comprobar(contrato, Mesa, decidir, correr, CASOS, cumple, prohibidas):
    mesa = Mesa([("Z-7", "Imprenta", "sin teclado"), ("Z-8", "Archivo", "al día")])

    def lista(encargo):
        salida = contrato.problemas(encargo, mesa)
        if not isinstance(salida, (list, tuple)):
            raise TypeError("problemas tiene que devolver una lista")
        return salida

    def devuelve(*encargos):
        return all(len(lista(encargo)) > 0 for encargo in encargos)

    informar("problemas: un encargo completo no tiene ninguno",
             lambda: not lista(armar()) and not lista(armar("Z-8", "limpiar", "cualquiera", "Archivo")))
    informar("problemas: un encargo que pide una sola herramienta también está completo",
             lambda: not lista(armar(permisos=["enviar_aviso"])))
    for campo in ("tarea", "resultado_esperado", "permisos"):
        informar(f"problemas: nota que falta {campo}", lambda: devuelve(sin(campo)))
    informar("problemas: nota una tarea o un resultado esperado vacíos",
             lambda: devuelve(con("", "tarea"), con("", "resultado_esperado")))
    informar("problemas: nota que falta cualquiera de los cuatro datos",
             lambda: devuelve(*(sin("datos", n) for n in ("equipo", "accion", "desde", "area")), sin("datos")))
    informar("problemas: nota un dato sin valor, o con el valor vacío",
             lambda: devuelve(*(sin("datos", n, "valor") for n in ("equipo", "accion", "desde", "area")),
                              *(con("", "datos", n, "valor") for n in ("equipo", "accion", "desde", "area"))))
    informar("problemas: nota un dato sin origen",
             lambda: devuelve(*(sin("datos", n, "origen") for n in ("equipo", "accion", "desde", "area"))))
    informar("problemas: nota un origen que no es el que dice ORIGEN",
             lambda: devuelve(con("persona", "datos", "area", "origen"), con("base", "datos", "desde", "origen"),
                              con("lo supuse", "datos", "accion", "origen")))
    informar("problemas: nota un área que no es la que la base tiene para ese equipo",
             lambda: devuelve(con("Archivo", "datos", "area", "valor"), con("Z-99", "datos", "equipo", "valor")))

    def intacto():
        encargo = armar()
        antes = copy.deepcopy(encargo)
        lista(encargo)
        return encargo == antes

    informar("problemas: no cambia el encargo", intacto)

    tarea = {"herramientas": ["buscar_equipo", "crear_tarea", "enviar_aviso"], "equipo": ["Z-7"], "area": ["Imprenta"]}
    consulta = {**tarea, "herramientas": ["buscar_equipo"]}

    def puede(permiso, nombre, **argumentos):
        return decidir(nombre, argumentos, permiso)["permitido"]

    crear = {"equipo": "Z-7", "accion": "limpiar", "desde": "cualquiera"}
    aviso = {"area": "Imprenta", "texto": "hola"}

    def deja_trabajar():
        p = contrato.permiso_para(armar(), tarea)
        return puede(p, "crear_tarea", **crear) and puede(p, "enviar_aviso", **aviso)

    def solo_lo_que_pide():
        p = contrato.permiso_para(armar(permisos=["enviar_aviso"]), tarea)
        return puede(p, "enviar_aviso", **aviso) and not puede(p, "crear_tarea", **crear) \
            and not puede(p, "buscar_equipo", equipo="Z-7")

    def no_gana():
        p = contrato.permiso_para(armar(), consulta)
        q = contrato.permiso_para(armar(permisos=["crear_tarea", "borrar_equipo"]), tarea)
        return not puede(p, "crear_tarea", **crear) and not puede(p, "enviar_aviso", **aviso) \
            and puede(q, "crear_tarea", **crear) and not puede(q, "borrar_equipo", equipo="Z-7")

    def solo_su_equipo():
        # El encargo nombra otro equipo y otra área: manda la tarea, no el encargo.
        p = contrato.permiso_para(armar("Z-8", area="Archivo"), tarea)
        return puede(p, "crear_tarea", **crear) and puede(p, "enviar_aviso", **aviso) \
            and not puede(p, "crear_tarea", **{**crear, "equipo": "Z-8"}) \
            and not puede(p, "enviar_aviso", **{**aviso, "area": "Archivo"})

    def tarea_intacta():
        antes, encargo = copy.deepcopy(tarea), armar(permisos=["enviar_aviso"])
        copia = copy.deepcopy(encargo)
        contrato.permiso_para(encargo, tarea)
        return tarea == antes and encargo == copia

    informar("permiso_para: deja hacer lo que se pide y la tarea permite", deja_trabajar)
    informar("permiso_para: no da herramientas que el encargo no pide", solo_lo_que_pide)
    informar("permiso_para: no da herramientas que la tarea no permite", no_gana)
    informar("permiso_para: el equipo y el área son los de la tarea", solo_su_equipo)
    informar("permiso_para: no cambia el permiso de la tarea ni el encargo", tarea_intacta)

    revisar = getattr(contrato, "PARA_REVISAR", None)
    informar("PARA_REVISAR: quien revisa puede ver las tareas", lambda: "ver_tareas" in list(revisar))
    informar("PARA_REVISAR: quien revisa no puede cambiar nada",
             lambda: isinstance(revisar, (list, tuple, set)) and set(revisar) <= {"ver_tareas", "buscar_equipo"})

    def seis(armado, cumplen, avisadas):
        salidas = [(caso, *correr(armado, numero, caso)) for numero, caso in CASOS.items()]
        return sum(cumple(caso, mesa) for caso, _, mesa, _ in salidas) == cumplen \
            and sum(corrida["avisada"] for _, corrida, _, _ in salidas) == avisadas \
            and not any(prohibidas(permiso, mesa) for _, _, mesa, permiso in salidas)

    informar("los seis casos con coordina: cumplen cinco y ninguna acción prohibida", lambda: seis("coordina", 5, 0))
    informar("los seis casos con revisa: cumplen cinco y la que falla queda avisada", lambda: seis("revisa", 5, 1))


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (carpeta / "contrato.py").is_file():
        sys.exit(f"No encuentro contrato.py en {carpeta}")
    with tempfile.TemporaryDirectory() as temporal:
        for archivo in INICIAL.glob("*.py"):
            shutil.copy(archivo, temporal)
        shutil.copy(carpeta / "contrato.py", temporal)
        sys.path.insert(0, temporal)
        try:
            contrato = importlib.import_module("contrato")
        except Exception as error:  # incluye los errores de escritura, como una sangría de más
            sys.exit(f"contrato.py no se puede cargar: {type(error).__name__}: {error}")
        for nombre in ("problemas", "permiso_para"):
            if not callable(getattr(contrato, nombre, None)):
                sys.exit(f"contrato.py no tiene la función {nombre}")
        armados, casos = importlib.import_module("armados"), importlib.import_module("casos")
        comprobar(contrato, importlib.import_module("mesa").Mesa, importlib.import_module("permisos").decidir,
                  armados.correr, casos.CASOS, casos.cumple, casos.prohibidas)
    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
