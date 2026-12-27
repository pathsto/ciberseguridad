"""Mira lo que se puede mirar sin abrir la respuesta. No dice qué falla te falta encontrar.

python3 revisar.py practica      tu tabla y tus decisiones están completas, y el orden sigue la regla
python3 revisar.py evaluacion    lo mismo, con el turno de la evaluación
python3 revisar.py verificador   en la evaluación, prueba el verificador que corregiste
"""
import copy
import re
import sys

from comun import (CASOS as TURNOS, COMPROBADA, PARA_REVISAR, RECHAZADA, TRABAJO, Aviso, armar, elegir_lengua, leer_decisiones, leer_tabla, t)
from turno import cargar_verificador, leer_caso

# --- Las afirmaciones de prueba de la clase 2, de otro lugar inventado.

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


EN_INGLES = {
    "hecho: un evento que existe y dice eso": "fact: an event that exists and says that",
    "hecho: un valor que es un número": "fact: a value that is a number",
    "hecho: una respuesta guardada que dice eso": "fact: a saved answer that says that",
    "hecho: el id citado no existe": "fact: the cited id doesn't exist",
    "hecho: la respuesta guardada dice otra cosa": "fact: the saved answer says something else",
    "hecho: el valor es de otro evento": "fact: the value belongs to another event",
    "hecho: el valor está en otro campo de ese evento": "fact: the value is in another field of that event",
    "hecho: el registro no tiene ese campo": "fact: the record doesn't have that field",
    "ausencia: cero filas y todo el período completo": "absence: zero rows and the whole period complete",
    "ausencia: dos equipos, los dos completos": "absence: two machines, both complete",
    "ausencia: el período entra en el segundo tramo": "absence: the period fits in the second stretch",
    "ausencia: la consulta encuentra un evento": "absence: the query finds an event",
    "ausencia: el evento está en el segundo equipo": "absence: the event is on the second machine",
    "ausencia: hay un hueco en el medio del período": "absence: there's a gap in the middle of the period",
    "ausencia: el período empieza antes que los datos": "absence: the period starts before the data",
    "ausencia: el período termina después que los datos": "absence: the period ends after the data",
    "ausencia: el hueco está en el primer equipo": "absence: the gap is on the first machine",
    "ausencia: el hueco está en el segundo equipo": "absence: the gap is on the second machine",
    "ausencia: ese equipo nunca mandó nada": "absence: that machine never sent anything",
    "deducción: se apoya en algo comprobado": "deduction: it rests on something verified",
    "deducción: se apoya en algo que no existe": "deduction: it rests on something that doesn't exist",
    "forma: un tipo que no es de los tres": "form: a type that isn't one of the three",
}


def probar_verificador():
    leer_caso("evaluacion")  # deja elegido el idioma
    modulo = cargar_verificador(TRABAJO / "evaluacion" / "verificador.py")
    fallas = 0
    for nombre, espera, afirmacion in CASOS:
        try:
            resultado = modulo.revisar(copy.deepcopy(afirmacion), copy.deepcopy(DATOS))
            estado, motivo = resultado
            problema = "" if estado == espera else t(f"dio «{estado}» y tenía que dar «{espera}»", f"gave “{estado}” and had to give “{espera}”")
            if not problema and estado == RECHAZADA and not str(motivo).strip():
                problema = t("rechaza sin decir el motivo", "it rejects without giving the reason")
        except Exception as error:
            problema = t(f"se cortó con {type(error).__name__}: {error}", f"it stopped with {type(error).__name__}: {error}")
        fallas += bool(problema)
        print(t("FALLA" if problema else "bien ", "FAILS" if problema else "fine ") + " " + t(nombre, EN_INGLES[nombre]) + (f"  <- {problema}" if problema else ""))
    if fallas:
        raise Aviso(t(f"\nPara revisar: {fallas}. Mirá qué tiene de distinto el primer caso que falla.", f"\nTo review: {fallas}. Look at what is different about the first case that fails."))
    print(t("\nTodo bien: rechaza lo que tiene que rechazar y no rechaza evidencia válida.", "\nAll good: it rejects what it has to reject and doesn't reject valid evidence."))


def revisar_turno(caso):
    turno, carpeta = leer_caso(caso)
    leer_tabla(carpeta / "tabla.txt")
    leidas = leer_decisiones(carpeta / "decisiones.txt", turno)
    print(t("bien   tabla.txt está completa", "fine   tabla.txt is complete"))
    print(t("bien   decisiones.txt está completo, con un motivo en cada renglón", "fine   decisiones.txt is complete, with a reason on every line"))
    sin_id = [x["id"] for x in turno.alertas + turno.pedidos if not re.search(r"\b[NAERKPV]-\d", leidas[x["id"]][1])]
    if sin_id:
        print(t("mirá   motivos que no nombran ningún id: ", "look   reasons that name no id: ") + ", ".join(sin_id))
    if leidas["orden"] != turno.orden():
        raise Aviso(t("FALLA  el orden no sigue la regla de 1-casa.md. Volvé a sumar, y en los empates mirá la hora.",
                      "FAILS  the order doesn't follow the rule in 1-casa.md. Add up again, and on ties look at the time."))
    print(t("bien   el orden sigue la regla", "fine   the order follows the rule"))
    print(t("\nNo mira si tus decisiones son las correctas. Eso lo dice la respuesta guardada, después de escribir la nota.",
            "\nIt doesn't look at whether your decisions are right. The saved answer says that, after you write the note."))


if __name__ == "__main__":
    pedido = sys.argv[1:] or ["practica"]
    try:
        if pedido == ["verificador"]:
            probar_verificador()
        elif len(pedido) == 1 and pedido[0] in TURNOS:
            revisar_turno(pedido[0])
        else:
            raise Aviso(__doc__.strip())
    except Aviso as aviso:
        sys.exit(str(aviso))
