#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/.

    python3 revisar.py tabla      que la tabla esté completa. No dice si acertaste
    python3 revisar.py antes      lo que juntaste antes de reiniciar
    python3 revisar.py despues    lo que quedó, contra tu columna «quedo» y tu predicción
"""
import re
import sys

from comun import RASTROS, TRABAJO, Aviso, faltas_tabla, huella, leer_cuaderno, leer_recoleccion, leer_tabla, si_no, t

MAXIMO = 6
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def mira(texto):
    print(f"{t('mirá', 'look')}   {texto}")


def nombre(rastro):
    return {"conexion": t("la conexión", "the connection"), "proceso": t("el proceso", "the process"),
            "programa": t("el programa borrado", "the deleted program"), "nota": t("la nota de /tmp", "the note in /tmp"),
            "registro": t("el mensaje del registro", "the message in the system log")}[rastro]


# Con qué se puede haber buscado cada rastro.
BUSCAN = {"conexion": r"\bss\b|netstat|/proc/net|lsof", "proceso": r"\bps\b|pstree|pgrep|\btop\b|pidof|/proc/", "nota": r"/tmp",
          "programa": r"totoral-escena|copia-sleep|/exe", "registro": r"journalctl|/var/log|/run/log"}
SIN_PERMISO = r"insufficient permissions|permission denied|permiso denegado"


# --- Reconocer cada rastro por lo que hay en un archivo, y no por el nombre del archivo ni por el comando.

def hay_conexion(texto, puertos):
    """Las dos puntas en un mismo renglón: como las muestra ss o netstat, o en hexadecimal, como en /proc/net/tcp."""
    a, b = puertos
    for renglon in texto.splitlines():
        if re.search(r"TIME[-_]WAIT|:[0-9A-F]{4} 06 ", renglon):  # una que ya se cerró
            continue
        for uno, otro in ((a, b), (b, a)):
            if re.search(rf"(127\.0\.0\.1|localhost)\]?:{uno}\b.*(127\.0\.0\.1|localhost)\]?:{otro}\b", renglon):
                return True
            if re.search(rf"0100007F:{uno:04X}\b.*0100007F:{otro:04X}\b", renglon, re.I):
                return True
    return False


def hay_proceso(texto, comando, pid=None):
    """Un renglón de una lista de procesos. No vale el comando que lo estaba buscando, que también aparece en la lista."""
    # /proc/PID/status reparte los datos en renglones; pstree escribe nombre(número) o, con -a, nombre,número.
    estado = re.search(r"^Name:\s+copia-sleep$.*?^Pid:\s+(\d+)$", texto, re.M | re.S)
    numeros = ([[estado[1]]] if estado else []) + [[n] for n in re.findall(r"copia-sleep[(,](\d+)", texto)]
    for renglon in texto.splitlines():
        partes = renglon.split()
        if re.search(r"\bgrep\b|sh -c\b|guardar\.py|pid=", renglon):
            continue
        # top y lsof cortan los nombres largos.
        if any(re.fullmatch(r"(.*/)?copia-s\w*\+?", p) for p in partes):
            numeros.append([p for p in partes if p.isdigit()])
        elif len(partes) == 1 and partes[0].isdigit() and "copia-sleep" in comando:  # pgrep
            numeros.append(partes)
    return any(pid is None or str(pid) in n for n in numeros)


def archivos(etapa):
    """[(fila de recoleccion.csv, bytes, texto)] de lo que sigue en la carpeta."""
    salida = []
    for fila in leer_recoleccion(TRABAJO / etapa):
        ruta = TRABAJO / etapa / fila["archivo"]
        if not ruta.is_file():
            falla(t(f"falta {etapa}/{fila['archivo']}, que está en recoleccion.csv", f"{etapa}/{fila['archivo']} is missing, and it is in recoleccion.csv"))
            continue
        contenido = ruta.read_bytes()
        if huella(contenido) != fila["sha256"]:
            falla(t(f"{etapa}/{fila['archivo']} cambió después de guardarlo: su hash ya no es el anotado", f"{etapa}/{fila['archivo']} changed after it was saved: its hash is no longer the noted one"))
        # En un programa no se busca texto: solo se mira su hash.
        salida.append((fila, contenido, "" if contenido.startswith(b"\x7fELF") else contenido.decode("utf-8", "replace")))
    return salida


def encontrar(juntado, inicio, con_pid):
    """{rastro: orden del primer comando que lo trajo}"""
    donde = {}
    for fila, contenido, texto in juntado:
        orden, ejemplo = int(fila["orden"]), (TRABAJO / "ejemplo.txt").exists()
        presentes = {
            "conexion": hay_conexion(texto, inicio["puertos"]),
            "proceso": bool(re.search(BUSCAN["proceso"], fila["comando"])) and hay_proceso(texto, fila["comando"], inicio["pid"] if con_pid else None),
            "programa": huella(contenido) == inicio["sha256"] or (ejemplo and inicio["sha256"] in texto),
            "nota": inicio["nota"] in texto,
            "registro": inicio["registro"] in texto,
        }
        for rastro, esta in presentes.items():
            if esta:
                donde.setdefault(rastro, orden)
    return donde


def cuaderno(etapa):
    datos = leer_cuaderno(TRABAJO / etapa)
    if datos is None:
        raise Aviso(t(f"Falta el cuaderno de la escena. Corré: python3 guardar.py {etapa} cuaderno", f"The scene's notebook is missing. Run: python3 guardar.py {etapa} cuaderno"))
    return datos


def tabla():
    faltas = faltas_tabla(leer_tabla(TRABAJO / "tabla.csv"))
    for falta in faltas:
        falla(falta)
    if not faltas:
        bien(t("la tabla está completa. Si acertaste se ve al reiniciar", "the table is complete. Whether you were right shows when you restart"))


def antes():
    inicio, arranque = cuaderno("antes")
    if arranque != inicio["arranque"]:
        falla(t("el equipo ya se había reiniciado cuando pediste el cuaderno de «antes»", "the machine had already restarted when you asked for the “antes” notebook"))
    juntado = archivos("antes")
    logrados = [f for f, _, _ in juntado if f["salida"] == "0"]
    if len(logrados) > MAXIMO:
        falla(t(f"usaste {len(logrados)} comandos y el máximo es {MAXIMO}", f"you used {len(logrados)} commands and the maximum is {MAXIMO}"))
    else:
        bien(t(f"{len(logrados)} comandos, de {MAXIMO} como máximo", f"{len(logrados)} commands, out of {MAXIMO} at most"))
    donde = encontrar(juntado, inicio, True)
    for rastro in RASTROS:
        if rastro in donde:
            bien(t(f"{nombre(rastro)}: está en el comando {donde[rastro]}", f"{nombre(rastro)}: it is in command {donde[rastro]}"))
        elif rastro == "programa" and any(inicio["sha256"] in x for _, _, x in juntado):
            falla(t("tenés el hash del programa borrado, pero no el programa: al apagar no lo vas a poder leer", "you have the hash of the deleted program, but not the program: once it is off you won't be able to read it"))
        else:
            falla(t(f"{nombre(rastro)}: no está en nada de lo que guardaste", f"{nombre(rastro)}: it isn't in anything you saved"))
    if len(donde) == len(RASTROS):
        en_disco = si_no(leer_tabla(TRABAJO / "tabla-antes-de-mirar.csv")["registro"]["sobrevive"])
        tarde = [nombre(r) for r in ("conexion", "proceso", "programa") if donde[r] > donde["registro"]]
        if tarde and en_disco:
            falla(t(f"según tu tabla el registro sobrevive, y lo juntaste antes que {' y que '.join(tarde)}. Lo que sobrevive va después",
                    f"according to your table the system log survives, and you collected it before {' and before '.join(tarde)}. What survives goes later"))
        elif tarde:
            mira(t("juntaste el registro antes que otras cosas. Vale si el tuyo vive en memoria: ¿lo comprobaste?", "you collected the system log before other things. That is fine if yours lives in memory: did you check?"))
        else:
            bien(t("el orden: lo que sobrevive no quedó antes que lo que se pierde", "the order: what survives didn't go before what is lost"))
        if donde["nota"] > donde["registro"]:
            mira(t("la nota de /tmp quedó después del registro. ¿Por qué, según tu tabla?", "the note in /tmp came after the system log. Why, according to your table?"))


def despues():
    inicio, arranque = cuaderno("despues")
    if arranque == inicio["arranque"]:
        falla(t("el equipo no se reinició desde que empezó la escena", "the machine hasn't restarted since the scene began"))
    juntado = archivos("despues")
    donde = encontrar(juntado, inicio, False)
    # El archivo del programa también se ve en la lista de su carpeta.
    for fila, _, texto in juntado:
        if re.search(r"totoral-escena", fila["comando"]) and re.search(r"(^|[\s/])copia-sleep\s*$", texto, re.M) and "/proc" not in fila["comando"]:
            donde.setdefault("programa", int(fila["orden"]))
    comandos = " ; ".join(f["comando"] for f, _, _ in juntado)
    fila_de, prediccion = leer_tabla(TRABAJO / "tabla.csv"), leer_tabla(TRABAJO / "tabla-antes-de-mirar.csv")
    for rastro in RASTROS:
        esta, quedo, esperaba = rastro in donde, si_no(fila_de[rastro]["quedo"]), si_no(prediccion[rastro]["sobrevive"])
        if not esta and not re.search(BUSCAN[rastro], comandos):
            falla(t(f"{nombre(rastro)}: ningún comando lo buscó. «No está» se dice después de buscar", f"{nombre(rastro)}: no command looked for it. You say “it isn't there” after looking"))
        elif not esta and any(re.search(SIN_PERMISO, x, re.I) and re.search(BUSCAN[rastro], f["comando"]) for f, _, x in juntado):
            falla(t(f"{nombre(rastro)}: a un comando le faltó permiso para mirar. Eso no dice que no esté", f"{nombre(rastro)}: a command had no permission to look. That doesn't say it isn't there"))
        elif rastro == "registro" and not esta and re.search(r"journalctl[^;|]*\s(-b|--boot)(?![\s=]*-?\d)", comandos):
            falla(t("el mensaje del registro: con -b, journalctl muestra solo lo escrito desde el último arranque. Buscalo sin -b",
                    "the message in the system log: with -b, journalctl only shows what was written since the last start. Look for it without -b"))
        elif quedo is None:
            falla(t(f"{nombre(rastro)}: completá «quedo» con sí o no", f"{nombre(rastro)}: complete “quedo” with yes or no"))
        elif quedo != esta:
            falla(t(f"{nombre(rastro)}: pusiste «{fila_de[rastro]['quedo']}» y lo guardado dice que {'sí está' if esta else 'no está'}",
                    f"{nombre(rastro)}: you wrote “{fila_de[rastro]['quedo']}” and what was saved says {'it is there' if esta else 'it is not there'}"))
        else:
            igual = quedo == esperaba
            (bien if igual else mira)(t(f"{nombre(rastro)}: {'quedó' if esta else 'no quedó'}. {'Lo habías predicho' if igual else 'Habías predicho lo contrario: ¿qué lo explica?'}",
                                        f"{nombre(rastro)}: {'it was left' if esta else 'it was not left'}. {'You had predicted it' if igual else 'You had predicted the opposite: what explains it?'}"))


if __name__ == "__main__":
    ordenes = {"tabla": [tabla], "antes": [antes], "despues": [despues]}
    pedido = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if pedido != "todo" and pedido not in ordenes:
        sys.exit(__doc__)
    try:
        for orden in ordenes.get(pedido, [tabla, antes, despues]):
            orden()
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    sys.exit(1 if problemas else 0)
