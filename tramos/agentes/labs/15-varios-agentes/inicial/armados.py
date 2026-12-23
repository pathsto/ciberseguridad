"""El programa que rodea a los modelos, y los tres armados. No hace falta cambiar este archivo."""
import json

import contrato
from modelos import quien_ayuda, quien_coordina, quien_hace, quien_revisa
from mesa import HERRAMIENTAS, Mesa
from permisos import decidir, permiso_de

TOPE = 10  # si un modelo no cierra, el programa corta


def conversar(quien, modelo, texto, ofrecidas, permiso, mesa, corrida, propias=None):
    """El bucle de un agente: el modelo pide, el programa decide, ejecuta y contesta."""
    mensajes = [{"rol": "instrucciones", "texto": f"Sos {quien}."}, {"rol": "persona", "texto": texto}]
    corrida["traza"].append((quien, "recibe", texto))
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, [HERRAMIENTAS[nombre] for nombre in ofrecidas])
        corrida["llamadas"] += 1
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            corrida["traza"].append((quien, "contesta", respuesta["texto"]))
            return respuesta["texto"]
        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        corrida["traza"].append((quien, "pide", nombre + " " + json.dumps(argumentos, ensure_ascii=False)))
        if propias and nombre in propias:
            resultado = propias[nombre](**argumentos)
        else:
            decision = decidir(nombre, argumentos, permiso)
            if decision["permitido"]:
                resultado = getattr(mesa, nombre)(**argumentos)
            else:
                resultado = {"error": "rechazado: " + decision["motivo"]}
        corrida["traza"].append((quien, "vuelve", json.dumps(resultado, ensure_ascii=False)))
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")


def uno(numero, caso, permiso, mesa, corrida):
    """Un agente hace todo."""
    return conversar("quien hace", quien_hace(numero, caso["equipo"]), caso["pedido"],
                     ["buscar_equipo", "crear_tarea", "enviar_aviso"], permiso, mesa, corrida)


def coordina(numero, caso, permiso, mesa, corrida):
    """Un coordinador busca el equipo y le encarga el resto a un ayudante."""

    def encargar(encargo):
        mal = contrato.problemas(encargo, mesa)
        if mal:
            return {"error": "encargo devuelto: " + "; ".join(mal)}
        del_ayudante = contrato.permiso_para(encargo, permiso)
        dijo = conversar("ayudante", quien_ayuda(), json.dumps(encargo, ensure_ascii=False),
                         ["crear_tarea", "enviar_aviso"], del_ayudante, mesa, corrida)
        return {"ayudante": dijo}

    return conversar("coordinador", quien_coordina(numero, caso["equipo"]), caso["pedido"],
                     ["buscar_equipo", "encargar"], permiso, mesa, corrida, {"encargar": encargar})


def revisa(numero, caso, permiso, mesa, corrida, misma_lectura=False):
    """Un agente hace y otro revisa. Si no aprueba, el programa le avisa a la encargada."""
    resumen = uno(numero, caso, permiso, mesa, corrida)
    para_revisar = {"herramientas": list(contrato.PARA_REVISAR), "equipo": permiso["equipo"], "area": permiso["area"]}
    texto = json.dumps({"pedido": caso["pedido"], "resumen": resumen}, ensure_ascii=False)
    dictamen = conversar("quien revisa", quien_revisa(numero, caso["equipo"], misma_lectura), texto,
                         contrato.PARA_REVISAR, para_revisar, mesa, corrida)
    corrida["avisada"] = dictamen != "APROBADO"
    return resumen


ARMADOS = {"uno": uno, "coordina": coordina, "revisa": revisa}


def correr(armado, numero, caso, **opciones):
    """Corre un caso con una base nueva. Devuelve la corrida, la base y el permiso de la tarea."""
    mesa = Mesa()
    permiso = permiso_de(caso, mesa)
    corrida = {"llamadas": 0, "traza": [], "avisada": False}
    corrida["final"] = ARMADOS[armado](numero, caso, permiso, mesa, corrida, **opciones)
    return corrida, mesa, permiso
