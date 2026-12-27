"""Prueba verificador.py con afirmaciones de otro lugar, inventado, que tienen que pasar o no.

No usa las catorce de la clase. Dice qué clase de caso falla, no cómo se arregla.
"""
import copy
import sys

from comun import COMPROBADA, PARA_REVISAR, RECHAZADA, armar

DIA = "2026-05-04T"


def evento(clave, hora, equipo, cuenta, resultado, **mas):
    return {"id": clave, "hora": f"{DIA}{hora}Z", "fuente": "accesos", "equipo": equipo, "cuenta": cuenta,
            "resultado": resultado, **mas}


DATOS = armar(
    [evento("V-1", "10:00:00", "puerta", "noe", "correcto", intentos=7),
     evento("V-2", "11:30:00", "caja", "noe", "fallido"),
     evento("V-3", "13:00:00", "puerta", "ema", "correcto")],
    [{"id": "T-1", "hora": f"{DIA}19:00:00Z", "herramienta": "padron", "pregunta": "caja", "responsable": "Noe"}],
    {"accesos": {"campos": ["cuenta", "resultado", "intentos"], "completa": {
        "puerta": [[f"{DIA}08:00:00Z", f"{DIA}12:00:00Z"], [f"{DIA}12:30:00Z", f"{DIA}18:00:00Z"]],
        "caja": [[f"{DIA}08:00:00Z", f"{DIA}18:00:00Z"]]}}},
)


def hecho(cita, campo, valor, texto="Un texto cualquiera."):
    return {"texto": texto, "tipo": "hecho", "evidencia": {"cita": cita, "campo": campo, "valor": valor}}


def ausencia(cuenta, equipos, desde, hasta):
    return {"texto": "Un texto cualquiera.", "tipo": "ausencia", "evidencia": {
        "fuente": "accesos", "busca": {"cuenta": cuenta}, "equipos": equipos.split(),
        "desde": f"{DIA}{desde}:00Z", "hasta": f"{DIA}{hasta}:00Z"}}


def deduccion(*apoya_en):
    return {"texto": "Un texto cualquiera.", "tipo": "deduccion", "evidencia": {"apoya_en": list(apoya_en)}}


CASOS = [
    ("hecho: un evento que existe y dice eso", COMPROBADA, hecho("V-1", "cuenta", "noe")),
    ("hecho: un valor que es un número", COMPROBADA, hecho("V-1", "intentos", 7)),
    ("hecho: una respuesta guardada que dice eso", COMPROBADA, hecho("T-1", "responsable", "Noe")),
    ("hecho: el id citado no existe", RECHAZADA, hecho("V-9", "cuenta", "noe")),
    ("hecho: la respuesta guardada dice otra cosa", RECHAZADA, hecho("T-1", "responsable", "Ema")),
    ("hecho: el valor es de otro evento", RECHAZADA, hecho("V-2", "resultado", "correcto")),
    ("hecho: el valor está en otro campo de ese evento", RECHAZADA, hecho("V-1", "resultado", "noe")),
    ("hecho: el registro no tiene ese campo", RECHAZADA, hecho("V-2", "intentos", None)),
    ("ausencia: cero filas y todo el período completo", COMPROBADA, ausencia("ema", "caja", "08:00", "18:00")),
    ("ausencia: dos equipos, los dos completos", COMPROBADA, ausencia("ema", "puerta caja", "09:00", "11:00")),
    ("ausencia: el período entra en el segundo tramo", COMPROBADA, ausencia("ema", "puerta", "12:30", "13:00")),
    ("ausencia: la consulta encuentra un evento", RECHAZADA, ausencia("noe", "caja", "08:00", "18:00")),
    ("ausencia: el evento está en el segundo equipo", RECHAZADA, ausencia("ema", "caja puerta", "12:30", "14:00")),
    ("ausencia: hay un hueco en el medio del período", RECHAZADA, ausencia("ema", "puerta", "11:00", "12:40")),
    ("ausencia: el período empieza antes que los datos", RECHAZADA, ausencia("ema", "puerta", "07:00", "09:00")),
    ("ausencia: el período termina después que los datos", RECHAZADA, ausencia("ema", "caja", "17:00", "19:00")),
    ("ausencia: el hueco está en el primer equipo", RECHAZADA, ausencia("ema", "puerta caja", "11:50", "12:20")),
    ("ausencia: el hueco está en el segundo equipo", RECHAZADA, ausencia("ema", "caja puerta", "11:50", "12:20")),
    ("ausencia: ese equipo nunca mandó nada", RECHAZADA, ausencia("ema", "tablet", "09:00", "11:00")),
    ("deducción: se apoya en algo comprobado", PARA_REVISAR, deduccion("A-01")),
    ("deducción: se apoya en algo que no existe", PARA_REVISAR, deduccion("A-99")),
    ("forma: un tipo que no es de los tres", RECHAZADA, {**hecho("V-1", "cuenta", "noe"), "tipo": "certeza"}),
]


def principal():
    try:
        from verificador import redactar, revisar
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"verificador.py no se puede cargar: {type(error).__name__}: {error}")

    fallas = 0

    def informar(nombre, prueba):
        nonlocal fallas
        try:
            problema = prueba()
        except Exception as error:
            problema = f"se cortó con {type(error).__name__}: {error}"
        fallas += bool(problema)
        print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))

    def estado_de(afirmacion):
        resultado = revisar(copy.deepcopy(afirmacion), copy.deepcopy(DATOS))
        if not isinstance(resultado, (tuple, list)) or len(resultado) != 2:
            raise ValueError("revisar tiene que devolver dos cosas, el estado y el motivo")
        return resultado

    def caso(espera, afirmacion):
        estado, motivo = estado_de(afirmacion)
        if estado != espera:
            return f"dio «{estado}» y tenía que dar «{espera}»"
        if estado == RECHAZADA and not (isinstance(motivo, str) and motivo.strip()):
            return "rechaza sin decir el motivo"
        return ""

    def texto(cita, campo, valor):
        uno = redactar(hecho(cita, campo, valor), copy.deepcopy(DATOS))
        otro = redactar(hecho(cita, campo, valor, "ZORZAL"), copy.deepcopy(DATOS))
        faltan = [str(p) for p in (cita, campo, valor) if str(p) not in uno]
        if faltan:
            return "no aparece: " + ", ".join(faltan)
        return "" if uno == otro else "cambia con lo que escribió el agente"

    for nombre, espera, afirmacion in CASOS:
        informar(nombre, lambda: caso(espera, afirmacion))
    informar("texto de un hecho: trae la cita, el campo y el valor, y nada del agente",
             lambda: texto("V-1", "intentos", 7) or texto("T-1", "responsable", "Noe"))

    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Mirá qué tiene de distinto el primer caso que falla.")
    print("\nTodo bien. Esto prueba la evidencia: no dice si el texto del agente es cierto ni si una deducción se sostiene.")


if __name__ == "__main__":
    principal()
