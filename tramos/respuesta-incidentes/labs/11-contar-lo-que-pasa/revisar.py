#!/usr/bin/env python3
"""Revisa los avisos de trabajo/. Uso: python3 revisar.py [1|2|3|reparado]

Mira que las citas existan, que no sean posteriores y qué renglones faltan. No lee si una frase es cierta.
Tiene parte de las respuestas: abrilo después de terminar.
"""
import re
import sys
from datetime import datetime

import comun
from comun import GRUPOS, HORAS, HORA_PISTA, RENGLONES, TRABAJO, Aviso, nombre, simple, t

PALABRAS = 40
CANALES = {"correo": r"correo|mail", "chat": r"chat", "telefono": r"telefono|phone", "persona": r"persona|person",
           "aire": r"\baire\b|\bair\b", "pagina": r"pagina|website|\bpage\b", "puerta": r"puerta|door"}
PUBLICOS = {"aire", "pagina", "puerta"}
# Decir que algo no se sabe, con las formas más comunes.
NO_SE_SABE = (r"\bno (lo )?(sabemos|se sabe)\b|\bnadie (lo )?sabe\b|\bsin saber(se)?\b|\bfalta(n)? saber\b|\bdesconocemos\b"
              r"|\bse desconoce\b|\bno se conoce\b|\bno (esta|hay|tenemos) (confirma\w+|certeza|claro)\b|\bno (pudimos|podemos) confirmar\b|\bsin confirmar\b|\b(not|isn't|haven't|hasn't)( yet)?( been)? confirmed\b|\bunclear\b|\bcan(no|')t confirm\b"
              r"|\bwe (still )?(do not|don't)( yet)?( know)|\bnot( yet)? known\b|\bisn't known\b|\bunknown\b|\b(nobody|no one) knows\b")
CORRIGE = (r"dij|deci|aviso|informamos|informaron|informado|anunciamos|escrib|anterior|publicamos|cierto|falso|equivoc|\bmal\b|correg|rectific"
           r"|\bsaid\b|\btold\b|\bwrote\b|\binformed\b|\breported\b|\bannounced\b|\bupdates?\b|notice|earlier|wrong|mistake|correct|\btrue\b")
CALMA = r"tranquil|a salvo|seguros?\b|bajo control|garantiz|no hay peligro|100 ?%|\bsafe\b|\bsecure\b|under control|guarantee|no danger|don't worry|do not worry"
# Una fecha no es una hora: «14 de octubre», «14/10», «el 14», «viernes 15», «October 14».
FECHA = (r"\b(\d{4}-)?\d{1,2}[/-]\d{1,2}([/-]\d{2,4})?\b|\b\d{1,2}(st|nd|rd|th)\b|\b\d{1,2}(st|nd|rd|th)?( de| of)? (octubre|october)\b|\boctober \d{1,2}(st|nd|rd|th)?\b"
         r"|\b(el|del|jueves|viernes|thursday|friday),? 1[45]\b(?![:.]\d| ?(h|hs|horas|am|pm|a\.m|p\.m)\b)")
VAGO = r"\bpronto\b|en breve|enseguida|a la brevedad|en un rato|cuanto antes|\bsoon\b|shortly|as soon as possible"
# Lo que le permitiría a cualquiera probar la misma entrada, que sigue abierta en los momentos 1 y 2.
DETALLE = r"operador ?2|fonoteca"
# Lo que cada grupo necesita para hacer algo a esa hora: si falta, es una pregunta y no una falla.
PEDIDOS = {
    (1, "equipo"): ({12}, "¿el equipo se entera de qué canales no puede usar?", "does the team learn which channels it can't use?"),
    (1, "direccion"): ({14}, "¿la comisión sabe qué tiene que contestar, y antes de qué hora?", "does the board know what it has to answer, and by what time?"),
    (1, "usuarios"): ({6, 7}, "¿quien tiene turno hoy sabe si tiene que ir?", "do people with a booking today know whether to come?"),
    (2, "equipo"): ({12}, "¿el equipo sabe si ya puede volver a usar el correo y el chat?", "does the team know whether it can use email and the chat again?"),
    (2, "direccion"): ({27}, "¿la comisión sabe qué se le pide, y antes de qué hora?", "does the board know what it is being asked for, and by what time?"),
    (2, "usuarios"): ({23}, "¿los grupos saben qué hacer si alguien los llama en nombre de la radio?", "do the groups know what to do if someone calls them on the radio's behalf?"),
    (3, "equipo"): ({38}, "¿el equipo sabe qué señal tiene que avisar?", "does the team know which sign to report?"),
    (3, "direccion"): ({39}, "¿la comisión sabe qué tiene que decidir?", "does the board know what it has to decide?"),
    (3, "usuarios"): ({36}, "¿quienes perdieron un turno se enteran de que lo tienen que pedir otra vez?", "do people who lost a booking learn they have to ask for it again?"),
}


class Informe:
    def __init__(self):
        self.fallas, self.miras = [], []

    def falla(self, es, en):
        self.fallas.append(t(es, en))

    def mira(self, es, en):
        self.miras.append(t(es, en))


def horas_escritas(texto):
    """Las horas de un renglón, como minutos: «14:00», «14 h», «a las 14», «2 de la tarde», «2 pm»."""
    limpio = simple(texto).replace(" p.m", " pm").replace(" a.m", " am")
    tarde = re.search(r"\d ?pm\b|de la (tarde|noche)|in the (afternoon|evening)", limpio)
    salida = set()
    for h, m in re.findall(r"\b(\d{1,2})(?:[:.](\d\d))?(?!\d)", limpio):
        h, m = int(h), int(m or 0)
        if h < 24 and m < 60:
            salida.add(h * 60 + m)
            if tarde and h < 12:
                salida.add((h + 12) * 60 + m)
    return salida


def revisar_proximo(i, donde, texto, esperada, otro_dia):
    """La hora del próximo aviso, en la hora de la radio. También vale en UTC, si lo dice."""
    utc = comun.hora(esperada)
    minutos = utc.hour * 60 + utc.minute
    limpio = simple(comun.sin_citas(texto))
    escritas = horas_escritas(re.sub(FECHA, " ", limpio))
    en_utc = re.search(r"\butc\b(?! ?([-−–]|menos|minus) ?(0?3|tres|three)\b)", limpio)
    if not (minutos in escritas if en_utc else minutos - 180 in escritas):
        if minutos in escritas:
            i.falla(f"{donde}: esa hora está en UTC, como en la bitácora. Pasala a la hora de la radio: son tres horas menos",
                    f"{donde}: that time is in UTC, as in the log. Convert it to the radio's time: three hours earlier")
        else:
            i.falla(f"{donde}: no encuentro la hora del próximo aviso que decidieron en la bitácora, pasada a la hora de la radio",
                    f"{donde}: I can't find the time of the next update decided in the log, converted to the radio's time")
    elif otro_dia and not re.search(r"(?<!\bla )manana|manana siguiente|viernes|\b15(th)?\b(?!:)|tomorrow|friday", limpio):
        i.falla(f"{donde}: falta decir de qué día es esa hora", f"{donde}: it has to say which day that time is on")


def revisar_frase(i, donde, clave, frase, entradas, todas):
    numeros, limpio = comun.citas(frase), simple(comun.sin_citas(frase))
    corta = comun.sin_citas(frase)
    corta = corta if len(corta) < 60 else corta[:57] + "..."
    if re.search(r"\d\s*[-–]\s*\d", " ".join(re.findall(comun.CITA, frase))):
        i.falla(f"{donde}: en las citas van los números de a uno, como [4 5 6]", f"{donde}: citations take the numbers one by one, like [4 5 6]")
        return
    ignora = bool(re.search(NO_SE_SABE, limpio))
    if not numeros and not ignora:
        i.falla(f"{donde}: «{corta}» no cita ninguna entrada ni dice «todavía no sabemos»",
                f"{donde}: “{corta}” cites no entry and doesn't say “we do not know yet”")
    for n in numeros:
        if n in entradas:
            continue
        if n in todas:
            i.falla(f"{donde}: cita la {n}, que se anotó a las {todas[n]['hora_anotado'][11:16]} UTC. A la hora del aviso nadie la tenía",
                    f"{donde}: it cites {n}, which was written down at {todas[n]['hora_anotado'][11:16]} UTC. Nobody had it at the time of the update")
        else:
            i.falla(f"{donde}: cita la {n}, que no existe", f"{donde}: it cites {n}, which doesn't exist")
    vigentes = [n for n in numeros if n in entradas]
    if len(vigentes) < len(numeros) or not numeros:
        return
    for n in numeros:
        nueva = next((k for k, e in entradas.items() if e["corrige"] == str(n)), None)
        if nueva and nueva not in numeros and clave != "corrige":
            i.falla(f"{donde}: cita la {n}, que ya tiene respuesta en la {nueva}", f"{donde}: it cites {n}, which is already answered by {nueva}")
    if clave != "no sabemos" and not ignora and all(entradas[n]["tipo"] == "pregunta" for n in numeros):
        i.falla(f"{donde}: «{corta}» se apoya solo en una pregunta. Una pregunta no sostiene una afirmación",
                f"{donde}: “{corta}” rests only on a question. A question doesn't support a claim")
    if clave != "proximo":
        dichas = {f"{int(h):02}:{m}" for h, m in re.findall(r"\b(\d{1,2})[:.](\d\d)\b", limpio) if int(h) < 24 and int(m) < 60}
        tienen = set().union(*(comun.horas_de(entradas[n]) for n in numeros))
        if re.search(r"pm\b|tarde|noche|afternoon|evening", limpio):
            tienen |= {datetime.strptime(h, "%H:%M").strftime("%I:%M") for h in tienen}
        for h in sorted(dichas - tienen):
            i.mira(f"{donde}: la hora {h} no está en las entradas que citás, ni en UTC ni en la hora de la radio. ¿De dónde sale?",
                   f"{donde}: the time {h} isn't in the entries you cite, in UTC or in the radio's time. Where does it come from?")


def revisar_aviso(i, grupo, renglones, entradas, todas, esperada, otro_dia=False, corregir=None):
    """Un aviso: sus renglones, sus frases y la hora del próximo."""
    for clave in (["corrige"] if corregir else []) + RENGLONES:
        if not simple(renglones.get(clave, "")):
            i.falla(f"[{nombre(grupo)}] falta «{nombre(clave)}»", f"[{nombre(grupo)}] “{nombre(clave)}” is missing")
    for clave, renglon in renglones.items():
        if clave == "canal" or not renglon:
            continue
        donde = f"[{nombre(grupo)}] {nombre(clave)}"
        cuantas = len(re.findall(r"\d+[:.]\d+|\w[\w'’]*", comun.sin_citas(renglon)))
        if cuantas > PALABRAS:
            i.falla(f"{donde}: tiene {cuantas} palabras y entran {PALABRAS}", f"{donde}: it has {cuantas} words and {PALABRAS} fit")
        partes = comun.frases(renglon)
        for frase in partes:
            # «¿Qué pasó?» al lado de su respuesta no afirma nada.
            if clave != "no sabemos" and len(partes) > 1 and frase.endswith("?") and not comun.citas(frase):
                continue
            revisar_frase(i, donde, clave, frase, entradas, todas)
        limpio = simple(comun.sin_citas(renglon))
        if clave == "no sabemos":
            preguntas = any(n in entradas and entradas[n]["tipo"] == "pregunta" for n in comun.citas(renglon))
            if not preguntas and not re.search(NO_SE_SABE, limpio):
                i.falla(f"{donde}: decí algo que todavía no se sabe, con esas palabras o citando una pregunta de la bitácora",
                        f"{donde}: say something that is not known yet, in those words or by citing a question from the log")
        if clave == "proximo":
            revisar_proximo(i, donde, renglon, esperada, otro_dia)
        calma = re.search(CALMA, limpio)
        if calma:
            i.mira(f"{donde}: «{calma[0]}» tranquiliza. ¿Qué entrada lo muestra?", f"{donde}: “{calma[0]}” is reassuring. Which entry shows it?")
        vago = re.search(VAGO, limpio)
        if vago:
            i.mira(f"{donde}: «{vago[0]}» no se puede comprobar. ¿Hay una hora, o todavía no se sabe?",
                   f"{donde}: “{vago[0]}” can't be checked. Is there a time, or is it not known yet?")
    if corregir and renglones.get("corrige"):
        donde = f"[{nombre(grupo)}] {nombre('corrige')}"
        if corregir not in comun.citas(renglones["corrige"]):
            i.falla(f"{donde}: falta citar la entrada que desmiente el aviso anterior", f"{donde}: it has to cite the entry that contradicts the earlier update")
        if 16 not in comun.citas(renglones["corrige"]) and not re.search(CORRIGE, simple(renglones["corrige"])):
            i.falla(f"{donde}: decí también qué se había dicho antes", f"{donde}: say also what had been said before")


def revisar_canal(i, n, grupo, valor):
    donde = f"[{nombre(grupo)}] {nombre('canal')}"
    canales = {c for c, patron in CANALES.items() if re.search(patron, simple(valor))}
    if not canales:
        i.falla(f"{donde}: poné uno o más de trabajo/canales.txt, con su nombre", f"{donde}: put one or more from trabajo/canales.txt, by name")
        return
    inseguro = n < 3 and canales & {"correo", "chat"}
    if inseguro:
        i.falla(f"{donde}: a esa hora, quien entró podría leer el correo o el chat. Poné solo los canales que usarías",
                f"{donde}: at that time, whoever got in could read the email or the chat. Put only the channels you would use")
    if grupo != "usuarios" and canales & PUBLICOS:
        i.falla(f"{donde}: ese canal lo lee o lo escucha cualquiera", f"{donde}: anyone can read or hear that channel")
    if grupo == "usuarios" and not inseguro and not canales & (PUBLICOS | {"telefono"}):
        i.falla(f"{donde}: por ahí no les llega a los grupos. Mirá trabajo/canales.txt", f"{donde}: that doesn't reach the groups. See trabajo/canales.txt")


def momento(n):
    i = Informe()
    ruta = TRABAJO / f"avisos-{n}.txt"
    contenido = comun.leer(ruta)
    avisos = comun.leer_avisos(contenido, GRUPOS)
    entradas, todas = comun.bitacora("bitacora.csv", HORAS[n]), comun.bitacora("bitacora.csv", HORAS[3])
    proxima = {1: "2027-10-14T13:30:00Z", 2: "2027-10-14T17:00:00Z", 3: "2027-10-15T12:00:00Z"}[n]
    enviado = TRABAJO / "enviados" / ruta.name
    if enviado.is_file() and comun.leer(enviado).split() != contenido.split():
        i.falla(f"{ruta.name} cambió después de salir. Lo que ya se mandó no se borra: volvé a copiarlo de trabajo/enviados/ y corregí en el aviso siguiente",
                f"{ruta.name} changed after it went out. What was sent isn't deleted: copy it back from trabajo/enviados/ and correct it in the next update")
    for grupo in GRUPOS:
        renglones = avisos.get(grupo, {})
        revisar_aviso(i, grupo, renglones, entradas, todas, proxima, n == 3, 20 if n == 2 else None)
        revisar_canal(i, n, grupo, renglones.get("canal", ""))
        entero = simple(" ".join(v for k, v in renglones.items() if k != "canal"))
        if grupo == "usuarios" and n < 3:
            detalle = re.search(DETALLE, entero)
            if detalle:
                i.falla(f"[{nombre(grupo)}] «{detalle[0]}» le dice a cualquiera qué puede probar, y esa entrada sigue abierta",
                        f"[{nombre(grupo)}] “{detalle[0]}” tells anyone what to try, and that entry point is still open")
            elif re.search(r"contrasena|password|\bclaves?\b", entero):
                i.mira(f"[{nombre(grupo)}] ¿lo que decís de la contraseña le sirve a quien lo lee, o a quien entró?",
                       f"[{nombre(grupo)}] does what you say about the password help the reader, or whoever got in?")
        citadas = {c for v in renglones.values() for c in comun.citas(v)}
        necesarias, es, en = PEDIDOS[n, grupo]
        if renglones.get("hacer") and not citadas & necesarias:
            i.mira(f"[{nombre(grupo)}] {es}", f"[{nombre(grupo)}] {en}")
        if n > 1 and re.search(r"copi|descarg|llevaron|download|taken", simple(comun.sin_citas(renglones.get("no sabemos", "")))):
            i.mira(f"[{nombre(grupo)}] {nombre('no sabemos')}: la 20 ya dice qué descargaron. ¿Hablás de otra cosa?",
                   f"[{nombre(grupo)}] {nombre('no sabemos')}: entry 20 already says what was downloaded. Do you mean something else?")
    return i.fallas, i.miras


def reparado():
    i = Informe()
    entradas = comun.bitacora("pista.csv", HORA_PISTA)
    avisos = comun.leer_avisos(comun.leer(TRABAJO / "reparado.txt"), ["publico"])
    revisar_aviso(i, "publico", avisos.get("publico", {}), entradas, entradas, "2027-10-14T19:00:00Z")
    return i.fallas, i.miras


def main(cual=None):
    if cual in ("1", "2", "3"):
        partes = [cual]
    elif cual in ("reparado", "repaired"):
        partes = ["reparado"]
    elif cual is None:
        partes = [str(n) for n in (1, 2, 3) if (TRABAJO / f"avisos-{n}.txt").exists()]
        partes += ["reparado"] if (TRABAJO / "reparado.txt").exists() else []
        if not partes:
            raise Aviso(t("Todavía no hay avisos. Empezá con: python3 radio.py momento 1", "There are no updates yet. Start with: python3 radio.py momento 1"))
    else:
        raise Aviso("python3 revisar.py [1|2|3|reparado]")
    mal = False
    for parte in partes:
        fallas, miras = reparado() if parte == "reparado" else momento(int(parte))
        titulo = t("aviso reparado", "repaired update") if parte == "reparado" else t(f"momento {parte}", f"moment {parte}")
        for f in fallas:
            print(f"{t('FALLA', 'FAIL')}  {f}")
        for m in miras:
            print(f"{t('mirá', 'look')}   {m}")
        if not fallas:
            print(t(f"bien   {titulo}: las citas existen y ninguna es posterior", f"good   {titulo}: the citations exist and none is later"))
        mal = mal or bool(fallas)
    if not mal:
        print(t("Que una cita exista no quiere decir que sostenga la frase. Miralo con: python3 radio.py frases",
                "A citation that exists doesn't mean it supports the sentence. Look at it with: python3 radio.py frases")
              + " " + (cual or "1"))
    return 1 if mal else 0


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv) > 2:
            raise Aviso("python3 revisar.py [1|2|3|reparado]")
        sys.exit(main(*sys.argv[1:]))
    except Aviso as aviso:
        sys.exit(str(aviso))
