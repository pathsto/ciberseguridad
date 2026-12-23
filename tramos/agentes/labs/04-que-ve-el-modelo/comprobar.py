"""Comprueba con_resumen, con_fijos y FIJOS de tu contexto.py.

Usa otra conversación, con mensajes de tamaño conocido, y al final la de la clase.
Lo que esté suelto en contexto.py, fuera de las funciones, también se ejecuta.
"""
import copy
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
LAB = Path(__file__).resolve().parent
TOPE = 145
fallas = 0
hechas = 0


def dice(rol, palabras, letra):
    """Un mensaje que ocupa exactamente esas palabras."""
    mensaje = {"rol": rol, "texto": " ".join([letra] * (palabras - 3))}
    if rol == "modelo":
        mensaje = {"rol": rol, "tipo": "respuesta", "texto": " ".join([letra] * (palabras - 5))}
    return mensaje


def par(id_, cajon):
    """Un pedido, que ocupa 11, y su resultado, que ocupa 7."""
    return [{"rol": "modelo", "tipo": "herramienta", "id": id_, "nombre": "mirar", "argumentos": {"cajon": cajon}},
            {"rol": "herramienta", "id": id_, "resultado": {"hay": "nada"}}]


# Tamaños: 10, 10, 20, (11 y 7), 10, 10, 20, (11 y 7), 10. En total, 126.
OTRA = [dice("reglas", 10, "a"), dice("persona", 10, "b"), dice("modelo", 20, "c"), *par("p1", "C1"),
        dice("modelo", 10, "d"), dice("persona", 10, "e"), dice("modelo", 20, "f"), *par("p2", "C2"),
        dice("modelo", 10, "g")]


def informar(bien, texto, nota=""):
    global fallas, hechas
    hechas += 1
    fallas += not bien
    print("bien " if bien else "FALLA", texto + (f" [{nota}]" if nota and not bien else ""), flush=True)


def llamar(funcion, *argumentos):
    """Devuelve lo que salió, o el error, sin cortar."""
    try:
        return funcion(*argumentos), None
    except Exception as error:
        return None, error


def numeros(armado, mensajes):
    if not isinstance(armado, list) or not all(m in mensajes for m in armado):
        return armado
    return [mensajes.index(m) + 1 for m in armado]


def espera(con_fijos, texto, casos):
    """Cada caso: mensajes, tope, fijos y los números que tienen que entrar."""
    nota = ""
    for mensajes, tope, fijos, esperado in casos:
        armado, error = llamar(con_fijos, copy.deepcopy(mensajes), tope, list(fijos))
        salio = f"{type(error).__name__}: {error}" if error else numeros(armado, mensajes)
        if salio != esperado and not nota:
            nota = f"con tope {tope} y fijos {fijos} esperaba {esperado} y salió {salio}"
    informar(not nota, texto, nota)


def comprobar(modulo):
    con_resumen, con_fijos = modulo.con_resumen, modulo.con_fijos

    armado, error = llamar(con_resumen, copy.deepcopy(OTRA), 33, "uno dos", 8)
    informar(armado == [{"rol": "resumen", "texto": "uno dos"}] + OTRA[8:],
             "con_resumen pone el resumen primero y después los mensajes que siguen",
             f"{type(error).__name__}: {error}" if error else "")
    _, error = llamar(con_resumen, copy.deepcopy(OTRA), 32, "uno dos", 8)
    informar(isinstance(error, ValueError), "con_resumen corta con ValueError si se pasa del tope")

    espera(con_fijos, "si entra todo, van todos los mensajes, en orden", [(OTRA, 126, [1], list(range(1, 12)))])
    espera(con_fijos, "lo fijo entra siempre, y lo que sobra es para lo más nuevo",
           [(OTRA, 67, [1, 2], [1, 2, 9, 10, 11]), (OTRA, 59, [1, 3], [1, 3, 9, 10, 11]), (OTRA, 30, [], [9, 10, 11])])
    espera(con_fijos, "si algo llega justo al tope, entra",
           [(OTRA, 68, [1, 2], [1, 2, 8, 9, 10, 11]), (OTRA, 50, [1, 2, 3], [1, 2, 3, 11])])
    espera(con_fijos, "cuando uno no entra, para: no lo saltea para meter otro más viejo",
           [(OTRA, 60, [1, 2], [1, 2, 9, 10, 11]), (OTRA, 45, [1], [1, 9, 10, 11])])
    espera(con_fijos, "un pedido y su resultado van juntos, aunque se haya fijado uno solo",
           [(OTRA, 45, [5], [4, 5, 11]), (OTRA, 45, [4], [4, 5, 11]), (OTRA, 27, [1], [1, 11])])
    espera(con_fijos, "el orden de fijos no importa, y ningún mensaje entra dos veces",
           [(OTRA, 60, [2, 1], [1, 2, 9, 10, 11]), (OTRA, 60, [11, 2, 1, 2], [1, 2, 9, 10, 11]),
            (OTRA, 45, [5, 4], [4, 5, 11])])
    espera(con_fijos, "el último grupo entra siempre, sea un pedido sin resultado o un par",
           [(OTRA[:9], 21, [1], [1, 9]), (OTRA[:10], 28, [1], [1, 9, 10])])
    errores = [llamar(con_fijos, copy.deepcopy(OTRA), tope, fijos)[1] for tope, fijos in ((49, [1, 2, 3]), (9, []))]
    informar(all(isinstance(e, ValueError) for e in errores),
             "si lo fijo y el último grupo no entran, corta con ValueError")
    original = copy.deepcopy(OTRA)
    fijos = [2, 1]
    llamar(con_fijos, original, 60, fijos)
    informar(original == OTRA and fijos == [2, 1], "no cambia la conversación guardada ni la lista de fijos")

    archivo = importlib.util.spec_from_file_location("control_del_lab", LAB / "inicial" / "control.py")
    control = importlib.util.module_from_spec(archivo)
    archivo.loader.exec_module(control)
    clase = json.loads((LAB / "inicial" / "conversacion.json").read_text(encoding="utf-8"))["mensajes"]
    armado, error = llamar(con_fijos, copy.deepcopy(clase), TOPE, getattr(modulo, "FIJOS", None))
    bien = isinstance(armado, list) and all(m in clase for m in armado)
    faltan = [que for que, cumple in control.controlar(armado, TOPE) if not cumple] if bien else ["no armó un contexto"]
    informar(not faltan, "con tus FIJOS, la conversación de la clase pasa los cuatro controles",
             f"{type(error).__name__}: {error}" if error else "; ".join(faltan))
    informar(bien and clase[0] in armado, "con tus FIJOS, las reglas siguen")


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    archivo = carpeta / "contexto.py"
    if not archivo.is_file():
        sys.exit(f"No encuentro contexto.py en {carpeta}")
    sys.path[:0] = [str(carpeta), str(LAB / "inicial")]
    especificacion = importlib.util.spec_from_file_location("contexto", archivo)
    modulo = importlib.util.module_from_spec(especificacion)
    try:
        especificacion.loader.exec_module(modulo)
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"contexto.py no se puede cargar: {type(error).__name__}: {error}")
    for nombre in ("con_resumen", "con_fijos"):
        if not callable(getattr(modulo, nombre, None)):
            sys.exit(f"contexto.py no tiene la función {nombre}")
    comprobar(modulo)
    if fallas:
        sys.exit(f"\n{fallas} de {hechas} para revisar.")
    print(f"\nTodo bien: {hechas} de {hechas}.")


principal()
