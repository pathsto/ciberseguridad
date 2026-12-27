#!/usr/bin/env python3
"""Revisa lo que escribiste en trabajo/. Uso: python3 revisar.py [tabla|declaraciones|filas|bitacora|respuestas]

Tiene las respuestas de la práctica: abrilo después de terminar.
"""
import re
import sys
from datetime import timedelta

import comun
from comun import MOMENTOS, NIVELES, PERSONAS, TRABAJO, Aviso, hora, simple, t

fallas, avisos = [], []


def falla(es, en):
    fallas.append(t(es, en))


def mira(es, en):
    avisos.append(t(es, en))


def hora_corta(valor, base):
    """La primera hora que aparece: completa, o HH:MM del mismo día que base. Lo demás del texto no se mira."""
    completa = re.search(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d)?Z", valor)
    if completa:
        return hora(completa[0])
    corta = re.search(r"\b(\d\d?):(\d\d)", valor)
    if corta and int(corta[1]) < 24 and int(corta[2]) < 60:
        return base.replace(hour=int(corta[1]), minute=int(corta[2]), second=0)
    return None


def nombres(valor):
    return [p for p in PERSONAS if re.search(rf"\b{p}\b", simple(valor))]


# --- tabla ---

def tabla():
    datos = comun.leer_tabla(comun.leer(TRABAJO / "tabla.txt"))
    fallas.extend(comun.problemas_tabla(datos))
    limites = [comun.minutos(datos[n]["revisar"]) for n in NIVELES]
    if all(limites) and limites != sorted(limites):
        mira("un nivel más alto se revisa menos seguido que uno más bajo", "a higher level is checked less often than a lower one")
    for nivel in ("alto", "medio"):
        if datos[nivel]["corte"] and len(nombres(datos[nivel]["corte"])) < 2 and "dirig" not in simple(datos[nivel]["corte"]) and "lead" not in simple(datos[nivel]["corte"]):
            mira(f"[{nivel}] ¿quién autoriza un corte si esa persona no contesta, o si el caso la toca?",
                 f"[{nivel}] who authorises a cut if that person does not answer, or if the case involves them?")
    return datos


# --- declaraciones ---

# Con cualquier tabla: en estos momentos hay algo abierto que nadie explicó o que sigue frenando el trabajo.
ABIERTOS = [(1, 2), (1, 3), (2, 1), (2, 2), (4, 2), (4, 3)]
# Desde ese momento se sabe que la cuenta sospechosa es la suya.
DUENOS = {(1, 2): "lucia", (1, 3): "lucia", (4, 2): "ivan", (4, 3): "ivan"}
ESTADOS = {"abierto": "abierto", "cerrado": "cerrado", "no es incidente": "no", "no es un incidente": "no"}


def declaraciones():
    datos = comun.leer_tabla(comun.leer(TRABAJO / "tabla.txt"))
    if comun.problemas_tabla(datos):
        raise Aviso(t("Primero completá la tabla: python3 revisar.py tabla", "First complete the table: python3 revisar.py tabla"))
    hechas = comun.leer_declaraciones(comun.leer(TRABAJO / "declaraciones.txt"))
    casos = comun.leer_casos()
    altura = {}
    for clave in MOMENTOS:
        d = {**{campo: "" for campo in comun.CAMPOS}, **hechas.get(clave, {})}
        donde = t(f"caso {clave[0]}, momento {clave[1]}", f"case {clave[0]}, moment {clave[1]}")
        ahora = hora(casos[clave][0])
        estado = ESTADOS.get(simple(d["estado"]).rstrip("."))
        if not d["se sabe"]:
            falla(f"{donde}: falta «se sabe»", f"{donde}: “se sabe” is missing")
        if not estado:
            falla(f"{donde}: «estado» es abierto, cerrado o no es incidente", f"{donde}: “estado” is abierto, cerrado or no es incidente")
            continue
        altura[clave] = 0
        if clave in ABIERTOS and estado != "abierto":
            falla(f"{donde}: hay algo sin explicar o sin arreglar. Si ninguna fila lo cubre, agregá una y volvé a pasarla por todos los casos",
                  f"{donde}: something is unexplained or not fixed. If no row covers it, add one and go through every case with it again")
        if clave[0] == 3 and estado == "abierto":
            aviso = (f"{donde}: el corte estaba anotado, tenía quién lo autorizara y terminó a tiempo. ¿Qué queda abierto?",
                     f"{donde}: the cut was written down, authorised and ended on time. What is still open?")
            (falla if clave[1] == 3 else mira)(*aviso)
        if estado != "abierto":
            continue
        nivel, fila = simple(d["nivel"]), simple(d["fila"])
        if nivel not in NIVELES:
            falla(f"{donde}: «nivel» es alto, medio o bajo", f"{donde}: “nivel” is alto, medio or bajo")
        elif not datos[nivel]["filas"].get(fila):
            falla(f"{donde}: «fila» no nombra una fila completa de [{nivel}] en tu tabla", f"{donde}: “fila” does not name a complete row of [{nivel}] in your table")
        else:
            altura[clave] = 3 - NIVELES.index(nivel)
        quienes = nombres(d["dirige"])
        if len(quienes) != 1:
            falla(f"{donde}: dirige una sola persona, y «dirige» nombra {len(quienes)}", f"{donde}: exactly one person leads, and “dirige” names {len(quienes)}")
        elif DUENOS.get(clave) == quienes[0]:
            falla(f"{donde}: la cuenta sospechosa es de quien dirige", f"{donde}: the suspicious account belongs to the person leading")
        desde = hora_corta(d["desde"], ahora)
        if desde and desde > ahora:
            falla(f"{donde}: «desde» es posterior a la declaración", f"{donde}: “desde” is later than the declaration")
        elif not desde and not re.search(r"\bno se sabe\b|\bno sabemos\b|\bnot known\b|\bunknown\b|\bdon.t know\b", simple(d["desde"])):
            falla(f"{donde}: «desde» lleva una hora, como 11:32, o «no se sabe»", f"{donde}: “desde” takes a time, such as 11:32, or “not known”")
        control = hora_corta(d["proximo control"], ahora)
        if not control or control <= ahora:
            falla(f"{donde}: «proximo control» lleva una hora posterior a la declaración", f"{donde}: “proximo control” takes a time later than the declaration")
        elif nivel in NIVELES and control > ahora + timedelta(minutes=comun.minutos(datos[nivel]["revisar"])):
            falla(f"{donde}: tu tabla pide revisar el nivel {nivel} antes de esa hora", f"{donde}: your table asks for level {nivel} to be checked before that time")
        if not d["para cerrar"]:
            falla(f"{donde}: falta «para cerrar»", f"{donde}: “para cerrar” is missing")
    if not fallas:
        if altura[1, 3] <= altura[1, 1]:
            mira("el caso 1 no sube con tu tabla: ¿un horario mal puesto y una lista descargada piden lo mismo?",
                 "case 1 does not go up with your table: do a wrong time and a downloaded list call for the same thing?")
        if altura[2, 3] >= altura[2, 1]:
            mira("el caso 2 no baja con tu tabla: ¿el silencio al aire y un agente en pausa piden lo mismo?",
                 "case 2 does not go down with your table: do silence on the air and a paused agent call for the same thing?")
    antes = TRABAJO / "tabla-antes.txt"
    if antes.is_file() and comun.leer_tabla(comun.leer(antes)) != datos:
        mira("tu tabla cambió después de ver los casos. Vale si anotaste por qué y la volviste a pasar por los cuatro",
             "your table changed after you saw the cases. That is fine if you wrote down why and went through all four again")


def filas():
    """Junta los momentos que citan la misma fila, para compararlos."""
    datos = comun.leer_tabla(comun.leer(TRABAJO / "tabla.txt"))
    hechas = comun.leer_declaraciones(comun.leer(TRABAJO / "declaraciones.txt"))
    for nivel in NIVELES:
        for fila, que in datos[nivel]["filas"].items():
            print(f"{fila}: {que}")
            citan = [c for c in sorted(hechas) if simple(hechas[c].get("estado", "")) == "abierto" and simple(hechas[c].get("fila", "")) == fila]
            for c in citan:
                print(f"   {c[0]}-{c[1]}  {hechas[c].get('se sabe', '')}")
            if not citan:
                print(t("   (ningún momento)", "   (no moment)"))
    resto = [c for c in sorted(hechas) if simple(hechas[c].get("estado", "")) not in ("abierto", "")]
    print(t("sin nivel: ", "no level: ") + (", ".join(f"{c[0]}-{c[1]}" for c in resto) or "-"))


# --- bitácora ---

NO_CONSTA = (r"\bno consta\b|\bsin motivo\b|\bnadie (lo )?(dijo|explico)\b|\bnobody said\b|\bno (lo |se )?(dice|dijo|explica|explico)\b|^no se sabe\W*$|^no se sabe\W* (nadie|ningun|el chat|el mensaje|marta)\b"
             r"|\bnot (stated|given|said|recorded)\b|\bno reason\b|\b(did|does) ?n.t say\b|^not known\W*$")
# Quién dice que algo ya está hecho. Los demás mensajes piden, anuncian, cuentan o preguntan.
HECHAS = {"m08", "m09", "m10", "m12", "m14", "m20", "m22", "m23"}
ANUNCIOS = {"m05", "m07", "m11", "m19", "m30"}


def mensajes(fila):
    return re.findall(r"\bm\d+\b", fila["evidencia"].lower())


def niveles(fila):
    """(nivel, filas citadas) que fija una decisión, o None. En «de medio a alto, por alto-2», vale el de la fila."""
    que = simple(fila["que"])
    nombrados = re.findall(r"\b(alto|medio|bajo)\b(?!-\d)", que)
    if fila["tipo"] != "decision" or not re.search(r"\b(nivel|level)\b", que) or not nombrados:
        return None
    citadas = re.findall(r"\b(?:alto|medio|bajo)-\d+\b", f"{que} {simple(fila['motivo'])}")
    con_fila = [n for n in nombrados if any(c.startswith(n) for c in citadas)]
    return (con_fila or nombrados)[-1], citadas


def dirigen(fila):
    if fila["tipo"] != "decision":
        return []
    return sorted(set(re.findall(rf"\bdirige:? ({'|'.join(PERSONAS)})\b", simple(fila["que"]))))


def leer_valida():
    """La bitácora con sus horas, después de revisar la forma. Devuelve (todas, vigentes)."""
    chat = comun.leer_chat()
    todas = comun.leer_bitacora(comun.leer(TRABAJO / "bitacora.csv"))
    if not todas:
        raise Aviso(t("Tu bitácora todavía está vacía.", "Your log is still empty."))
    anterior = None
    for i, f in enumerate(todas, 1):
        donde = t(f"entrada {f['numero'] or '?'}", f"entry {f['numero'] or '?'}")
        f["tipo"] = simple(f["tipo"])
        if f["numero"] != str(i):
            falla(f"{donde}: los números van de uno en uno, y acá toca {i}", f"{donde}: numbers go one by one, and this should be {i}")
        for campo in ("quien", "que", "evidencia"):
            if not f[campo]:
                falla(f"{donde}: falta «{campo}»", f"{donde}: “{campo}” is missing")
        if f["tipo"] not in ("hecho", "decision", "accion", "pregunta"):
            falla(f"{donde}: «tipo» es hecho, decision, accion o pregunta", f"{donde}: “tipo” is hecho, decision, accion or pregunta")
        if f["tipo"] == "decision" and not f["motivo"]:
            falla(f"{donde}: una decisión lleva motivo. Si nadie lo dijo, `no consta`", f"{donde}: a decision needs a reason. If nobody gave one, `no consta`")
        citados = mensajes(f)
        ajenos = [m for m in citados if m not in chat]
        if f["evidencia"] and (not citados or ajenos):
            falla(f"{donde}: «evidencia» cita mensajes que existen, como m04 ({f['evidencia']})", f"{donde}: “evidencia” cites messages that exist, such as m04 ({f['evidencia']})")
        f["mensajes"] = {m for m in citados if m in chat}
        f["hecho"], f["anotado"] = hora(f["hora_hecho"]), hora(f["hora_anotado"])
        if not f["hecho"] or not f["anotado"]:
            falla(f"{donde}: las dos horas van en UTC y así: 2027-06-10T11:52:00Z", f"{donde}: both times go in UTC, like this: 2027-06-10T11:52:00Z")
        else:
            if f["hecho"] > f["anotado"]:
                falla(f"{donde}: se anotó antes de que pasara", f"{donde}: it was noted before it happened")
            ultimo = max((chat[m][0] for m in f["mensajes"]), default=None)
            if ultimo and f["anotado"] < ultimo:
                falla(f"{donde}: se anotó antes de que existiera el mensaje que cita. ¿Pasaste la hora a UTC?",
                      f"{donde}: it was noted before the message it cites existed. Did you convert the time to UTC?")
            if anterior and f["anotado"] < anterior:
                falla(f"{donde}: «hora_anotado» es anterior a la de la entrada de arriba", f"{donde}: “hora_anotado” is earlier than in the entry above")
            anterior = f["anotado"]
        if f["corrige"]:
            if not re.fullmatch(r"\d+", f["corrige"]) or not 1 <= int(f["corrige"]) < i:
                falla(f"{donde}: «corrige» lleva el número de una entrada anterior", f"{donde}: “corrige” takes the number of an earlier entry")
    corregidas = {f["corrige"] for f in todas}
    return todas, [f for f in todas if f["numero"] not in corregidas]


def quien_dirige(vigentes):
    """[(desde, persona, fila)], en orden."""
    return sorted(((f["hecho"], p, f) for f in vigentes for p in dirigen(f)), key=lambda x: (x[0], int(x[2]["numero"])))


def bitacora():
    todas, vigentes = leer_valida()
    if fallas:
        return
    chat = comun.leer_chat()

    def con(*ids):
        return [f for f in vigentes if f["mensajes"] & set(ids)]

    # Quién dirige, en todo momento
    for f in vigentes:
        if len(dirigen(f)) > 1:
            falla(f"entrada {f['numero']}: nombra a dos personas que dirigen", f"entry {f['numero']}: it names two people leading")
        if niveles(f):
            nivel, citadas = niveles(f)
            buenas = comun.leer_tabla(comun.texto("tabla-radio"))[nivel]["filas"]
            if not any(c in buenas for c in citadas):
                falla(f"entrada {f['numero']}: el nivel {nivel} no cita su fila de la tabla de la radio, como {nivel}-1",
                      f"entry {f['numero']}: level {nivel} does not cite its row in the radio's table, such as {nivel}-1")
    turnos = quien_dirige(vigentes)
    primero = chat["m04"][0]
    if not turnos or turnos[0][0] != primero:
        falla("no encuentro quién dirige desde que se declaró, a las 11:58. En una decisión de esa hora, escribí seguido: Dirige marta",
              "I can't find who leads from the moment it was declared, at 11:58. In a decision with that time, write it together: Dirige marta")
    for a, b in zip(turnos, turnos[1:]):
        if a[0] == b[0] and a[1] != b[1]:
            falla(f"entradas {a[2]['numero']} y {b[2]['numero']}: a la misma hora dirigen dos personas", f"entries {a[2]['numero']} and {b[2]['numero']}: two people lead at the same time")
    for desde, persona, f in turnos:
        if persona == "ivan" and (desde < chat["m26"][0] or "m26" not in f["mensajes"]):
            falla(f"entrada {f['numero']}: Iván dirige desde que contesta que sí, no desde que se lo piden", f"entry {f['numero']}: Iván leads from when he says yes, not from when he is asked")
        if persona == "lucia" or (persona == "marta" and desde > chat["m26"][0]):
            falla(f"entrada {f['numero']}: ningún mensaje dice que dirija {persona} desde esa hora", f"entry {f['numero']}: no message says {persona} leads from that time")
    if turnos and turnos[-1][1] != "ivan":
        falla("falta el cambio de quien dirige", "the change of who leads is missing")
    # Los dos niveles
    fijados = [(f["hecho"], niveles(f)[0], f) for f in vigentes if niveles(f)]
    for nivel, mensaje in (("medio", "m04"), ("alto", "m24")):
        if not any(n == nivel and mensaje in f["mensajes"] for _, n, f in fijados):
            falla(f"falta la decisión que pone el nivel {nivel}, con su mensaje. Escribila como: Nivel {nivel}, por {nivel}-2",
                  f"the decision setting level {nivel} is missing, with its message. Write it like this: Nivel {nivel}, por {nivel}-2")
    # Una acción anunciada que nadie hizo
    for f in vigentes:
        if f["tipo"] == "accion" and f["mensajes"] & ANUNCIOS and not f["mensajes"] & HECHAS:
            falla(f"entrada {f['numero']}: ese mensaje pide o anuncia algo. Es una acción cuando alguien dice que lo hizo",
                  f"entry {f['numero']}: that message asks for or announces something. It is an action when someone says they did it")
    if not [f for f in con("m28", "m29") if f["tipo"] == "hecho"]:
        falla("falta el hecho de que algo anunciado no se hizo. Buscalo en los últimos diez mensajes", "the fact that something announced was not done is missing. Look in the last ten messages")
    # Un hecho contado media hora más tarde
    tarde = [f for f in con("m18") if f["tipo"] == "hecho"]
    if not tarde:
        falla("falta un hecho que alguien contó tarde. Buscalo entre m11 y m20", "a fact someone reported late is missing. Look between m11 and m20")
    for f in tarde:
        if f["hecho"].strftime("%H:%M") != "12:03":
            falla(f"entrada {f['numero']}: «hora_hecho» es cuándo pasó, no cuándo se contó", f"entry {f['numero']}: “hora_hecho” is when it happened, not when it was reported")
    # Una decisión sin motivo
    muda = [f for f in con("m11") if f["tipo"] == "decision"]
    if not muda:
        falla("falta una decisión. Buscala entre m11 y m20", "a decision is missing. Look between m11 and m20")
    for f in muda:
        if not re.search(NO_CONSTA, simple(f["motivo"])):
            falla(f"entrada {f['numero']}: ¿qué mensaje dice ese motivo? Si ninguno, `no consta`", f"entry {f['numero']}: which message gives that reason? If none does, `no consta`")
    # Dos mensajes que se contradicen
    por_numero = {f["numero"]: f for f in todas}
    arreglos = [f for f in todas if f["corrige"] and f["mensajes"] & {"m20", "m21"}]
    if not any(por_numero[f["corrige"]]["mensajes"] & {"m15", "m16"} for f in arreglos):
        falla("dos mensajes se contradicen y otro lo resuelve. La entrada que lo resuelve lleva en «corrige» la que quedó mal o sin resolver",
              "two messages contradict each other and another settles it. The entry that settles it has, in “corrige”, the one that was wrong or unsettled")
    for f in vigentes:
        if f["tipo"] == "decision" and re.search(NO_CONSTA, simple(f["motivo"])) and "m11" not in f["mensajes"]:
            mira(f"entrada {f['numero']}: ¿seguro que ningún mensaje da el motivo?", f"entry {f['numero']}: are you sure no message gives the reason?")
        if f["tipo"] == "hecho" and f["mensajes"] and f["mensajes"] <= ANUNCIOS:
            mira(f"entrada {f['numero']}: ese mensaje pide o anuncia algo. ¿Tu frase dice que ya está hecho?",
                 f"entry {f['numero']}: that message asks for or announces something. Does your sentence say it is already done?")
        if f["tipo"] == "hecho" and f["mensajes"] == {"m23"} and f["hecho"].strftime("%H:%M") != "11:12":
            mira(f"entrada {f['numero']}: ¿a qué hora fue la descarga?", f"entry {f['numero']}: at what time was the download?")
    if not fallas:
        print(t("Dirige:", "Leading:"))
        for i, (desde, persona, f) in enumerate(turnos):
            hasta = turnos[i + 1][0].strftime("%H:%M") if i + 1 < len(turnos) else t("el final", "the end")
            print(f"  {desde:%H:%M} → {hasta}  {persona} ({t('entrada', 'entry')} {f['numero']})")


# --- respuestas ---

CLAVES = r"clave|contrasena|password|sesion|session"
NO_COPIA = (r"n['’]t\b|\bfalta\b|\bno\b|\bnadie\b|\bnobody\b|\bnot\b|\bno one\b|pendiente|pending"
            r"|\bsin que\b|\bsin ((el|la|un|una|ningun|ninguna) )?(copia|respaldo|backup|registro|constancia|evidencia)|\bsin \w+[aei]r(se|l[ao]|)\b|\bsin (copia|hacer)"
            r"|\bnever( \w+){0,3} (cop(y|ied)|done|did|happened)\b|\bwithout (a |any |the |being )?cop(y|ies|ied)\b|\b(still|yet)( \w+){0,2} to (be )?(do|done|cop(y|ied))\b"
            r"|\b(nunca|jamas)( \w+){0,3} (copi(o|ado|ada|aron)|hizo|hecho|hicieron)\b")
# «Sin problemas» dice cómo salió, no que falte hacerlo.
SIN_PROBLEMAS = r"\b(no|sin|ningun|without|not)( (hubo|tuvo|hay|haber|tener|ningun|un|any|a|constancia|evidencia|de|que|haya|habido|hubiera))* (problema|inconveniente|error|falla|problem|issue|trouble)\w*"

# La respuesta 5, con otras palabras: «nadie lo dijo», «it isn't stated».
SIN_MOTIVO = (NO_CONSTA + r"|\b(no|nadie|ningun\w*)\b[^,.;]{0,25}\b(dice|dijo|dio|da|explica|figura|aparece|trae|anotado|sabe)\b"
              r"|\bno hay\b[^,.;]{0,15}\b(motivo|razon|explicacion)\b|\bdesconocid"
              r"|(\b(not|no|nobody|none|never)\b|n['’]t\b)[^,.;]{0,25}\b(stated|given|give|gave|said|say|says|recorded|known|reason|written)\b|\bunknown\b|\bgave none\b")


def correcta(n, r):
    if n == 1:
        # Puede nombrar las 11:35 si dice que no es esa: «11:20. El de las 11:35 es el segundo»
        descarta = (r"\b(no|not)\b[^\d,.;]*11:35|11:35[^\d]*\b(segundo|second)\b|\b(segundo|second)\b[^\d]*11:35")
        return "11:20" in r and ("11:35" not in r or bool(re.search(descarta, r)))
    if n == 2:
        orden = re.findall(r"marta|ivan|lucia", r)
        if re.search(r"marta\D*13:05\D*ivan\D*12:40|13:05\D*marta\D*12:40\D*ivan", r):
            return False
        return orden[:2] == ["marta", "ivan"] or bool(re.search(r"12:40\D*marta|marta\D*12:40", r) and re.search(r"13:05\D*ivan|ivan\D*13:05", r))
    if n == 3:
        return "alto-2" in r
    if n == 4:
        return bool(re.search(NO_COPIA, re.sub(SIN_PROBLEMAS, " ", r))) and not re.match(r"(si|yes)\b(?!.*(falta|pendiente|pending))", r)
    if n == 5:
        return bool(re.search(NO_CONSTA, r)) or bool(re.search(SIN_MOTIVO, r)) and not re.match(r"(porque|para|por|because|so|to)\b", r)
    if n == 6:
        return "12:03" in r
    if n == 7:
        return bool(re.search(CLAVES, r)) and "12:08" in r
    return "13:20" in r


def esta(n, citadas):
    """¿La respuesta sale de las entradas citadas?"""
    todo = simple(" ".join(f"{f['que']} {f['motivo']} {f['hora_hecho'][11:16]} {f['hora_anotado'][11:16]}" for f in citadas))
    hechos = simple(" ".join(f"{f['que']} {f['hora_hecho'][11:16]}" for f in citadas))
    if n == 1:
        return "11:20" in hechos
    if n == 2:
        return {p for f in citadas for p in dirigen(f)} == {"marta", "ivan"}
    if n == 3:
        return "alto-2" in todo
    if n == 4:
        return any(f["mensajes"] & {"m28", "m29", "m30"} for f in citadas) and bool(re.search(NO_COPIA, todo))
    if n == 5:
        return any("m11" in f["mensajes"] and re.search(NO_CONSTA, simple(f["motivo"])) for f in citadas)
    if n == 6:
        return "12:03" in hechos
    if n == 7:
        return bool(re.search(CLAVES, todo)) and "12:08" in todo
    return "13:20" in todo


def respuestas():
    todas, vigentes = leer_valida()
    if fallas:
        raise Aviso(t("Primero arreglá la bitácora: python3 revisar.py bitacora", "First fix the log: python3 revisar.py bitacora"))
    partes = comun.bloques(comun.leer(TRABAJO / "respuestas.txt"))
    for n in range(1, 9):
        d = comun.pares(partes.get(str(n), []), lambda c: c in ("respuesta", "entradas"))
        dicha = simple(d.get("respuesta", ""))
        if not dicha:
            falla(f"{n}. sin contestar", f"{n}. not answered")
            continue
        if dicha.rstrip(".") in ("falta", "missing"):
            falla(f"{n}. faltaba en tu bitácora. Volvé al chat, agregá la entrada al final y contestá de nuevo",
                  f"{n}. it was missing from your log. Go back to the chat, add the entry at the end and answer again")
            continue
        numeros = re.findall(r"\d+", d.get("entradas", ""))
        citadas = [f for f in vigentes if f["numero"] in numeros]
        viejas = sorted(set(numeros) & {f["numero"] for f in todas} - {f["numero"] for f in vigentes}, key=int)
        if not correcta(n, dicha):
            falla(f"{n}. no coincide con el chat", f"{n}. it does not match the chat")
        elif not citadas or not esta(n, citadas):
            otra = t(f" (la {', '.join(viejas)} está corregida por otra)", f" ({', '.join(viejas)} is corrected by another one)") if viejas else ""
            falla(f"{n}. es correcta, pero no sale de las entradas que citás{otra}. Si la pusiste de memoria, faltaba",
                  f"{n}. it is right, but it does not come from the entries you cite{otra}. If you wrote it from memory, it was missing")


PARTES = {"tabla": tabla, "declaraciones": declaraciones, "filas": filas, "bitacora": bitacora, "respuestas": respuestas}


def main():
    pedidas = sys.argv[1:] or ["tabla", "declaraciones", "bitacora", "respuestas"]
    if any(p not in PARTES for p in pedidas):
        sys.exit("python3 revisar.py [tabla|declaraciones|filas|bitacora|respuestas]")
    mal = False
    for parte in pedidas:
        fallas.clear()
        avisos.clear()
        try:
            PARTES[parte]()
        except Aviso as aviso:
            fallas.append(str(aviso))
        for f in fallas:
            print(f"{t('FALLA', 'FAIL')}  {f}")
        for a in avisos:
            print(f"{t('mirá', 'look')}   {a}")
        if fallas:
            mal = True
        elif parte != "filas":
            print(f"{t('bien', 'ok')}   {parte}")
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    main()
