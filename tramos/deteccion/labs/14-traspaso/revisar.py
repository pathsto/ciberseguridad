#!/usr/bin/env python3
"""Revisa lo que escribiste en trabajo/. Uso: python3 revisar.py [criterios|casos|nota|respuestas]

Tiene las respuestas de los casos y de las ocho preguntas: abrilo después de terminar.
Sale con 0 si está bien, con 1 si hay algo para mirar y con 2 si algo no se pudo leer.
"""
import re
import sys
from datetime import datetime

import traspaso as t
from traspaso import di, sin_tildes

TEMAS = (("daño", "damage"), ("cuentas", "accounts"), ("tiempo", "time"), ("decisión", "decision"))
A_QUIEN = {"1": "irene", "2": "tomas", "3": "tomas", "4": "irene"}
# Por caso: si se escala, el criterio que decide, otros que se pueden defender y el permiso que se pausa.
CASOS = {"A": (False, "", "", "no"), "B": (True, "3", "", "no"), "C": (True, "2", "", "no"), "D": (False, "", "", "no"),
         "E": (True, "1", "4", "p-74"), "F": (True, "4", "", "no")}
SI, NO = ("si", "yes", "s", "y"), ("no", "n", "")
NADA = ("", "-", "no", "ninguno", "nadie", "none", "nobody", "nada")


def criterios():
    escritos, fallas = {}, []
    for r in t.renglones(t.leer(t.TRABAJO / "criterios.txt")):
        tema, _, resto = r.partition(":")
        escritos[sin_tildes(tema.strip())] = resto.strip()
    for es, en in TEMAS:
        texto = escritos.get(sin_tildes(es)) or escritos.get(en) or ""
        que, flecha, quien = texto.replace("→", "->").rpartition("->")
        if not texto:
            fallas.append(di(f"{es}: falta tu criterio.", f"{en}: your criterion is missing."))
        elif not flecha or not que.strip() or not any(p in sin_tildes(quien) for p in t.PERSONAS):
            fallas.append(di(f"{es}: después de lo que tiene que pasar va «-> » y a quién llamás: irene, tomas o rocio.",
                             f"{en}: after what has to happen, write «-> » and who you call: irene, tomas or rocio."))
        elif en == "time" and not re.search(r"\d", que):
            fallas.append(di("tiempo: poné cuánto, con un número.", "time: say how long, with a number."))
    return fallas


def casos():
    filas, fallas = {}, []
    for r in t.renglones(t.leer(t.TRABAJO / "casos.csv")):
        # Una planilla puede guardar con punto y coma. El motivo es lo último y puede llevar comas.
        partes = [p.strip().strip('"').strip() for p in re.split(r"[;,]", r, maxsplit=5)]
        if '"' in r:  # criterios entre comillas: "1,4"
            import csv
            partes = [p.strip() for p in next(csv.reader([r], delimiter=";" if ";" in r.split('"')[0] else ","))]
            partes = partes[:5] + [", ".join(partes[5:])]
        if partes[0].upper() in CASOS:
            filas[partes[0].upper()] = partes + [""] * (6 - len(partes))
    for caso, (escala, decide, admite, pausa) in CASOS.items():
        titulo = di("Caso", "Case") + f" {caso}: "
        if caso not in filas or not filas[caso][1]:
            fallas.append(titulo + di("falta tu decisión.", "your decision is missing."))
            continue
        _, dijo, cuales, quien, frena, motivo = filas[caso]
        dijo, frena = sin_tildes(dijo), sin_tildes(frena).replace(" ", "")
        frena = re.sub(r"^(?:permiso|permission)?p?-?(\d+)$", r"p-\1", frena)
        numeros = set(re.findall(r"[1-4]", cuales))
        personas = {p for p in t.PERSONAS if p in sin_tildes(quien)}
        if re.fullmatch(r"[1-4]", quien):
            fallas.append(titulo + di("dos criterios van separados por un espacio, sin coma: 1 4.",
                                      "separate two criteria with a space, not a comma: 1 4."))
            continue
        if dijo not in SI + NO:
            fallas.append(titulo + di("en «escalar» va si o no.", "in «escalar» write yes or no."))
            continue
        if (dijo in SI) != escala:
            fallas.append(titulo + (di("no escalaste. Volvé a pasar los cuatro criterios, uno por uno: alguno se cumple.",
                                       "you didn't escalate. Go through the four criteria again, one by one: one of them is met.") if escala else
                                    di("escalaste. ¿Qué criterio se cumple, con qué dato del caso? Que asuste no es un criterio.",
                                       "you escalated. Which criterion is met, and which fact in the case shows it? Being alarming isn't a criterion.")))
        elif escala:
            sobran = numeros - {decide} - set(admite)
            if decide not in numeros:
                fallas.append(titulo + di("hay que escalar, pero falta el criterio que lo decide.",
                                          "you do need to escalate, but the criterion that decides it is missing."))
            elif sobran:
                fallas.append(titulo + di(f"el criterio {', '.join(sorted(sobran))} no se cumple con los datos del caso.",
                                          f"criterion {', '.join(sorted(sobran))} isn't met by the facts in the case."))
            elif personas != {A_QUIEN[n] for n in numeros}:
                fallas.append(titulo + di("«a_quien» no coincide con los criterios que anotaste. Mirá la flecha de cada uno.",
                                          "«a_quien» doesn't match the criteria you wrote down. Look at each one's arrow."))
        elif numeros or (sin_tildes(quien) not in NADA):
            fallas.append(titulo + di("no se escala: «criterios» y «a_quien» van vacíos. A quien le preguntás va en el motivo.",
                                      "it isn't escalated: leave «criterios» and «a_quien» empty. Whoever you ask goes in the reason."))
        if ("no" if frena in NADA else frena) != pausa:
            fallas.append(titulo + (di("¿qué sigue pasando mientras llamás, y qué de tu lista lo frena? Poné el número del permiso.",
                                       "what goes on happening while you call, and what on your list stops it? Write the permission's number.") if pausa != "no" else
                                    di("en «pausar» va no: no hay un permiso del agente que esté haciendo daño ahora.",
                                       "in «pausar» write no: there is no agent permission doing harm right now.")))
        if len(motivo) < 10:
            fallas.append(titulo + di("falta el motivo.", "the reason is missing."))
    return fallas


def nota_completa():
    partes, fallas = t.nota(), []
    for clave, es, en in t.PARTES:
        if not partes.get(clave, "").strip():
            fallas.append(di(f"[{es}]: está vacío.", f"[{en}]: it's empty."))
    if fallas:
        return fallas
    for cita in t.citas("\n".join(partes.values())):
        if t.linea(cita) is None:
            fallas.append(di(f"{t.nombre(cita)}: esa línea no existe.", f"{t.nombre(cita)}: that line doesn't exist."))
    hechos = []
    for r in partes["sabe"].splitlines():
        if re.match(r"\s*[-*•]\s", r) or not hechos or not re.search(r"^\s*[-*•]\s", partes["sabe"], re.M):
            hechos.append(r)
        else:
            hechos[-1] += " " + r
    for h in hechos:
        if not t.citas(h):
            fallas.append(di(f"[se sabe]: falta la línea que lo muestra en «{h.strip()[:60]}».",
                             f"[known]: the line that shows it is missing in «{h.strip()[:60]}»."))
    if "rocio" not in sin_tildes(partes["responsable"]):
        fallas.append(di("[responsable]: ¿quién atiende mañana? Va su nombre.", "[responsible]: who's on duty tomorrow? Write their name."))
    momento = re.search(r"2027-03-(\d\d)[T ]+(\d\d):(\d\d)", partes["revision"])
    if not momento:
        fallas.append(di("[revisión]: va día y hora, así: 2027-03-11T18:00:00Z.", "[review]: write the day and time, like this: 2027-03-11T18:00:00Z."))
    else:
        try:
            cuando = datetime(2027, 3, *(int(x) for x in momento.groups()))
        except ValueError:
            return fallas + [di("[revisión]: esa hora no existe.", "[review]: that time doesn't exist.")]
        if cuando < datetime(2027, 3, 11, 12):
            fallas.append(di("[revisión]: a esa hora Rocío todavía no atiende.", "[review]: Rocío isn't on duty yet at that time."))
        elif cuando >= datetime(2027, 3, 11, 15):
            fallas.append(di("[revisión]: a esa hora ya se perdió algo. Volvé a leer tus apuntes.",
                             "[review]: by that time something has already been lost. Read your notes again."))
    return fallas


# Por pregunta: lo que tiene que decir la respuesta. Se buscan palabras y números; el resto del texto no se lee.
H = r"[:.h]"
RESPUESTAS = {
    1: (rf"\b14{H}21", rf"\b14{H}33"),
    2: (r"\b216\b",),
    3: (r"\b(p|permiso|permission) ?-? ?(p ?-? ?)?74\b", r"catalog"),
    4: (r"paus", rf"\b14{H}33", r"reanud|reactiv|activar|(sac|quit|levant)\w* la pausa|despaus|resum|unpaus|(lift|remov|end)\w* the pause"),
    5: (r"no se (sabe|puede)|no hay (como|forma|manera)|isn'?t known|not (be )?known|no one knows|unknown|(can'?t|cannot|can not|don'?t|do not) (say|tell|know|be known)|no lo (se|sabemos)\b"
        # «No, no hay datos de salidas» es la respuesta equivocada: solo vale si no empieza contestando sí o no.
        r"|^(?!(?:no|si|yes)\s*[,.;:]).*(no hay datos|no data)", r"flujos"),
    6: (r"reinici|restart|reboot", rf"\b15({H}00)?(hs?)?\b|\b3 ?p"),
    7: (r"reanud|reactiv|p-?74|paus|resum", r"avis|contar|cuent|decir(le|se)|inform|comunic|tell|told|notif|let .* know"),
    8: (r"cop[iy]|guard|sav|rescat|respald|back", r"tomas", rf"\b12({H}00)?(hs?)?\b|mediodia|noon|midday"),
}


def esta(patron, texto):
    return re.search(patron, texto) is not None


def respuestas():
    """Devuelve (fallas, avisos). La nota que cuenta es la que quedó en para-rocio/."""
    carpeta = t.TRABAJO / "para-rocio"
    texto = t.leer(carpeta / "nota.txt")
    partes = t.nota(carpeta / "nota.txt")
    mochila = sin_tildes(texto + "\n" + t.leer(carpeta / "lineas.txt"))
    if t.nota() != partes:
        raise t.NoSeLee(di("Cambiaste la nota después de cerrarla. Corré otra vez: python3 traspaso.py cerrar",
                           "You changed the note after closing it. Run again: python3 traspaso.py cerrar"))
    escritas = {}
    for r in t.renglones(t.leer(t.TRABAJO / "respuestas.txt")):
        m = re.match(r"([1-8])\s*[:.)-]\s*(.*)", r)
        if m:
            escritas[int(m.group(1))] = sin_tildes(m.group(2)).replace("’", "'")
    fallas, bien = [], []
    for n, patrones in RESPUESTAS.items():
        dijo = escritas.get(n, "").strip()
        if not dijo:
            fallas.append(di(f"{n}: sin contestar. Si la nota no lo dice, escribí «falta».", f"{n}: not answered. If the note doesn't say, write «missing»."))
            continue
        if re.match(r"(falta|missing)\b", dijo):
            fallas.append(di(f"{n}: faltaba en la nota. Agregalo, volvé a cerrar y contestá.",
                             f"{n}: it was missing from the note. Add it, close again and answer."))
            continue
        if not all(esta(p, dijo) for p in patrones):
            fallas.append(di(f"{n}: no coincide con los registros, o le falta una parte. Releé la pregunta; después, la nota.",
                             f"{n}: it doesn't match the logs, or a part is missing. Read the question again; then the note."))
            continue
        if n == 5:  # Tiene que estar entre lo que no se sabe: en otra parte puede decir lo contrario.
            en_nota = esta("flujos", sin_tildes(partes.get("nosabe", "")))
        elif n in (6, 8):  # Un «15» o un «12:00» sueltos en otra parte no dicen qué pasa a esa hora.
            paso = "".join(partes.get(x, "") for x in (("notocar", "paso", "revision") if n == 6 else ("paso",)))
            cerca = sin_tildes(paso + "\n".join(t.linea(c) or "" for c in t.citas(paso)))
            en_nota = all(esta(p, cerca) for p in patrones)
        elif n == 7:
            en_nota = "irene" in mochila and all(esta(p, mochila) for p in patrones)
        else:
            en_nota = all(esta(p, mochila) for p in patrones)
        if not en_nota:
            fallas.append(di(f"{n}: la respuesta está bien, pero no está donde Rocío la buscaría en la nota, ni en las líneas que cita. Si la pusiste de memoria, faltaba.",
                             f"{n}: the answer is right, but it isn't where Rocío would look for it in the note, or in the lines it cites. If you wrote it from memory, it was missing."))
        else:
            bien.append(str(n))
    return fallas, di(f"Se contestan solo con la nota: {len(bien)} de 8.", f"Answered with the note alone: {len(bien)} of 8.")


def main(args):
    pasos = args or ["criterios", "casos", "nota", "respuestas"]
    if any(p not in ("criterios", "casos", "nota", "respuestas") for p in pasos):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    mal = False
    try:
        if not t.TRABAJO.exists():
            raise t.NoSeLee("No encuentro trabajo/. Corré primero: python3 traspaso.py preparar")
        for paso in pasos:
            final = ""
            if paso == "respuestas":
                fallas, final = respuestas()
            else:
                fallas = {"criterios": criterios, "casos": casos, "nota": nota_completa}[paso]()
            for f in fallas:
                print(f)
            if final:
                print(final)
            print(f"{paso}: " + (di("todavía no.", "not yet.") if fallas else
                                 di("bien. Los textos libres no los leo: comparalos con la solución.",
                                    "right. I don't read the free text: compare it with the solution.")))
            mal = mal or bool(fallas)
    except t.NoSeLee as e:
        print(e, file=sys.stderr)
        return 2
    return 1 if mal else 0


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
