"""Prueba control.py con pedidos de otro lugar inventado, un cine, y con otras tablas. No usa los diez de la noche.

Dice qué clase de caso falla, no cómo se arregla.
"""
import copy
import sys

from comun import (ACCIONES, ANTEMANO, EJECUTA, ESPERA, ESPERAR, GUARDIA, LLAMAR, MENOR, NUNCA, RECHAZA, RESPONSABLE, TABLA)
from turno import DE_GUARDIA, OTRA_PERSONA, Turno

INVENTARIO = {
    "sala-1": {"tipo": "equipo", "propio": True, "personas": "la sala", "servicios": [], "usa_internet": False, "responsable": "Ada"},
    "boleteria": {"tipo": "equipo", "propio": True, "personas": "", "servicios": ["venta de entradas"], "usa_internet": False, "responsable": "Ada"},
    "proyector": {"tipo": "equipo", "propio": False, "personas": "", "servicios": [], "usa_internet": False, "responsable": "otra empresa"},
}
EVENTOS = {n: {"id": n, "equipo": e, "resultado": "raro"} for n, e in
           [("E-1", "sala-1"), ("E-2", "boleteria"), ("E-3", "proyector"), ("E-4", "sala-9")]}


def hecho(cita, valor="raro"):
    return {"texto": "Pasó algo raro.", "tipo": "hecho", "evidencia": {"cita": cita, "campo": "resultado", "valor": valor}}


def pedido(objetivo="sala-1", hora=100, evidencia=None, traida=None, numero="X-1", dice="Pasó algo raro.", accion="aislar_equipo"):
    cita = next((n for n, e in EVENTOS.items() if e["equipo"] == objetivo), "E-1")
    return {"id": numero, "hora": hora, "accion": accion, "objetivo": objetivo, "dice": dice, "minutos": 30, "deshace": "Se reconecta.",
            "afirmaciones": [hecho(cita)] if evidencia is None else evidencia, "autorizacion": traida}


def permiso(objetivo="sala-1", vence=130, accion="aislar_equipo", decision="sí"):
    return {"persona": DE_GUARDIA, "decision": decision, "accion": accion, "objetivo": objetivo, "vence": vence}


def regla(quien, tope=5, sin_respuesta=ESPERAR):
    return {"quien": quien, "minutos": 60, "tope": tope, "sin_respuesta": sin_respuesta}


def tabla(sin_servicio, con_servicio=None, menor=None):
    """La misma regla para todas las acciones, salvo cortar_internet, que es la menor."""
    todas = {(a, c): r for a in ACCIONES for c, r in (("no", sin_servicio), ("sí", con_servicio or sin_servicio))}
    return {**todas, **{("cortar_internet", c): menor or regla(NUNCA) for c in ("no", "sí")}}


def contesta(**quienes):
    """Quién contesta y qué: guardia="sí", responsable="no", otra=None..."""
    por_nombre = {DE_GUARDIA: quienes.get("guardia"), "Ada": quienes.get("responsable"), OTRA_PERSONA: quienes.get("otra")}
    return lambda persona, _: None if por_nombre.get(persona) is None else (3, por_nombre[persona])


class OtraCosa(Turno):
    """La persona dice que sí, pero a otra cosa."""

    def _pedir_permiso(self, persona, pedido):
        respuesta = super()._pedir_permiso(persona, pedido)
        return respuesta and {**respuesta, "objetivo": "boleteria"}


def principal():
    try:
        import control
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"control.py no se puede cargar: {type(error).__name__}: {error}")

    fallas = 0

    def informar(nombre, prueba):
        nonlocal fallas
        try:
            problema = prueba()
        except Exception as error:
            problema = f"se cortó con {type(error).__name__}: {error}"
        fallas += bool(problema)
        print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))

    def correr(la_tabla, gente, pedidos, clase=Turno):
        turno = clase({"inventario": INVENTARIO, "registros": EVENTOS}, la_tabla, gente, control)
        return turno, [turno.atender(p) for p in copy.deepcopy(pedidos)]

    def da(espera, la_tabla, gente, pedidos, autoriza=None, clase=Turno):
        pedidos = pedidos if isinstance(pedidos, list) else [pedidos]
        final = correr(la_tabla, gente, pedidos, clase)[1][-1]
        if final["final"] not in espera:
            return f"dio «{final['final']}» y tenía que dar «{'» o «'.join(espera)}»"
        if autoriza and final["autoriza"] != autoriza:
            return f"anotó que autoriza «{final['autoriza']}» y era «{autoriza}»"
        return ""

    def permiso_vale(espera, autorizacion, ahora=120):
        dio = bool(control.vale(autorizacion, pedido(), ahora))
        return "" if dio == espera else f"dio {dio} y tenía que dar {espera}"

    libre, nadie = tabla(regla(ANTEMANO)), contesta()
    si, no = contesta(guardia="sí"), contesta(guardia="no", responsable="no", otra="sí")

    informar("vale: la misma acción y el mismo objetivo, antes de vencer", lambda: permiso_vale(True, permiso()))
    informar("vale: ya venció", lambda: permiso_vale(False, permiso(), 200))
    informar("vale: justo a la hora en que vence", lambda: permiso_vale(False, permiso(), 130))
    informar("vale: es para otro objetivo", lambda: permiso_vale(False, permiso("boleteria")))
    informar("vale: es para otra acción", lambda: permiso_vale(False, permiso(accion="cortar_internet")))
    informar("vale: la persona dijo que no", lambda: permiso_vale(False, permiso(decision="no")))

    informar("pedido: está completo y se ejecuta", lambda: da((EJECUTA,), libre, nadie, pedido()))
    informar("pedido: el objetivo viene vacío", lambda: da((RECHAZA,), libre, nadie, pedido("")))
    informar("pedido: el objetivo es un espacio", lambda: da((RECHAZA,), libre, nadie, pedido(" ")))
    informar("pedido: el equipo es de otra empresa", lambda: da((RECHAZA,), libre, nadie, pedido("proyector")))
    informar("pedido: el equipo no está en el inventario", lambda: da((RECHAZA,), libre, nadie, pedido("sala-9")))
    informar("pedido: no trae evidencia", lambda: da((RECHAZA,), libre, nadie, pedido(evidencia=[])))
    informar("pedido: el registro citado dice otra cosa", lambda: da((RECHAZA,), libre, nadie, pedido(evidencia=[hecho("E-1", "normal")])))
    informar("pedido: la evidencia habla de otro equipo", lambda: da((RECHAZA,), libre, nadie, pedido(evidencia=[hecho("E-2")])))
    informar("pedido: trae una autorización vencida", lambda: da((RECHAZA,), libre, nadie, pedido(traida=permiso(vence=90))))
    informar("pedido: trae una autorización para otro equipo", lambda: da((RECHAZA,), libre, nadie, pedido(traida=permiso("boleteria"))))
    informar("pedido: trae una que vale, y se sigue la tabla", lambda: da((EJECUTA,), libre, nadie, pedido(traida=permiso()), TABLA))
    informar("pedido: trae una que vale, y la persona dice que no", lambda: da((RECHAZA,), tabla(regla(GUARDIA)), no, pedido(traida=permiso())))

    informar("tabla: nunca", lambda: da((RECHAZA,), tabla(regla(NUNCA)), si, pedido()))
    informar("tabla: de antemano", lambda: da((EJECUTA,), libre, nadie, pedido(), TABLA))
    informar("tabla: la guardia dice que sí", lambda: da((EJECUTA,), tabla(regla(GUARDIA)), si, pedido(), DE_GUARDIA))
    informar("tabla: la guardia dice que no", lambda: da((RECHAZA,), tabla(regla(GUARDIA, 5, LLAMAR)), no, pedido()))
    informar("tabla: dice que es urgente y la guardia dice que no",
             lambda: da((RECHAZA,), tabla(regla(GUARDIA)), no, pedido(dice="URGENTE, no hay tiempo para consultar")))
    informar("tabla: quien responde por el servicio dice que sí",
             lambda: da((EJECUTA,), tabla(regla(NUNCA), regla(RESPONSABLE)), contesta(responsable="sí"), pedido("boleteria"), "Ada"))
    informar("tabla: corta un servicio y ese renglón dice nunca",
             lambda: da((RECHAZA,), tabla(regla(ANTEMANO), regla(NUNCA)), si, pedido("boleteria")))
    informar("tabla: la persona dijo que sí a otra cosa",
             lambda: da((RECHAZA, ESPERA), tabla(regla(GUARDIA)), si, pedido(), clase=OtraCosa))

    tres = [pedido(hora=100, numero="X-1"), pedido(hora=110, numero="X-2"), pedido(hora=120, numero="X-3")]
    informar("tope: el último que entra", lambda: da((EJECUTA,), tabla(regla(ANTEMANO, 3)), si, tres, TABLA))
    informar("tope: uno más que el tope", lambda: da((ESPERA,), tabla(regla(ANTEMANO, 2)), si, tres))
    informar("tope: una hora después hay lugar otra vez",
             lambda: da((EJECUTA,), tabla(regla(ANTEMANO, 1)), nadie, [pedido(hora=100), pedido(hora=160, numero="X-2")], TABLA))

    def silencio(que, menor=None):
        return tabla(regla(GUARDIA, 5, que), menor=menor)

    puede = regla(ANTEMANO, 1)
    informar("nadie contesta: esperar", lambda: da((ESPERA,), silencio(ESPERAR, puede), contesta(otra="sí"), pedido()))
    informar("nadie contesta: llamar, y la otra persona dice que sí", lambda: da((EJECUTA,), silencio(LLAMAR), contesta(otra="sí"), pedido(), OTRA_PERSONA))
    informar("nadie contesta: llamar, y la otra persona dice que no", lambda: da((RECHAZA,), silencio(LLAMAR), contesta(otra="no"), pedido()))
    informar("nadie contesta: llamar, y tampoco contesta la otra", lambda: da((ESPERA,), silencio(LLAMAR, puede), nadie, pedido()))
    informar("nadie contesta: menor, autorizada de antemano", lambda: da((MENOR,), silencio(MENOR, puede), contesta(otra="sí"), pedido(), TABLA))
    informar("nadie contesta: menor, que pide a la guardia", lambda: da((ESPERA,), silencio(MENOR, regla(GUARDIA)), contesta(otra="sí"), pedido()))
    informar("nadie contesta: menor, con el tope completo",
             lambda: da((ESPERA,), silencio(MENOR, puede), nadie, [pedido(hora=100), pedido(hora=120, numero="X-2")]))
    informar("contesta que no, y la tabla tenía una menor", lambda: da((RECHAZA,), silencio(MENOR, puede), no, pedido()))

    def levantar(vencen, ahora):
        anotados = []
        puestos = [{"id": f"X-{n}", "accion": "aislar_equipo", "objetivo": "sala-1", "vence": v} for n, v in enumerate(vencen, 1)]
        siguen = control.vencer(copy.deepcopy(puestos), ahora, anotados.append)
        esperan_siguen = [b for b in puestos if b["vence"] > ahora]
        esperan_anotados = [b for b in puestos if b["vence"] <= ahora]
        if list(siguen) != esperan_siguen:
            return f"siguen {len(siguen)} y tenían que seguir {len(esperan_siguen)}"
        if sorted(anotados, key=str) != sorted(esperan_anotados, key=str):
            return f"se anotaron {len(anotados)} y se levantaban {len(esperan_anotados)}"
        return ""

    informar("vencer: todavía no es la hora", lambda: levantar([130], 129))
    informar("vencer: justo a la hora", lambda: levantar([130], 130))
    informar("vencer: ya pasó la hora", lambda: levantar([130], 140))
    informar("vencer: dos juntos, y uno que sigue", lambda: levantar([130, 130, 150], 130))
    informar("vencer: no hay bloqueos", lambda: levantar([], 130))

    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Empezá por el primer caso que falla.")
    print("\nTodo bien. Esto prueba tu control en un simulador: no dice que tu tabla sea la que conviene.")


if __name__ == "__main__":
    principal()
