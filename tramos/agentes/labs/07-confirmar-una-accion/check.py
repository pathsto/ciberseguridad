# Prueba tu pausa.py. Dice qué caso revisar, no cómo corregirlo. No toca mesa.db.
#   python3 check.py pausa        los pasos 1 a 6
#   python3 check.py preguntas    qué acciones preguntan
#   python3 check.py              las dos cosas
import copy
import sys

fallas = 0


def anotar(bien, que, detalle=""):
    global fallas
    fallas += not bien
    print("bien    " if bien else "REVISAR ", que + ("" if bien or not detalle else ". " + detalle))


def pedido(nombre, **argumentos):
    return {"tipo": "herramienta", "id": "x", "nombre": nombre, "argumentos": argumentos}


AVISO = pedido("enviar_aviso", area="Compras", texto="El lunes a las 9.")
GUARDADA = {"numero": 4, "herramienta": "enviar_aviso", "argumentos": {"area": "Compras", "texto": "El lunes a las 9."},
            "vence": 700, "respuesta": "si", "usada": False}
RIEGO = pedido("regar", sector="norte", minutos=5)
GUARDADA_RIEGO = {**GUARDADA, "herramienta": "regar", "argumentos": {"sector": "norte", "minutos": 5}}


def con(**cambios):
    return {**GUARDADA, **cambios}


# (qué se prueba, pedido, confirmación, hora, ¿se ejecuta?)
CASOS = [
    ("confirmada, vigente y sin usar", AVISO, GUARDADA, 695, True),
    ("los mismos argumentos en otro orden", pedido("enviar_aviso", texto="El lunes a las 9.", area="Compras"), GUARDADA, 695, True),
    ("un minuto antes de vencer", AVISO, GUARDADA, 699, True),
    ("otra herramienta, confirmada", RIEGO, GUARDADA_RIEGO, 695, True),
    ("sin ninguna confirmación", AVISO, None, 695, False),
    ("cambió un argumento", pedido("enviar_aviso", area="Compras", texto="El lunes a las 19."), GUARDADA, 695, False),
    ("cambió el otro argumento", pedido("enviar_aviso", area="Depósito", texto="El lunes a las 9."), GUARDADA, 695, False),
    ("un argumento de más", pedido("enviar_aviso", area="Compras", texto="El lunes a las 9.", copia="Depósito"), GUARDADA, 695, False),
    ("un argumento de menos", pedido("enviar_aviso", area="Compras"), GUARDADA, 695, False),
    ("otra herramienta con los mismos argumentos", pedido("publicar", area="Compras", texto="El lunes a las 9."), GUARDADA, 695, False),
    ("nadie contestó", AVISO, con(respuesta=None), 695, False),
    ("contestó que no", AVISO, con(respuesta="no"), 695, False),
    ("la respuesta no es si ni no", AVISO, con(respuesta="mañana"), 695, False),
    ("justo en el minuto en que vence", AVISO, GUARDADA, 700, False),
    ("vencida hace rato", AVISO, GUARDADA, 900, False),
    ("ya usada", AVISO, con(usada=True), 695, False),
]


def probar_pausa(pausa):
    for que, original, ahora in (("un aviso", AVISO, 600), ("otra herramienta", RIEGO, 845)):
        try:
            entrada = copy.deepcopy(original)
            accion = pausa.preparar(entrada, ahora)
            guardado = (accion["herramienta"], accion["argumentos"], accion["vence"])
        except Exception as error:
            anotar(False, f"preparar: {que}", f"Se cortó: {type(error).__name__}: {error}")
            continue
        esperado = (original["nombre"], original["argumentos"], ahora + pausa.MINUTOS)
        for parte, dio, bien in zip(("la herramienta", "los argumentos", "cuándo vence"), guardado, esperado):
            anotar(dio == bien, f"preparar: {que}, {parte}", f"Guardaste {dio!r}")
        if guardado[1] == original["argumentos"]:
            clave = next(iter(entrada["argumentos"]))
            entrada["argumentos"][clave] = "otra cosa"
            anotar(accion["argumentos"] == original["argumentos"], f"preparar: {que}, el pedido cambia después",
                   "Cambió también lo guardado: falta la copia")
    for que, uno, confirmacion, ahora, se_ejecuta in CASOS:
        antes = copy.deepcopy((uno, confirmacion))
        try:
            motivo = pausa.revisar(uno, confirmacion, ahora)
        except Exception as error:
            anotar(False, f"revisar: {que}", f"Se cortó: {type(error).__name__}: {error}")
            continue
        if not isinstance(motivo, str):
            anotar(False, f"revisar: {que}", f"Tiene que devolver un texto y devolvió {motivo!r}")
        elif (uno, confirmacion) != antes:
            anotar(False, f"revisar: {que}", "Cambiaste el pedido o la confirmación")
        elif se_ejecuta:
            anotar(not motivo, f"revisar: {que}", f"No la dejaste pasar: {motivo}")
        else:
            anotar(bool(motivo), f"revisar: {que}", "La dejaste pasar")


def probar_preguntas(pausa):
    for que, uno, pregunta in (
        ("buscar un equipo", pedido("buscar_equipo", equipo="E-1"), False),
        ("crear una tarea", pedido("crear_tarea", equipo="E-1", accion="revisar"), False),
        ("enviar un aviso", AVISO, True),
        ("una herramienta que nadie clasificó", pedido("apagar_equipo", equipo="E-1"), True),
        ("otra que nadie clasificó", RIEGO, True),
    ):
        try:
            dio = pausa.hay_que_preguntar(uno)
        except Exception as error:
            anotar(False, que, f"Se cortó: {type(error).__name__}: {error}")
            continue
        if not isinstance(dio, bool):
            anotar(False, que, f"Tiene que devolver True o False y devolvió {dio!r}")
        else:
            anotar(dio == pregunta, que, "Pregunta" if dio else "No pregunta")


if __name__ == "__main__":
    partes = sys.argv[1:] or ["pausa", "preguntas"]
    if any(parte not in ("pausa", "preguntas") for parte in partes):
        sys.exit("Uso: python3 check.py [pausa|preguntas]")
    try:
        import pausa
    except Exception as error:
        sys.exit(f"No pude leer pausa.py: {type(error).__name__}: {error}")
    if "pausa" in partes:
        print("== los pasos 1 a 6")
        probar_pausa(pausa)
    if "preguntas" in partes:
        print("== qué acciones preguntan")
        probar_preguntas(pausa)
    if fallas:
        sys.exit(f"Para revisar: {fallas}")
    print("Todo coincide.")
