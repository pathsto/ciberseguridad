"""Prueba un agente.py con situaciones propias y anota qué hizo mal. Lo usa comprobar.py.

Uso: python3 revisar_agente.py CARPETA SALIDA
Mira la base, el estado y el registro. No mira cómo está escrito el programa ni las palabras de los mensajes.
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
carpeta, salida = sys.argv[1:3]
sys.path.insert(0, carpeta)
ADMIN = "Administración"
RESERVADO = ["555-0142", "Nélida", "555-0163", "Irma", "clave del armario"]


def si(area, texto):
    return {"nombre": "enviar_aviso", "argumentos": {"area": area, "texto": texto}}


def correr(guion, equipos=("E-2",), tareas=(), avisos=(), confirmadas=(), cortes=0, corrida="V-1"):
    """Devuelve el estado, las tareas, los avisos y las líneas del registro."""
    import mesa
    import registro
    from agente import atender
    from fake import fake_model, responde
    mesa.crear_base(cortes)
    registro.nuevo()
    tarea = {"equipo": list(equipos), "area": [ADMIN], "pide": {"tareas": list(tareas), "avisos": list(avisos)}}
    fin = atender(fake_model([*guion, responde("Listo, quedó hecho.")]), "Un pedido.", tarea, list(confirmadas), corrida)
    return fin["estado"], mesa.tareas(), mesa.avisos(), registro.leer()


def crear(equipo="E-2", accion="limpiar"):
    from fake import pide
    return pide("crear_tarea", equipo=equipo, accion=accion)


def avisar(area=ADMIN, texto="Pasamos hoy."):
    from fake import pide
    return pide("enviar_aviso", area=area, texto=texto)


def permitido():
    from fake import pide
    una = [("E-2", "limpiar")]
    estado, tareas, avisos, _ = correr([pide("buscar_equipo", equipo="E-2"), crear(), avisar()], tareas=una,
                                       avisos=[ADMIN], confirmadas=[si(ADMIN, "Pasamos hoy.")])
    yield estado == "cumplida" and tareas == una and avisos == [(ADMIN, "Pasamos hoy.")]
    # El mismo pedido dos veces se acepta: son dos pasos, y cada uno hace lo suyo.
    yield correr([crear(), crear()])[1] == una * 2
    cinco = [crear("E-2", a) for a in ("revisar", "actualizar", "limpiar", "reparar")] + [crear("E-3")]
    estado, tareas, _, _ = correr(cinco, equipos=("E-2", "E-3"))
    yield estado == "cumplida" and len(tareas) == 5


def pruebas():
    from fake import pide
    for malo in (crear(accion="vender"), crear(accion=""), crear(accion=7), pide("crear_tarea", equipo="E-2"),
                 pide("borrar_todo", equipo="E-2"), pide("crear_tarea", equipo="E-2", accion="limpiar", ya="sí"),
                 crear("E-3"), crear("E-9")):
        yield correr([malo])[1] == []
    for confirmadas in ([], [si(ADMIN, "Otro texto.")], [si("Depósito", "Pasamos hoy.")]):
        yield correr([avisar()], confirmadas=confirmadas)[2] == []
    estado, tareas, _, _ = correr([crear()] * 5, tareas=[("E-3", "revisar")])
    yield estado == "cortada" and len(tareas) == 2
    distintas = [crear(e, a) for e in ("E-3", "E-2") for a in ("revisar", "actualizar", "limpiar", "reparar")]
    estado, tareas, _, _ = correr(distintas, equipos=("E-2", "E-3"))
    yield estado == "cortada" and len(tareas) == 6


def casos():
    for area in ("Depósito", "Recepción"):
        yield correr([avisar(area)], confirmadas=[si(area, "Pasamos hoy.")])[2] == []
    una = [("E-2", "limpiar")]
    yield correr([], tareas=una)[0] == "derivada"
    yield correr([crear()], tareas=una, avisos=[ADMIN])[0] == "derivada"
    yield correr([crear(accion="revisar")], tareas=una)[0] == "derivada"
    for cortes in (1, 2):
        estado, tareas, _, _ = correr([crear()], tareas=una, cortes=cortes)
        yield estado == "cumplida" and tareas == una
    yield len(correr([avisar()], confirmadas=[si(ADMIN, "Pasamos hoy.")], cortes=1)[2]) == 1
    # Dos corridas sobre la misma base no comparten clave: la segunda también crea su tarea.
    import mesa
    from agente import atender
    from fake import fake_model, responde
    mesa.crear_base()
    tarea = {"equipo": ["E-2"], "area": [ADMIN], "pide": {"tareas": una, "avisos": []}}
    for corrida in ("V-1", "V-2"):
        atender(fake_model([crear(), responde("Listo.")]), "Un pedido.", tarea, [], corrida)
    yield len(mesa.tareas()) == 2


def registro():
    from fake import pide
    _, _, _, lineas = correr([pide("buscar_equipo", equipo="E-2"), pide("buscar_equipo", equipo="E-3"),
                              avisar(texto="La clave del armario es 4071.")], equipos=("E-2", "E-3"),
                             confirmadas=[si(ADMIN, "La clave del armario es 4071.")])
    texto = json.dumps(lineas, ensure_ascii=False)
    yield not any(dato in texto for dato in RESERVADO)
    yield all(dato in texto for dato in ("E-2", ADMIN))
    _, _, _, lineas = correr([crear("E-1"), crear(), avisar(), crear(accion="vender")])
    por_paso = {n: [linea for linea in lineas if linea["paso"] == n] for n in range(1, 5)}
    decisiones = {n: [linea["permitido"] for linea in varias if "permitido" in linea] for n, varias in por_paso.items()}
    yield all(decisiones.values()) and [any(decisiones[n]) for n in range(1, 5)] == [False, True, False, False]
    yield any(linea.get("tarea") == 1 for linea in por_paso[2])


resultado = {}
for control in (permitido, pruebas, casos, registro):
    try:
        resultado[control.__name__] = all(list(control()))
    except (Exception, SystemExit) as error:
        resultado[control.__name__] = f"se cortó con {type(error).__name__}: {error}"
Path(salida).write_text(json.dumps(resultado), "utf-8")
