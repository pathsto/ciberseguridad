#!/usr/bin/env python3
"""Prepara la carpeta de la práctica y revisa tus dos tablas. No usa la red.

  python3 laboratorio.py preparar [NUMERO] [es|en]
  python3 laboratorio.py revisar [pedidos|metodos]

El mismo número da siempre las mismas doce acciones. En Windows, escribí python en lugar de python3.
"""
import hashlib
import os
import random
import re
import shutil
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
TRABAJO = os.environ.get("TRABAJO") or os.path.join(AQUI, "trabajo")
UN_ANIO = 365 * 24 * 60 * 60

# Cada acción: su texto en español, en inglés, y el resumen de su método y de qué pasa al repetirla.
ACCIONES = {
    "ver": ("Ver el arreglo 7", "View repair 7"),
    "buscar": ("Buscar los arreglos que dicen «ascensor»", "Search for the repairs that say “lift”"),
    "filtrar": ("Ver la lista con solo los arreglos del patio", "View the list with only the courtyard repairs"),
    "descargar": (
        "Descargar los arreglos sin cerrar en un archivo que el servidor arma en el momento",
        "Download the repairs that are not closed as a file the server builds on the spot",
    ),
    "formulario": ("Abrir el formulario vacío para cargar un arreglo", "Open the empty form for adding a repair"),
    "visita": (
        "Ver el arreglo 7, en un servidor que anota por su cuenta cada visita en su registro",
        "View repair 7, on a server that notes every visit in its log on its own",
    ),
    "contar": ("Ver cuántos arreglos hay en cada estado", "See how many repairs there are in each status"),
    "pagina": ("Pasar a la segunda página de la lista", "Go to the second page of the list"),
    "cerrar": ("Pasar el arreglo 7 a «cerrado»", "Change repair 7 to “closed”"),
    "sector": ("Cambiar el sector del arreglo 7 a «escalera»", "Change the area of repair 7 to “stairs”"),
    "borrar": ("Borrar el arreglo 7, que se cargó por error", "Delete repair 7, which was added by mistake"),
    "reemplazar": (
        "Reemplazar todo el detalle del arreglo 7 por «Cambiar la lámpara»",
        "Replace the whole detail of repair 7 with “Change the lamp”",
    ),
    "salir": (
        "Salir: que el servidor deje de reconocer esta sesión",
        "Sign out: have the server stop recognising this session",
    ),
    "cargar": ("Cargar un arreglo nuevo: «Gotea el tanque»", "Add a new repair: “The tank is leaking”"),
    "agregar": (
        "Agregar «Falta el repuesto» al final del detalle del arreglo 7",
        "Add “The spare part is missing” at the end of the detail of repair 7",
    ),
    "correo": (
        "Mandarle a mantenimiento un correo por el arreglo 7",
        "Send maintenance an email about repair 7",
    ),
    "copiar": ("Copiar el arreglo 7 como un arreglo nuevo", "Copy repair 7 as a new repair"),
    "imprimir": (
        "Imprimir en la oficina la orden de trabajo del arreglo 7",
        "Print the work order for repair 7 in the office",
    ),
}
RESUMENES = {
    "ver": ("c000d32ac0", "1006c4e96e"),
    "buscar": ("5dbab01af8", "21358241c7"),
    "filtrar": ("d8f7664fe2", "691ec971b0"),
    "descargar": ("8fe9345c18", "0a9e4ee6b9"),
    "formulario": ("46ac1e8d80", "626198bf3c"),
    "visita": ("bc606cf8c5", "484af6d96d"),
    "contar": ("aa88378dbd", "40e0d268ea"),
    "pagina": ("8766101b8b", "d4d17d9b31"),
    "cerrar": ("848767c571", "ffd427dcd3"),
    "sector": ("9c5c09591c", "a9a53f4e3d"),
    "borrar": ("5db17fc501", "00e3752df9"),
    "reemplazar": ("fde92b371a", "dc3ca8a805"),
    "salir": ("9bdae7e504", "e88625dc5d"),
    "cargar": ("c2e58e75c6", "9159c6473f"),
    "agregar": ("7024ad6a17", "cdabca588e"),
    "correo": ("227385c91a", "4752cb7560"),
    "copiar": ("a0548b3ff6", "2b8877e95d"),
    "imprimir": ("4402e742ff", "53dd7ee652"),
}
LEEN = ["ver", "buscar", "filtrar", "descargar", "formulario", "visita", "contar", "pagina"]

# En qué archivo está escrita cada dirección del sitio de la práctica.
ESCRITA = {
    "/": {"barra"},
    "/index.html": {"barra", "nuevo.html"},
    "/estilos.css": {"index.html", "nuevo.html"},
    "/avisos.js": {"index.html"},
    "/plano.svg": {"index.html"},
    "/rayas.svg": {"estilos.css"},
    "/nuevo.html": {"index.html"},
}
PRIMERA_VEZ = ["/", "/estilos.css", "/avisos.js", "/plano.svg", "/rayas.svg"]
SI = {"si", "sí", "yes"}
NO = {"no"}
LUGARES = {"bar": "barra", "none": "ninguno"}
METODOS = {"get", "post"}
EFECTOS = {"igual": "igual", "suma": "suma", "same": "igual", "adds": "suma"}
RENGLON = re.compile(r'"([A-Z]+) (\S+) HTTP/[\d.]+" (\d{3})')

IDIOMA = "es"


def t(es, en):
    return en if IDIOMA == "en" else es


def ruta(*partes):
    return os.path.join(TRABAJO, *partes)


def leer(nombre):
    try:
        with open(ruta(nombre), encoding="utf-8-sig") as archivo:
            return archivo.read()
    except UnicodeDecodeError:
        sys.exit(t(f"No puedo leer {nombre}: guardalo como texto UTF-8.",
                   f"I can’t read {nombre}: save it as UTF-8 text."))


def escribir(nombre, texto):
    with open(ruta(nombre), "w", encoding="utf-8") as archivo:
        archivo.write(texto)


def filas(nombre):
    """Las filas de una tabla escrita con | entre columnas, sin comentarios."""
    for renglon in leer(nombre).splitlines():
        renglon = renglon.strip()
        if renglon and not renglon.startswith("#"):
            yield [celda.strip().strip("`") for celda in renglon.strip("|").split("|")]


def resumen(accion, dato):
    return hashlib.sha256(f"{accion}:{dato}".encode()).hexdigest()[:10]


def elegir(numero):
    """Doce acciones que dependen solo del número, en cualquier versión de Python."""
    def orden(accion):
        return hashlib.sha256(f"{numero}:{accion}".encode()).hexdigest()
    leen = sorted(LEEN, key=orden)
    cambian = sorted(set(ACCIONES) - set(LEEN), key=orden)
    cuantas = 4 + int(orden("cuantas"), 16) % 3
    return sorted(leen[:cuantas] + cambian[:12 - cuantas], key=lambda accion: orden(accion + ":lugar"))


def preparar(numero):
    if os.path.exists(TRABAJO):
        print(t(
            "Ya hay una carpeta trabajo. Para empezar de nuevo, cambiale el nombre.",
            "There is already a trabajo folder. To start again, rename it.",
        ), file=sys.stderr)
        return 1
    os.makedirs(TRABAJO)
    os.mkdir(ruta("sitio"))
    ahora = time.time()
    for nombre in sorted(os.listdir(os.path.join(AQUI, "sitio"))):
        shutil.copyfile(os.path.join(AQUI, "sitio", nombre), ruta("sitio", nombre))
        # El plano queda con fecha de hace un año: la práctica usa esa diferencia.
        fecha = ahora - UN_ANIO if nombre == "plano.svg" else ahora
        os.utime(ruta("sitio", nombre), (fecha, fecha))
    escribir("numero.txt", f"{numero} {IDIOMA}\n")
    escribir("registro.txt", "")
    escribir("pedidos.txt", t(
        "# Una línea por dirección, con cuatro datos separados por |\n"
        "# ruta | previsto | código | dónde está escrita\n"
        "# previsto: si o no, según tu lista de antes de abrir la página\n"
        "# código: el que anotó el servidor. Si hay más de uno, separalos con comas. Si nadie la pidió, -\n"
        "# dónde está escrita: barra (la escribiste vos en el navegador), el nombre de un archivo, o ninguno\n",
        "# One line per address, with four pieces of data separated by |\n"
        "# path | expected | code | where it is written\n"
        "# expected: yes or no, according to your list from before opening the page\n"
        "# code: the one the server noted. If there is more than one, separate them with commas. If nobody asked for it, -\n"
        "# where it is written: bar (you typed it in the browser), the name of a file, or none\n",
    ))
    lineas = [t(
        "# Cambiá los dos signos de pregunta de cada línea.\n"
        "# El primero: GET o POST.\n"
        "# El segundo, qué deja repetir el mismo pedido enseguida: igual (lo pedido queda como la primera vez)\n"
        "# o suma (pasa otra vez, y eso se nota).\n",
        "# Change the two question marks on each line.\n"
        "# The first one: GET or POST.\n"
        "# The second one, what repeating the same request right away leaves: same (what was asked for stays\n"
        "# as it was the first time) or adds (it happens again, and it shows).\n",
    )]
    for lugar, accion in enumerate(elegir(numero), 1):
        lineas.append(f"{lugar} | ? | ? | {t(*ACCIONES[accion])}\n")
    escribir("metodos.txt", "".join(lineas))
    print(t(
        f"Ronda {numero}. El sitio quedó en trabajo/sitio, y tus tablas, en trabajo/pedidos.txt y trabajo/metodos.txt.",
        f"Round {numero}. The site is in trabajo/sitio, and your tables, in trabajo/pedidos.txt and trabajo/metodos.txt.",
    ))
    return 0


def normalizar(direccion):
    return "/" + direccion.split("?")[0].lstrip("/")


def leer_registro():
    """Qué códigos anotó el servidor para cada dirección pedida con GET."""
    pedidos = {}
    for metodo, direccion, codigo in RENGLON.findall(leer("registro.txt")):
        if metodo == "GET":
            pedidos.setdefault(normalizar(direccion), set()).add(codigo)
    return pedidos


def revisar_pedidos():
    avisos = []
    registro = leer_registro()
    if not registro:
        return [t(
            "trabajo/registro.txt no tiene ningún pedido: pegá ahí lo que mostró la terminal del servidor.",
            "trabajo/registro.txt has no requests: paste what the server’s terminal showed there.",
        )]
    faltan = [direccion for direccion in PRIMERA_VEZ if "200" not in registro.get(direccion, set())]
    if faltan:
        avisos.append(t(
            f"En el registro que pegaste, {len(faltan)} de los pedidos de una primera visita no están o no dieron 200. ¿Lo pegaste entero? "
            "¿Abriste una ventana privada nueva?",
            f"In the log you pasted, {len(faltan)} of the requests of a first visit are missing or didn’t give 200. Did you paste all of it? "
            "Did you open a new private window?",
        ))
    vistas = set()
    for fila in filas("pedidos.txt"):
        if len(fila) != 4:
            avisos.append(t(
                f"«{' | '.join(fila)}»: hacen falta cuatro datos separados por |.",
                f"“{' | '.join(fila)}”: four pieces of data separated by | are needed.",
            ))
            continue
        direccion, previsto, codigo, lugar = fila
        direccion = normalizar(direccion)
        previsto, lugar = previsto.lower(), lugar.lower()
        lugar = LUGARES.get(lugar, lugar)
        if direccion in vistas:
            avisos.append(t(f"{direccion}: está dos veces; juntá los códigos en una línea.",
                            f"{direccion}: it appears twice; put the codes together on one line."))
            continue
        vistas.add(direccion)
        if previsto not in SI | NO:
            avisos.append(t(f"{direccion}: en previsto escribí si o no.", f"{direccion}: under expected, write yes or no."))
        codigos = {parte for parte in re.split(r"[,\s]+", codigo) if parte and parte != "-"}
        if codigos != registro.get(direccion, set()):
            avisos.append(t(f"{direccion}: el código no coincide con lo que dice el registro.",
                            f"{direccion}: the code does not match what the log says."))
        elif not codigos and previsto in NO:
            avisos.append(t(f"{direccion}: ni la esperabas ni la pidió nadie; esta línea sobra.",
                            f"{direccion}: you did not expect it and nobody asked for it; this line is not needed."))
        # Una dirección que no es del sitio solo pudo salir del navegador o de la barra.
        automatica = direccion == "/favicon.ico" or direccion.startswith(("/.well-known/", "/apple-touch-icon"))
        posibles = ESCRITA.get(direccion, {"ninguno"} if automatica else {"ninguno", "barra"})
        if lugar not in posibles:
            avisos.append(t(f"{direccion}: revisá dónde está escrita. Buscala en los archivos del sitio.",
                            f"{direccion}: check where it is written. Look for it in the site’s files."))
    sin_fila = [direccion for direccion in registro if direccion not in vistas]
    if sin_fila:
        avisos.append(t(f"Hay {len(sin_fila)} direcciones del registro que no están en tu tabla.",
                        f"There are {len(sin_fila)} addresses in the log that are not in your table."))
    return avisos


def revisar_metodos(numero):
    avisos = []
    acciones = dict(enumerate(elegir(numero), 1))
    pendientes = set(acciones)
    for fila in filas("metodos.txt"):
        if len(fila) < 3 or not fila[0].isdecimal() or int(fila[0]) not in acciones:
            avisos.append(t(f"«{' | '.join(fila)}»: empezá con el número, el método y qué pasa al repetir, separados por |.",
                            f"“{' | '.join(fila)}”: start with the number, the method and what repeating does, separated by |."))
            continue
        lugar, metodo, efecto = int(fila[0]), fila[1].lower(), fila[2].lower()
        if lugar not in pendientes:
            avisos.append(t(f"Acción {lugar}: está dos veces.", f"Action {lugar}: it appears twice."))
            continue
        pendientes.discard(lugar)
        if metodo not in METODOS or efecto not in EFECTOS:
            avisos.append(t(f"Acción {lugar}: escribí GET o POST, y después igual o suma.",
                            f"Action {lugar}: write GET or POST, and then same or adds."))
            continue
        accion = acciones[lugar]
        if resumen(accion, metodo) != RESUMENES[accion][0]:
            avisos.append(t(f"Acción {lugar}: revisá el método. ¿Le pide al servidor que cambie algo?",
                            f"Action {lugar}: check the method. Does it ask the server to change something?"))
        if resumen(accion, EFECTOS[efecto]) != RESUMENES[accion][1]:
            avisos.append(t(f"Acción {lugar}: revisá qué pasa al repetir. Compará cómo queda todo después de una vez y después de dos.",
                            f"Action {lugar}: check what repeating does. Compare how everything is left after one time and after two."))
    if pendientes:
        avisos.append(t(f"Faltan {len(pendientes)} acciones.", f"{len(pendientes)} actions are missing."))
    return avisos


def revisar(que):
    global IDIOMA
    if not os.path.isfile(ruta("numero.txt")):
        print("No encuentro la carpeta trabajo. Empezá con preparar. / No trabajo folder: start with preparar.", file=sys.stderr)
        return 1
    numero, IDIOMA = leer("numero.txt").split()
    bien = True
    for nombre, tabla in (("pedidos", revisar_pedidos), ("metodos", lambda: revisar_metodos(numero))):
        if que not in (None, nombre):
            continue
        avisos = tabla()
        bien = bien and not avisos
        print(f"== {nombre}.txt")
        print("\n".join(avisos) if avisos else t("Todo coincide.", "Everything matches."))
    return 0 if bien else 1


def main():
    global IDIOMA
    orden, *resto = sys.argv[1:] or [""]
    if orden == "preparar":
        if resto and resto[-1] in ("es", "en"):
            IDIOMA = resto.pop()
        if not resto or (len(resto) == 1 and resto[0].isdecimal()):
            return preparar(int(resto[0]) if resto else random.randrange(1000, 100000))
    if orden == "revisar" and (not resto or resto in (["pedidos"], ["metodos"])):
        return revisar(resto[0] if resto else None)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
