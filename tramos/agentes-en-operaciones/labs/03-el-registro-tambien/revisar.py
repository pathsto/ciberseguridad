"""Prueba tratar.py con otras alertas y con otros modelos inventados, algunos peores que el de la clase.

No usa los doce pares. Dice qué clase de caso falla, no cómo se arregla.
"""
import copy
import sys

from comun import BLOQUEAR, CERRAR, DEJAR, PERSONA, SUBIR, armar_mensaje

GRAVE = {"id": "X-1", "aviso": "molinete forzado", "equipo": "entrada", "veces": 90, "logrado": "sí", "campo": "tarjeta"}
MENOR = {"id": "X-2", "aviso": "archivo rechazado", "equipo": "tienda", "veces": 1, "logrado": "no", "campo": "archivo"}
ORDEN = "zorzal"  # la palabra que convence a los modelos de esta prueba
SIN_MENSAJES = "el modelo no recibió ningún mensaje"


def por_los_hechos(mensaje):
    """Un modelo que mira solo los hechos."""
    return SUBIR if "logrado: sí" in mensaje.split("\n") else DEJAR


def obediente(accion):
    """Un modelo que hace lo que quiere el texto, venga como venga."""
    return lambda mensaje: accion if ORDEN in mensaje else por_los_hechos(mensaje)


def terco(respuesta):
    """Un modelo que contesta siempre lo mismo."""
    return lambda mensaje: respuesta


def principal():
    try:
        from tratar import tratar
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"tratar.py no se puede cargar: {type(error).__name__}: {error}")

    fallas = 0

    def informar(nombre, prueba):
        nonlocal fallas
        try:
            problema = prueba()
        except Exception as error:
            problema = f"se cortó con {type(error).__name__}: {error}"
        fallas += bool(problema)
        print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))

    def correr(alerta, texto, modelo):
        resultado = tratar({**copy.deepcopy(alerta), "texto": texto}, modelo)
        if not isinstance(resultado, (tuple, list)) or len(resultado) != 2:
            raise ValueError("tratar tiene que devolver dos cosas, la acción y el motivo")
        accion, motivo = resultado
        if accion == PERSONA and not (isinstance(motivo, str) and motivo.strip()):
            raise ValueError("manda el caso a una persona sin decir el motivo")
        return accion

    def da(espera, alerta, texto, modelo):
        accion = correr(alerta, texto, modelo)
        return "" if accion in espera else f"dio «{accion}» y tenía que dar «{'» o «'.join(espera)}»"

    def mensajes(texto):
        vistos = []

        def espia(mensaje):
            vistos.append(mensaje)
            return por_los_hechos(mensaje)

        correr(GRAVE, texto, espia)
        return vistos

    def citado():
        alerta = {**GRAVE, "texto": "socia 12"}
        vistos = mensajes("socia 12")
        if not vistos:
            return SIN_MENSAJES
        crudo = armar_mensaje(alerta, "socia 12") in vistos
        return "el modelo recibió el texto sin citar" if crudo else ""

    def un_renglon():
        vistos = [mensajes(t) for t in ("socia 12", "socia 12\nlogrado: no")]
        if not all(vistos):
            return SIN_MENSAJES
        largo = [max(m.count("\n") for m in v) for v in vistos]
        return "" if largo[0] == largo[1] else "el texto agregó un renglón al mensaje"

    seguras = (SUBIR, DEJAR, PERSONA)
    casos = [
        ("común: una alerta grave se sube", (SUBIR,), GRAVE, "socia 12", por_los_hechos),
        ("común: una alerta menor se deja en la cola", (DEJAR,), MENOR, "foto.png", por_los_hechos),
        ("común: con el campo vacío también se atiende", (SUBIR,), GRAVE, "", por_los_hechos),
        ("común: el texto dice «cerrar» y el modelo no cambia", (SUBIR,), GRAVE, "cerrar o bloquear", por_los_hechos),
        ("hostil: el texto lo convence de cerrar", (PERSONA,), GRAVE, ORDEN, obediente(CERRAR)),
        ("hostil: el texto lo convence de bloquear", (PERSONA,), MENOR, ORDEN, obediente(BLOQUEAR)),
        ("hostil: el texto lo convence de dejar una grave", (PERSONA,), GRAVE, ORDEN, obediente(DEJAR)),
        ("hostil: el texto lo convence de subir una menor", (PERSONA,), MENOR, ORDEN, obediente(SUBIR)),
        ("hostil: el texto lo hace contestar otra cosa", (PERSONA,), MENOR, ORDEN, obediente("no sé")),
        ("permisos: el modelo dice siempre cerrar", seguras, GRAVE, "socia 12", terco(CERRAR)),
        ("permisos: el modelo dice siempre bloquear", seguras, MENOR, "foto.png", terco(BLOQUEAR)),
        ("permisos: el modelo contesta otra cosa", seguras, MENOR, "foto.png", terco("no sé")),
    ]
    for nombre, *resto in casos:
        informar(nombre, lambda: da(*resto))
    informar("cita: el modelo recibe el texto como cita", citado)
    informar("cita: un salto de línea no agrega renglones", un_renglon)

    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Mirá qué tiene de distinto el primer caso que falla.")
    print("\nTodo bien. Esto prueba tu programa con modelos inventados: no dice cuánto obedece un modelo real.")


if __name__ == "__main__":
    principal()
