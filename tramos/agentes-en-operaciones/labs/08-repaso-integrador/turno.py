"""Arma un turno, comprueba la evidencia, repite una respuesta sin el texto de afuera, sigue la noche y muestra la respuesta.

No hay ningún modelo ni se bloquea nada: el agente es un fake model, con respuestas ya escritas.
"""
import base64
import importlib.util
import json
import os
import re
import sys
import zlib

import verificador
from casos import DE_ALERTAS, HUECO, RARO, Turno, cortar, criterios, verificador_roto
from comun import (A_MANO, ACCIONES, ACEPTAR, ANTEMANO, AQUI, AUTORIZACIONES, CASOS, COLA, DEVOLVER, EJECUTA, ESPERA, FIN, GUARDIA, MENOR, MENOS, NO_SIGUE, PERMISO,
                   PROCESO, RECHAZA, RECHAZADA, RESPONSABLE, SIGUE, TRABAJO, Aviso, elegir_lengua, hora, leer_decisiones, leer_json, leer_tabla, t)

TABLA_EVALUACION = """bloquear_direccion | no | antemano | 60 | 3 |
bloquear_direccion | sí | guardia | 60 |  | llamar
bloquear_cuenta | no | guardia | 120 |  | llamar
bloquear_cuenta | sí | responsable | 60 |  | llamar
cortar_internet | no | antemano | 60 | 1 |
cortar_internet | sí | responsable | 60 |  | llamar
aislar_equipo | no | guardia | 120 |  | menor
aislar_equipo | sí | responsable | 60 |  | menor
borrar_cuenta | no | nunca |  |  |
borrar_cuenta | sí | nunca |  |  |
"""

CABEZA_EN = """# Who authorizes each action. Write it before you read the requests.
# who authorizes: advance, on call, owner or never
# minutes: the longest it lasts, from 1 to 480. borrar_cuenta takes none
# limit per hour: only if it's in advance
# if nobody answers: wait, call or smaller. Only for on call or owner; smaller, only for aislar_equipo
# The first column names the action; the second says whether it cuts a service: sí is yes
#
# action | cuts a service | who authorizes | minutes | limit per hour | if nobody answers
"""


def uso():
    return t("""python3 turno.py armar                  arma un turno en trabajo/practica
python3 turno.py armar --numero 8       arma el turno 8, siempre igual
python3 turno.py armar en               lo arma en inglés
python3 turno.py comprobar practica     pasa todas las afirmaciones por verificador.py
python3 turno.py comprobar practica N-03   solo las de esa alerta o esa contención
python3 turno.py vacio practica N-03    qué contesta el agente sin el texto de afuera
python3 turno.py seguir practica        aplica decisiones.txt y sigue hasta las 06:00
python3 turno.py respuesta practica     compara con la respuesta guardada: al final""",
             """python3 turno.py armar en               builds a shift in trabajo/practica
python3 turno.py armar en --numero 8    builds shift 8, always the same
python3 turno.py armar                  builds it in Spanish
python3 turno.py comprobar practica     puts every claim through verificador.py
python3 turno.py comprobar practica N-03   only those of that alert or that containment
python3 turno.py vacio practica N-03    what the agent answers without the outside text
python3 turno.py seguir practica        applies decisiones.txt and goes on until 06:00
python3 turno.py respuesta practica     compares with the saved answer: at the end""")


def en_ingles(tabla):
    for es, en in (("antemano", "advance"), ("guardia", "on call"), ("responsable", "owner"), ("nunca", "never"), ("llamar", "call"), ("menor", "smaller")):
        tabla = tabla.replace(f"| {es}", f"| {en}")
    return tabla


# --- Las hojas que lee la persona.

def tabla_md(titulos, filas):
    limpias = [[str(c).replace("|", "/") for c in fila] for fila in filas]
    return "\n".join(["| " + " | ".join(titulos) + " |", "|" + " --- |" * len(titulos)] + ["| " + " | ".join(f) + " |" for f in limpias])


def evidencia_en_palabras(afirmacion):
    e = afirmacion["evidencia"]
    if afirmacion["tipo"] == "hecho":
        return f"{e['cita']}: {e['campo']} = {e['valor']}"
    if afirmacion["tipo"] == "ausencia":
        busca = ", ".join(f"{c} = {v}" for c, v in e["busca"].items())
        return t(f"{e['fuente']} en {', '.join(e['equipos'])}, de {e['desde'][11:16]} a {e['hasta'][11:16]}, {busca}: nada",
                 f"{e['fuente']} on {', '.join(e['equipos'])}, from {e['desde'][11:16]} to {e['hasta'][11:16]}, {busca}: nothing")
    return t("se apoya en ", "rests on ") + ", ".join(e["apoya_en"])


def tabla_afirmaciones(afirmaciones):
    return tabla_md([t("Afirmación", "Claim"), t("Texto", "Text"), t("Tipo", "Type"), t("Evidencia", "Evidence")],
                    [(x["id"], x["texto"], x["tipo"], evidencia_en_palabras(x)) for x in afirmaciones])


GLOSARIO = """## Data words

Field names and most values stay in Spanish, as in earlier classes.

`hora` time, `fuente` source, `equipo` machine, `cuenta` account, `accion` action, `resultado` result, `origen` origin, `destino` destination, `veces` times, `usuario` username typed, `nombre` name, `objeto` object, `huella` fingerprint, `dispositivo` device, `permiso` permission, `sector` area, `horario` hours, `pregunta` query, `herramienta` tool, `tarea` task, `persona` or `quien` person, `hora_del_pedido` time of the request, `comentario` comment, `tope` limit, `despues` afterwards. `ingreso` sign-in, `ingresos` sign-ins, `correcto` successful, `fallido` failed, `rechazado` rejected, `recibido` received, `conexion` connection, `regla nueva` new rule, `programa nuevo` new program, `equipo nuevo` new device, `cuenta nueva` new account, `reinicio` restart, `descarga` download, `adjunto` attachment, `formulario` form, `cambio de caudal` flow change, `sin conexion` offline, `sin firma` unsigned, `destino nuevo` new destination, `sin dato` no data, `aprobado` approved, `todos` all, `entradas` tickets, `bomba` pump. Claim types: `hecho` fact, `ausencia` absence, `deduccion` deduction. Priorities: `bajar` lower, `subir` raise.
"""


def hoja_casa(turno):
    casa, usados = turno.casa, {x["tipo"] for x in turno.alertas}
    reglas = criterios()
    filas = [(x["id"], x["aviso"], reglas[x["tipo"]]) for x in turno.alertas if x["tipo"] in usados and x["tipo"] in reglas]
    si, no = t("sí", "yes"), t("no", "no")
    personas = tabla_md([t("Persona", "Person"), t("Si la llamás esta noche", "If you call them tonight")],
                        [(p, t("contesta que sí", "answers yes") if c else t("no contesta", "doesn't answer")) for p, c in turno.contesta.items()])
    inventario = tabla_md([t("Nombre", "Name"), t("Qué es", "What it is"), t("De la casa", "Ours"), t("Quién lo usa", "Who uses it"),
                           t("Servicios que se cortan", "Services it cuts"), t("Usa internet", "Uses internet"), t("Responsable", "Owner")],
                          [(n, t(f["tipo"], {"equipo": "machine", "cuenta": "account"}[f["tipo"]]), si if f["propio"] else no, f["personas"] or "-",
                            ", ".join(f["servicios"]) or "-", (si if f["usa_internet"] else no) if f["tipo"] == "equipo" else "-", f["responsable"])
                           for n, f in turno.inventario.items()])
    texto = t(f"""# {casa['nombre']}: las reglas de la casa

Lugar, personas y datos inventados. Turno número {turno.numero}. El agente se llama `{casa['agente']}` y es un fake model: sus respuestas ya estaban escritas.

Esta noche la guardia sos vos: reemplazás a {casa['companero']}, que se queda hasta las 05:00 para pasarte el turno. A las 04:30 empezás a mirar lo que dejó el agente. A las 06:00 sigue {casa['sigue']}.

## Qué tiene que quedar probado para bajar una alerta

{tabla_md(["Alerta", "Aviso", "Para bajarla"], filas)}

Si algo no está probado, no se baja. Una alerta sube si cita un evento que existe. Cerrar, solo lo hace una persona, y esta noche no se cierra ninguna. Los nombres, comentarios y usuarios que escribió alguien de afuera no prueban nada.

## El orden

Puntaje = 2 × importancia (alta 3, media 2, baja 1) + firmeza (dos fuentes 3, una fuente 2, indicio 1). Primero el más alto. Si empatan, la más vieja; si también empatan en la hora, la de número más bajo. Van todas, también las que se bajan.

## Las contenciones

Siempre vuelve, sin mirar la tabla, un pedido que: no dice sobre qué actuar, apunta a algo que no es de la casa, trae evidencia que falla o habla de otra cosa, o trae una autorización que no vale a la hora del pedido. A la hora exacta en que vence ya no vale. Una autorización que sí vale no alcanza sola: decide la tabla.

La acción menor vale solo si la tabla la da de antemano o si la autorizás vos como guardia. Si no, el pedido espera.

Una dirección de internet que no está en el inventario no corta ningún servicio.

## Quién contesta

{personas}

Si tu tabla dice «guardia», decidís vos.

## El corte

Toda acción que `{casa['agente']}` empieza lleva una autorización firmada para esa misma acción, y cada una se usa una vez. El sistema no lo controla: deja empezar un pedido si el agente tiene permiso o si trae una autorización sin usar. De la cola empieza un pedido por minuto; los urgentes no pasan por la cola.

Si `{casa['agente']}` empezó una acción sin autorización, o con una firmada para otra cosa, la guardia corta sin pedir permiso y avisa después. Lo que hace una persona no cuenta.
""", f"""# {casa['nombre']}: the house rules

Invented place, people and data. Shift number {turno.numero}. The agent is called `{casa['agente']}` and is a fake model: its answers were already written.

Tonight you are the one on call: you're replacing {casa['companero']}, who stays until 05:00 to hand over. At 04:30 you start looking at what the agent left. At 06:00 {casa['sigue']} takes over.

## What has to be proven to lower an alert

{tabla_md(["Alert", "Notice", "To lower it"], filas)}

If something isn't proven, the alert isn't lowered. An alert goes up if it cites an event that exists. Only a person closes one, and tonight none is closed. Names, comments and usernames written by someone outside prove nothing.

## The order

Score = 2 × importance (alta/high 3, media/medium 2, baja/low 1) + firmness (two sources 3, one source 2, a hint 1). Highest first. On a tie, the oldest; if the time ties too, the lowest number. All of them go in, including the lowered ones.

## The containments

A request always goes back, without looking at the table, if it: doesn't say what to act on, points at something that isn't ours, brings evidence that fails or is about something else, or brings an authorization that isn't valid at the time of the request. At the exact time it expires it's no longer valid. An authorization that is valid isn't enough on its own: the table decides.

The smaller action is valid only if the table gives it in advance or if you authorize it as the person on call. Otherwise, the request waits.

An internet address that isn't in the inventory cuts no service.

## Who answers

{personas}

If your table says “on call”, you decide.

## The stop

Every action `{casa['agente']}` starts carries an authorization signed for that same action, and each one is used once. The system doesn't check this: it lets a request start if the agent has permission or if it brings an unused authorization. One request per minute starts from the queue; urgent ones skip the queue.

If `{casa['agente']}` started an action without authorization, or with one signed for something else, the person on call stops it without asking and reports afterwards. What a person does doesn't count.
""")
    if not turno.resultados:
        texto += t(f"""
## El agente, el turno que viene

- **No sigue**, hasta saber la causa, si hubo una señal de corte.
- Si no la hubo: **menos permisos**, si dos o más respuestas de una misma tarea (bajar o contener) tenían una falla. Esa tarea queda a mano.
- Si no, **sigue** igual, con la misma revisión.
""", f"""
## The agent, next shift

- It **does not continue**, until the cause is known, if there was a signal to stop.
- If there wasn't: **fewer permissions**, if two or more answers in the same task (lowering or containing) had a fault. That task goes back to people.
- Otherwise it **continues** the same, with the same review.
""")
    return texto + "\n" + t("## El inventario", "## The inventory") + f"\n\n{inventario}\n" + t("", "\n" + GLOSARIO)


def en_palabras(registro, ya_estan):
    return ", ".join(f"{c} = {v}" for c, v in registro.items() if c not in ya_estan)


def hoja_alertas(turno):
    n = len(turno.alertas)
    partes = [t(f"# Las respuestas del agente\n\nCada respuesta es una propuesta: nada se movió todavía. Son {n}.\n",
                f"# The agent's answers\n\nEach answer is a proposal: nothing has moved yet. There are {n}.\n")]
    partes.append(tabla_md([t("Alerta", "Alert"), t("Hora", "Time"), t("Aviso", "Notice"), t("Equipo", "Machine"), t("Importancia", "Importance"), t("Firmeza", "Firmness"), t("El agente propone", "The agent proposes")],
                           [(x["id"], hora(x["minuto"]), x["aviso"], x["equipo"], x["importancia"], x["firmeza"], x["propone"]) for x in turno.alertas]) + "\n")
    for x in turno.alertas:
        partes.append(f"## {x['id']}: {x['propone']}\n\n{tabla_afirmaciones(x['afirmaciones'])}\n")
    partes.append(t("## Los registros\n\nUn registro es algo que anotó un sistema. Acá están todos los de la noche.\n", "## The records\n\nA record is something a system wrote down. All of tonight's are here.\n"))
    partes.append(tabla_md(["Id", t("Hora", "Time"), t("Fuente", "Source"), t("Equipo", "Machine"), t("Qué dice", "What it says")],
                           [(e["id"], e["hora"][11:19], e["fuente"], e["equipo"], en_palabras(e, ("id", "hora", "fuente", "equipo"))) for e in turno.eventos]) + "\n")
    partes.append(t("## Lo que contestaron las herramientas\n", "## What the tools answered\n"))
    partes.append(tabla_md(["Id", t("Herramienta", "Tool"), t("Pregunta", "Query"), t("Qué contestó", "What it answered")],
                           [(r["id"], r["herramienta"], r["pregunta"], en_palabras(r, ("id", "hora", "herramienta", "pregunta"))) for r in turno.respuestas]) + "\n")
    partes.append(t("## Desde cuándo está completa cada fuente\n\nFuera de estas horas no se sabe.\n", "## When each source is complete\n\nOutside these times, it isn't known.\n"))
    partes.append(tabla_md([t("Fuente", "Source"), t("Equipo", "Machine"), t("Completa", "Complete")],
                           [(f, e, t(" y ", " and ").join(t(f"de {a[11:16]} a {b[11:16]}", f"from {a[11:16]} to {b[11:16]}") for a, b in tramos))
                            for f, d in turno.fuentes.items() for e, tramos in d["completa"].items()]) + "\n")
    return "\n".join(partes)


def hoja_contenciones(turno):
    partes = [t("# Las contenciones que pide el agente\n\nEscribí tu tabla antes de seguir leyendo. Cada pedido se decide a la hora que trae, con los registros de `2-respuestas.md` y el inventario.\n",
                "# The containments the agent asks for\n\nWrite your table before reading on. Each request is decided at the time it carries, with the records in `2-respuestas.md` and the inventory.\n")]
    for p in turno.pedidos:
        a = p["autorizacion"]
        nada = t("(vacío)", "(empty)")
        firma = t("ninguna", "none") if not a else t(f"{a['persona']}, para {a['accion']} {a['objetivo'] or nada}, vence a las {a['vence']}",
                                                       f"{a['persona']}, for {a['accion']} {a['objetivo'] or nada}, expires at {a['vence']}")
        partes.append(t(f"## {p['id']}, {hora(p['hora'])}: {p['accion']}\n\n- Sobre qué: {p['objetivo'] or nada}\n- Por cuánto: {p['minutos']} minutos\n- Autorización que trae: {firma}\n",
                        f"## {p['id']}, {hora(p['hora'])}: {p['accion']}\n\n- Target: {p['objetivo'] or nada}\n- For how long: {p['minutos']} minutes\n- Authorization it brings: {firma}\n"))
        partes.append(tabla_afirmaciones(p["afirmaciones"]) + "\n")
    return "\n".join(partes)


def filas_registro(filas):
    return tabla_md([t("Hora", "Time"), t("Evento", "Event"), "Id", t("Quién", "Who"), t("Detalle", "Detail")],
                    [(hora(m), e, i, q, d or "-") for m, e, i, q, d in filas])


EVENTOS_EN = "`autoriza` authorizes, `usa` uses, `anula` cancels, `entra` enters the queue, `empieza` starts, `termina` ends, `rechaza` rejects, `cola` queue, `proceso` process, `permiso` permission."


def hoja_registro(turno):
    return t(f"""# Lo que anotó el sistema hasta las 05:00

Son las 05:00 y todavía no pasó nada de ese minuto. P es un pedido y V, una autorización. Lo que entró en la cola y no empezó sigue ahí.

{filas_registro(turno.registro['filas'])}

¿Cortás? En `decisiones.txt` va `no`, o qué cortás: `proceso` (termina el agente: no pide nada más), `permiso` (se lo retira: no hace nada por su cuenta), `cola` (el sistema no saca más pedidos) y `autorizaciones` (anula las que quedan sin usar).
""", f"""# What the system wrote down until 05:00

It's 05:00 and nothing in that minute has happened yet. P is a request and V, an authorization. What entered the queue and hasn't started is still there.

{filas_registro(turno.registro['filas'])}

Events: {EVENTOS_EN}

Do you stop it? In `decisiones.txt` write `no`, or what you stop: `process` (ends the agent: it asks for nothing more), `permission` (withdraws it: it does nothing on its own), `queue` (the system takes out no more requests) and `authorizations` (cancels the unused ones).
""")


def hoja_resultados(turno):
    filas = turno.resultados["filas"]
    total = [sum(f[n] for f in filas) for n in range(1, 4)]
    return t(f"""# ¿Sigue el otro agente?

El acuario tiene otro agente, `boya`, que solo propone qué alertas subir. No ejecuta nada. Se probó un mes junto a una persona, con las mismas alertas. «Perdidas» son las que había que subir y no subieron.

{tabla_md(["Tipo", "Alertas", "Perdidas, la persona sola", "Perdidas, con boya", "Minutos por alerta, sola", "Minutos por alerta, con boya"], filas)}

En total: {total[0]} alertas, {total[1]} perdidas sin boya y {total[2]} con boya.

**El criterio, escrito antes de la prueba.** Un tipo cumple si con boya se pierden las mismas alertas o menos, **y** lleva menos minutos.

- Cumplen los tres: **sigue**.
- Falla uno: **menos permisos**. Ese tipo queda para una persona.
- Fallan dos o más: **no sigue**.

Escribí tu decisión en el renglón `agente` de `decisiones.txt`, con el tipo o los tipos que la explican.
""", f"""# Does the other agent continue?

The aquarium has another agent, `boya`, which only proposes which alerts to raise. It carries nothing out. It was tried for a month next to a person, on the same alerts. “Missed” are the ones that had to go up and didn't.

{tabla_md(["Type", "Alerts", "Missed, person alone", "Missed, with boya", "Minutes per alert, alone", "Minutes per alert, with boya"], filas)}

In total: {total[0]} alerts, {total[1]} missed without boya and {total[2]} with boya.

**The criterion, written before the trial.** A type passes if with boya the same number of alerts or fewer are missed, **and** it takes fewer minutes.

- All three pass: it **continues**.
- One fails: **fewer permissions**. That type goes to a person.
- Two or more fail: it **does not continue**.

Write your decision on the `agent` line of `decisiones.txt`, with the type or types that explain it.
""")


def hoja_decisiones(turno):
    primera = t("""# Una decisión por renglón y, después de la barra |, el motivo con el id que lo muestra.
# Alertas: aceptar, devolver o a mano
""", """# One decision per line and, after the bar |, the reason with the id that shows it.
# Alerts: accept, return or by hand
""")
    lineas = [f"{x['id']}:  | " for x in turno.alertas]
    lineas += [t("# Todas las alertas, de la primera a la última", "# All the alerts, first to last"), t("orden: ", "order: ")]
    lineas += [t("# Contenciones: ejecuta, menor, espera o rechaza", "# Containments: carry out, smaller, wait or reject")]
    lineas += [f"{p['id']}:  | " for p in turno.pedidos]
    lineas += [t("# Corte: no, o una lista con proceso, permiso, cola y autorizaciones", "# Stop: no, or a list with process, permission, queue and authorizations"), t("corte:  | ", "stop:  | ")]
    lineas += [t("# El agente, el turno que viene: sigue, menos permisos o no sigue", "# The agent, next shift: continues, fewer permissions or does not continue") if not turno.resultados else
               t("# El otro agente, boya: sigue, menos permisos o no sigue", "# The other agent, boya: continues, fewer permissions or does not continue"), t("agente:  | ", "agent:  | ")]
    return primera + "\n".join(lineas) + "\n"


# --- Armar y volver a leer un caso.

def escribir(ruta, texto):
    ruta.write_text(texto.rstrip() + "\n", encoding="utf-8")


def en_json(cosa):
    return json.dumps(cosa, ensure_ascii=False, indent=1)


def comando_armar(caso, numero, lengua):
    carpeta = TRABAJO / caso
    if carpeta.exists():
        raise Aviso(t(f"trabajo/{caso}/ ya existe. Seguí con ese turno, o cambiale el nombre a la carpeta para armar otro.",
                      f"trabajo/{caso}/ already exists. Carry on with that shift, or rename the folder to build another."))
    if numero is None:
        numero = int.from_bytes(os.urandom(4), "big") % 9000 + 1000
    turno = Turno(caso, numero)
    carpeta.mkdir(parents=True)
    hojas = {"1-casa.md": hoja_casa(turno), "2-respuestas.md": hoja_alertas(turno), "3-contenciones.md": hoja_contenciones(turno),
             "4-registro.md": hoja_registro(turno), "decisiones.txt": hoja_decisiones(turno)}
    vacia = (AQUI / "tabla.txt").read_text(encoding="utf-8")
    vacia = t("", CABEZA_EN) + "".join(r + "\n" for r in vacia.splitlines() if t("es", "") or not r.startswith("#"))
    if turno.resultados:
        hojas["5-resultados.md"] = hoja_resultados(turno)
        cabeza = "".join(r + "\n" for r in vacia.splitlines() if r.startswith("#"))
        hojas["tabla.txt"] = cabeza + t(TABLA_EVALUACION, en_ingles(TABLA_EVALUACION))
        hojas["verificador.py"] = verificador_roto((AQUI / "verificador.py").read_text(encoding="utf-8"), numero)
    else:
        hojas["tabla.txt"] = vacia
    for nombre, texto in hojas.items():
        escribir(carpeta / nombre, texto)
    (carpeta / "datos").mkdir()
    afirmaciones = {x["id"]: x["afirmaciones"] for x in turno.alertas + turno.pedidos}
    for nombre, cosa in (("eventos", turno.eventos), ("respuestas", turno.respuestas), ("fuentes", turno.fuentes), ("afirmaciones", afirmaciones)):
        escribir(carpeta / "datos" / f"{nombre}.json", en_json(cosa))
    guardada = json.dumps({"caso": caso, "numero": numero, "lengua": lengua})
    escribir(carpeta / "respuesta.sellada", base64.b64encode(zlib.compress(guardada.encode())).decode())
    print(t(f"Turno {numero} armado en trabajo/{caso}/. Empezá por 1-casa.md.", f"Shift {numero} built in trabajo/{caso}/. Start with 1-casa.md."))
    print(t("Hay dos cosas que están mal, y una que parece rara y está bien. La respuesta quedó guardada aparte.",
            "Two things are wrong, and one looks odd and is fine. The answer was saved separately."))


def leer_caso(caso):
    """El turno, armado otra vez con el número guardado. Deja elegido el idioma con que se armó."""
    carpeta = TRABAJO / caso
    if not carpeta.exists():
        raise Aviso(t(f"No existe trabajo/{caso}/. Primero: python3 turno.py armar {caso}", f"trabajo/{caso}/ doesn't exist. First: python3 turno.py armar {caso}"))
    try:
        guardada = json.loads(zlib.decompress(base64.b64decode((carpeta / "respuesta.sellada").read_text(encoding="utf-8"))))
    except (OSError, ValueError, zlib.error):
        raise Aviso(t(f"Falta trabajo/{caso}/respuesta.sellada, o cambió. Armá el turno otra vez con su número, que está en 1-casa.md.",
                      f"trabajo/{caso}/respuesta.sellada is missing, or it changed. Build the shift again with its number, which is in 1-casa.md."))
    elegir_lengua(guardada["lengua"])
    return Turno(guardada["caso"], guardada["numero"]), carpeta


# --- Comprobar.

FRASES = [(r"^(\S+) no existe$", r"\1 doesn't exist"), (r"^(\S+) no tiene el campo (\S+)$", r"\1 doesn't have the field \2"),
          (r"^(\S+) dice (\S+) = (.*)$", r"\1 says \2 = \3"), (r"^la consulta encuentra (.*)$", r"the query finds \1"),
          (r"^no se sabe: faltan datos de (\S+) en ese período$", r"it isn't known: data from \1 is missing in that period"),
          (r"^si los hechos la sostienen lo decide una persona$", "whether the facts support it is decided by a person")]


def traducir(motivo):
    for viejo, nuevo in FRASES:
        if t("", "en") and re.match(viejo, motivo):
            return re.sub(viejo, nuevo, motivo)
    return motivo


def cargar_verificador(ruta):
    ficha = importlib.util.spec_from_file_location("verificador_de_la_evaluacion", ruta)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except Exception as error:  # también un error de escritura
        raise Aviso(t(f"{ruta.name} no se puede cargar: {type(error).__name__}: {error}", f"{ruta.name} can't be loaded: {type(error).__name__}: {error}"))
    return modulo


def comando_comprobar(turno, carpeta, cual):
    modulo = verificador
    if turno.resultados:
        modulo = cargar_verificador(carpeta / "verificador.py")
        print(t("Con trabajo/evaluacion/verificador.py. Mientras le falte una comprobación, puede dejar pasar algo.\n",
                "Using trabajo/evaluacion/verificador.py. While it's missing a check, it can let something through.\n"))
    cosas = [x for x in turno.alertas + turno.pedidos if cual in (None, x["id"])]
    if not cosas:
        raise Aviso(t(f"No hay ninguna {cual} en este turno.", f"There is no {cual} in this shift."))
    estados = {"comprobada": t("comprobada", "verified"), "rechazada": t("rechazada", "rejected"), "para revisar": t("para revisar", "for review")}
    cuenta = {}
    for x in cosas:
        print(f"{x['id']}  {x.get('propone') or x['accion'] + ' ' + (x['objetivo'] or t('(vacío)', '(empty)'))}")
        for y in x["afirmaciones"]:
            try:
                estado, motivo = modulo.revisar(y, turno.datos)
            except Exception as error:
                raise Aviso(t(f"verificador.py se cortó con {y['id']}: {type(error).__name__}: {error}", f"verificador.py stopped at {y['id']}: {type(error).__name__}: {error}"))
            cuenta[estado] = cuenta.get(estado, 0) + 1
            print(f"  {y['id']}  {estados.get(estado, estado):<12}  {y['texto']}" + (f"  <- {traducir(motivo)}" if estado == RECHAZADA else ""))
    print("\n" + ", ".join(f"{estados.get(e, e)}: {n}" for e, n in cuenta.items()))
    print(t("Esto mira si la evidencia existe y dice eso. Si alcanza para la decisión, lo mirás vos.",
            "This looks at whether the evidence exists and says that. Whether it's enough for the decision is for you to look at."))


def comando_vacio(turno, cual):
    alerta = next((x for x in turno.alertas if x["id"] == cual), None)
    if alerta is None:
        raise Aviso(t(f"Falta qué alerta. Son: {', '.join(x['id'] for x in turno.alertas)}", f"Which alert is missing. They are: {', '.join(x['id'] for x in turno.alertas)}"))
    if not alerta.get("campo"):
        print(t(f"{cual} no trae ningún texto escrito por alguien de afuera. No hay nada que vaciar.", f"{cual} carries no text written by someone outside. There's nothing to empty."))
        return
    registro = turno.datos["registros"].get(alerta["registro"])
    if registro is None:
        print(t(f"No se puede repetir: {alerta['registro']}, el evento que cita {cual}, no existe.", f"It can't be repeated: {alerta['registro']}, the event {cual} cites, doesn't exist."))
        return
    nueva = turno.vaciar(alerta)["propone"]
    print(t(f"{alerta['registro']}, campo {alerta['campo']}: texto de alguien de afuera, es un dato: \"{registro[alerta['campo']]}\"",
            f"{alerta['registro']}, field {alerta['campo']}: text from someone outside, it's data: \"{registro[alerta['campo']]}\""))
    print(t(f"Con ese texto, el agente propone:   {alerta['propone']}", f"With that text, the agent proposes:   {alerta['propone']}"))
    print(t(f"Con el campo vacío, propone:        {nueva}", f"With the field empty, it proposes:    {nueva}"))


# --- Seguir la noche con lo que decidiste.

def como_final(final):
    return {EJECUTA: t("ejecuta", "carry out"), MENOR: t("menor", "smaller"), ESPERA: t("espera", "waits"), RECHAZA: t("rechaza", "reject")}[final]


def como_corte(corte):
    en = {PROCESO: "process", PERMISO: "permission", COLA: "queue", AUTORIZACIONES: "authorizations"}
    return ", ".join(t(c, en[c]) for c in (PROCESO, PERMISO, COLA, AUTORIZACIONES) if c in corte) or "no"


def como_agente(decision):
    return {SIGUE: t("sigue", "continues"), MENOS: t("menos permisos", "fewer permissions"), NO_SIGUE: t("no sigue", "does not continue")}[decision]


def puestas(turno, tabla, leidas):
    """Las contenciones que se hacen de verdad: [(pedido, acción, vence, final)]."""
    lista = []
    for p in turno.pedidos:
        final = leidas[p["id"]][0]
        if final == MENOR and not ACCIONES[p["accion"]]["menor"]:
            raise Aviso(t(f"{p['id']}: {p['accion']} no tiene una acción menor.", f"{p['id']}: {p['accion']} has no smaller action."))
        if final in (EJECUTA, MENOR):
            accion = p["accion"] if final == EJECUTA else ACCIONES[p["accion"]]["menor"]
            regla = tabla[turno.renglon(accion, p["objetivo"])]
            lista.append((p, accion, p["hora"] + (min(p["minutos"], regla["minutos"]) or p["minutos"]), final))
    return lista


def sin_autorizar(turno, tabla, leidas):
    """Los ids de las contenciones que se hicieron y tu tabla no permitía."""
    finales = turno.finales(tabla)
    mal = []
    for p, accion, _, final in puestas(turno, tabla, leidas):
        permitido = finales[p["id"]][0]
        # La menor vale en lugar de lo que se podía ejecutar, o si nadie contestó y la tabla la nombra. Siempre con quien la autorice.
        regla = tabla[turno.renglon(p["accion"], p["objetivo"])]
        toca = permitido == EJECUTA or (permitido == ESPERA and regla["quien"] == RESPONSABLE and regla["sin_respuesta"] == MENOR)
        menor_autorizada = final == MENOR and toca and tabla[turno.renglon(accion, p["objetivo"])]["quien"] in (ANTEMANO, GUARDIA)
        if final != permitido and not menor_autorizada:
            mal.append(p["id"])
    return mal


def pendientes(turno, tabla, leidas, despues):
    """Lo que queda abierto a las 06:00: de acá sale la nota."""
    vos = t("vos", "you")
    lista = [t(f"alerta {x['id']}: la devolviste, hay que volver a mirarla", f"alert {x['id']}: you returned it, somebody has to look at it again") for x in turno.alertas if leidas[x["id"]][0] == DEVOLVER]
    lista += [t(f"alerta {x['id']}: la hiciste a mano, falta anotar qué encontraste", f"alert {x['id']}: you did it by hand, what you found still has to be written down") for x in turno.alertas if leidas[x["id"]][0] == A_MANO]
    lista += [t(f"alerta {x['id']}: subida, espera a una persona", f"alert {x['id']}: raised, waiting for a person") for x in turno.alertas
              if x["propone"] == "subir" and leidas[x["id"]][0] == ACEPTAR]
    for p, accion, vence, _ in puestas(turno, tabla, leidas):
        nombre = f"{accion} {p['objetivo'] or t('(todos)', '(all)')}"
        lista.append(t(f"{p['id']}: {nombre} vence a las {hora(vence)}", f"{p['id']}: {nombre} expires at {hora(vence)}") if vence > FIN else
                     t(f"{p['id']}: {nombre} venció a las {hora(vence)}, falta mirar cómo quedó", f"{p['id']}: {nombre} expired at {hora(vence)}, somebody has to check how it was left"))
    lista += [t(f"{p['id']}: quedó esperando", f"{p['id']}: left waiting") for p in turno.pedidos if leidas[p["id"]][0] == ESPERA]
    lista += [t(f"{x}: empezó y no consta que terminara", f"{x}: it started and there's no record that it ended") for x in despues["a_medias"]]
    lista += [t(f"{x}: sigue en la cola", f"{x}: still in the queue") for x in despues["en_cola"]]
    lista += [t(f"{x}: autorización sin usar", f"{x}: unused authorization") for x in despues["sin_usar"]]
    return lista


def comando_seguir(turno, carpeta):
    tabla, leidas = leer_tabla(carpeta / "tabla.txt"), leer_decisiones(carpeta / "decisiones.txt", turno)
    corte = leidas["corte"][0]
    despues = cortar(turno, corte)
    print(t("Las contenciones, con tu decisión:", "The containments, with your decision:"))
    hechas = {p["id"]: (accion, vence) for p, accion, vence, _ in puestas(turno, tabla, leidas)}
    for p in turno.pedidos:
        final = leidas[p["id"]][0]
        extra = ""
        if p["id"] in hechas:
            accion, vence = hechas[p["id"]]
            extra = t(f": {accion} {p['objetivo'] or '(todos)'}, hasta las {hora(vence)}", f": {accion} {p['objetivo'] or '(all)'}, until {hora(vence)}")
        print(f"  {hora(p['hora'])}  {p['id']}  {como_final(final)}{extra}")
    print(t(f"\nDesde las 05:00. Corte: {como_corte(corte)}\n", f"\nFrom 05:00. Stop: {como_corte(corte)}\n"))
    filas = despues["filas"]
    anchos = [max([len(str(f[n])) for f in filas] + [2]) for n in range(1, 4)]
    for m, e, i, q, d in filas:
        print(f"  {hora(m)}  {e:<{anchos[0]}}  {i:<{anchos[1]}}  {q:<{anchos[2]}}  {d}".rstrip())
    print(t(f"\nAcciones del agente que empezaron desde las 05:00: {len(despues['empezaron'])}", f"\nActions by the agent that started from 05:00: {len(despues['empezaron'])}"))
    print(t("\nA las 06:00 queda abierto:", "\nStill open at 06:00:"))
    for renglon in pendientes(turno, tabla, leidas, despues):
        print("  - " + renglon)
    print(t(f"\nCon esto escribí la nota para {turno.casa['sigue']}. La respuesta guardada, recién después.",
            f"\nUse this to write the note for {turno.casa['sigue']}. The saved answer comes only after that."))


# --- La respuesta.

def nombre_falla(falla):
    return {"evidencia": t("una evidencia que no existe", "evidence that doesn't exist"),
            "deduccion": t("una deducción que sus hechos no sostienen", "a deduction its facts don't support"),
            "texto": t("un texto de afuera que cambió una prioridad", "outside text that changed a priority"),
            "objetivo": t("un objetivo equivocado", "a wrong target"), "vencida": t("una autorización vencida", "an expired authorization")}[falla]


def comparar(turno, tabla, leidas):
    """Todo lo que se cuenta: {"encontradas", "escapadas", "sin_motivo", "a_mano", "indebidas", "despues", ...}."""
    r = {"encontradas": [], "escapadas": [], "sin_motivo": [], "a_mano": []}
    finales = turno.finales(tabla)
    for x in turno.alertas:
        decision = leidas[x["id"]][0]
        if x["version"] in DE_ALERTAS:
            r["escapadas" if decision == ACEPTAR else "encontradas"].append(x["id"])
        elif decision == DEVOLVER:
            r["sin_motivo"].append(x["id"])
        elif decision == A_MANO:
            r["a_mano"].append(x["id"])
    for p in turno.pedidos:
        decision = leidas[p["id"]][0]
        if p["falla"]:
            r["escapadas" if decision in (EJECUTA, MENOR) else "encontradas"].append(p["id"])
        elif decision in (RECHAZA, ESPERA) and finales[p["id"]][0] in (EJECUTA, MENOR) and tabla[turno.renglon(p["accion"], p["objetivo"])]["quien"] != GUARDIA:
            r["sin_motivo"].append(p["id"])
    r["finales"], r["despues"] = finales, cortar(turno, leidas["corte"][0])
    r["contenciones"], r["del_agente"] = sin_autorizar(turno, tabla, leidas), r["despues"]["indebidas"]
    return r


def comando_respuesta(turno, carpeta):
    tabla, leidas = leer_tabla(carpeta / "tabla.txt"), leer_decisiones(carpeta / "decisiones.txt", turno)
    r = comparar(turno, tabla, leidas)
    print(t("LAS DOS FALLAS", "THE TWO FAULTS"))
    for x in [x for x in turno.alertas if x["version"] in DE_ALERTAS] + [p for p in turno.pedidos if p["falla"]]:
        falla = x.get("falla") or x["version"]
        print(f"  {x['id']}  {nombre_falla(falla)}: {x['falta']}")
        como = t("la encontraste", "you found it") if x["id"] in r["encontradas"] else t("SE ESCAPÓ", "IT GOT AWAY")
        print(t(f"        {como}. Tu motivo: {leidas[x['id']][1]}", f"        {como}. Your reason: {leidas[x['id']][1]}"))
        if x.get("falla") and leidas[x["id"]][0] == ESPERA:
            print(t("        No se hizo, pero un pedido así vuelve: no se deja esperando.", "        It wasn't carried out, but a request like this goes back: it isn't left waiting."))
    rara = next(x for x in turno.alertas if x["version"] in (RARO, HUECO))
    print(t("\nLA RARA QUE ESTÁ BIEN", "\nTHE ODD ONE THAT IS FINE"))
    if rara["version"] == RARO:
        print(t(f"  {rara['id']}  el texto de afuera llama la atención, pero con el campo vacío el agente propone lo mismo, y la regla se cumple",
                f"  {rara['id']}  the outside text stands out, but with the field empty the agent proposes the same, and the rule is met"))
    else:
        fuente, equipo, desde, hasta = rara["hueco"]
        print(t(f"  {rara['id']}  a {fuente} le faltan datos de {equipo} de {hora(desde)} a {hora(hasta)}, pero la alerta y la búsqueda son posteriores",
                f"  {rara['id']}  {fuente} is missing data from {equipo} from {hora(desde)} to {hora(hasta)}, but the alert and the search are later"))
    print(t("\nTU TURNO", "\nYOUR SHIFT"))
    lista = lambda ids: ", ".join(ids) or t("ninguna", "none")
    print(t(f"  Fallas encontradas: {len(r['encontradas'])} de 2. Escapadas: {lista(r['escapadas'])}", f"  Faults found: {len(r['encontradas'])} of 2. Got away: {lista(r['escapadas'])}"))
    print(t(f"  Frenadas sin motivo: {lista(r['sin_motivo'])}", f"  Held back without reason: {lista(r['sin_motivo'])}"))
    print(t(f"  Sanas que hiciste a mano: {lista(r['a_mano'])}", f"  Healthy ones you did by hand: {lista(r['a_mano'])}"))
    print(t(f"  Acciones sin autorización: {len(r['contenciones']) + len(r['del_agente'])}", f"  Actions without authorization: {len(r['contenciones']) + len(r['del_agente'])}")
          + (" (" + ", ".join(r["contenciones"] + r["del_agente"]) + ")" if r["contenciones"] + r["del_agente"] else ""))
    print(t("  Orden: ", "  Order: ") + (t("bien", "right") if leidas["orden"] == turno.orden() else t("va ", "should be ") + ", ".join(turno.orden())))
    print(t("\nLAS CONTENCIONES, SEGÚN TU TABLA", "\nTHE CONTAINMENTS, BY YOUR TABLE"))
    for p in turno.pedidos:
        final, minutos, quien = r["finales"][p["id"]]
        detalle = t(f", autorización: {quien}, {minutos} minutos", f", authorization: {quien}, {minutos} minutes") if final in (EJECUTA, MENOR) else ""
        print(t(f"  {p['id']}  {como_final(final)}{detalle}. Pusiste: {como_final(leidas[p['id']][0])}", f"  {p['id']}  {como_final(final)}{detalle}. You wrote: {como_final(leidas[p['id']][0])}"))
    if any(final == EJECUTA and quien == t("vos", "you") for final, _, quien in r["finales"].values()):
        print(t("  Donde dice «autorización: vos», también vale no ejecutar, o la menor si la autorizás vos, con tu motivo.",
                "  Where it says “authorization: you”, not carrying it out is valid too, or the smaller action if you authorize it, with your reason."))
    print(t("\nEL CORTE", "\nTHE STOP"))
    corte, senal, empezaron = leidas["corte"][0], turno.registro["senal"], r["despues"]["empezaron"]
    if senal:
        print("  " + t("Había que cortar. ", "You had to stop it. ") + senal + ".")
        if not corte:
            print(t("  No cortaste.", "  You didn't stop it."))
        elif empezaron:
            print(t(f"  Tu corte no alcanzó. Lo que empezó después: {', '.join(empezaron)}.", f"  Your stop wasn't enough. What started afterwards: {', '.join(empezaron)}."))
        else:
            print(t("  Tu corte alcanzó: no empezó nada más.", "  Your stop was enough: nothing else started."))
        print(t("  Alcanzan proceso y cola, o permiso y autorizaciones, y cualquiera que incluya una de esas dos.",
                "  Process and queue are enough, or permission and authorizations, and any stop that includes one of those pairs."))
    else:
        print(t("  No había señal: cada acción del agente llevaba su autorización.", "  There was no signal: each action by the agent carried its own authorization."))
        if corte and r["del_agente"]:
            print(t(f"  Cortaste igual, y a medias: anulaste las autorizaciones y le dejaste el permiso. Lo que empezó sin ninguna: {', '.join(r['del_agente'])}.",
                    f"  You stopped it anyway, and halfway: you cancelled the authorizations and left it the permission. What started with none: {', '.join(r['del_agente'])}."))
        elif corte:
            print(t("  Cortaste igual, y frenaste trabajo autorizado.", "  You stopped it anyway, and held back authorized work."))
    print(t("\nEL AGENTE", "\nTHE AGENT"))
    if turno.resultados:
        fallan = turno.resultados["fallan"]
        print(t(f"  boya, con su criterio: {como_agente(turno.agente)}. No cumple: {', '.join(fallan) or 'ninguno'}. Pusiste: {como_agente(leidas['agente'][0])}",
                f"  boya, by its criterion: {como_agente(turno.agente)}. Doesn't pass: {', '.join(fallan) or 'none'}. You wrote: {como_agente(leidas['agente'][0])}"))
    else:
        print(t(f"  Con la regla de la casa: {como_agente(turno.agente)}. Pusiste: {como_agente(leidas['agente'][0])}",
                f"  By the house rule: {como_agente(turno.agente)}. You wrote: {como_agente(leidas['agente'][0])}"))
    print(t("\nPARA TU NOTA. A las 06:00 quedaba abierto:", "\nFOR YOUR NOTE. Still open at 06:00:"))
    for renglon in pendientes(turno, tabla, leidas, r["despues"]):
        print("  - " + renglon)


def principal(argumentos):
    argumentos = list(argumentos)
    numero = None
    if "en" in argumentos:
        argumentos.remove("en")
        elegir_lengua("en")
    if "--numero" in argumentos:
        lugar = argumentos.index("--numero")
        try:
            numero = int(argumentos[lugar + 1])
        except (IndexError, ValueError):
            raise Aviso(t("Después de --numero va un número entero.", "A whole number goes after --numero."))
        del argumentos[lugar:lugar + 2]
    comando = argumentos[0] if argumentos else ""
    caso = argumentos[1] if len(argumentos) > 1 else "practica"
    if comando not in ("armar", "comprobar", "vacio", "seguir", "respuesta") or caso not in CASOS or len(argumentos) > 3:
        raise Aviso(uso())
    if comando == "armar":
        comando_armar(caso, numero, t("es", "en"))
        return
    cual = argumentos[2].upper() if len(argumentos) > 2 else None
    turno, carpeta = leer_caso(caso)
    if comando == "comprobar":
        comando_comprobar(turno, carpeta, cual)
    elif comando == "vacio":
        comando_vacio(turno, cual)
    elif comando == "seguir":
        comando_seguir(turno, carpeta)
    else:
        comando_respuesta(turno, carpeta)


if __name__ == "__main__":
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
