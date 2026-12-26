"""Mantenimiento: arma casos, corre lo publicado y prueba el verificador. Lo llama probar.sh."""
import contextlib
import csv
import io
import re
import shutil
import sqlite3
import subprocess
import sys
import unittest.mock
from pathlib import Path

import armar
import comprobar
import consultar
import juntar
import respuesta

LAB = armar.LAB
CLASE = LAB.parents[1] / "clases/08-investigar-contener-y-recuperar"
TMP = Path(sys.argv[1]).resolve()
TABLAS = ("linea.csv", "explicaciones.csv", "afirmaciones.csv", "decisiones.csv",
          "recuperacion.csv")
fallas = 0


def ver(bien, que, detalle=""):
    global fallas
    fallas += not bien
    print(("bien  " if bien else "FALLA ") + que, flush=True)
    if not bien and detalle:
        print("      " + str(detalle).strip().replace("\n", "\n      "), flush=True)


def correr(carpeta, programa, *args):
    """La salida de un programa del laboratorio, corrido como en la práctica."""
    orden = (["sh", str(LAB / programa)] if programa.endswith(".sh") else
             [sys.executable, "-B", str(LAB / programa)])
    hecho = subprocess.run([*orden, *args], cwd=carpeta, capture_output=True, text=True,
                           encoding="utf-8", timeout=600)
    return (hecho.stdout + hecho.stderr).strip()


def adentro(programa, *args):
    """(terminó bien, salida), sin abrir otro proceso y sin el uso normal, que tarda más."""
    comprobar.problemas.clear()
    salida, bien = io.StringIO(), True
    with contextlib.redirect_stdout(salida), \
            unittest.mock.patch.object(comprobar.etapa_1, "uso_normal", lambda carpeta: True):
        try:
            programa.main([str(a) for a in args])
        except SystemExit as fin:
            bien = not fin.code
            print(fin.code or "")
    return bien, salida.getvalue()


# --- Lo publicado en la solución, en los dos idiomas ---

def bloques(archivo, lengua):
    return re.findall(rf"^```{lengua}\n(.*?)\n```$", archivo.read_text("utf-8"), re.S | re.M)


def entrega_publicada(idioma, destino):
    solucion = CLASE / ("solucion-practica.en.md" if idioma == "en" else "solucion-practica.md")
    shutil.copytree(LAB / "plantillas" / idioma, destino)
    for texto in bloques(solucion, "csv"):
        nombre = next(n for n in TABLAS
                      if texto.startswith(",".join(comprobar.COLUMNAS[n]) + "\n"))
        (destino / nombre).write_text(texto + "\n", "utf-8")
    (destino / "aviso.md").write_text(bloques(solucion, "md")[0] + "\n", "utf-8")
    return bloques(solucion, "text")


def practica(idioma):
    """La práctica con el número 27, en el orden publicado."""
    casa = TMP / f"proyecto-{idioma}"
    casa.mkdir()
    correr(casa, "armar.py", "--numero", "27", "--destino", "caso")
    shutil.copytree(casa / "caso/percha", casa / "evidencia")
    publicadas = entrega_publicada(idioma, casa / "etapa-8")
    huellas = correr(casa, "huellas.py", "evidencia")
    (casa / "etapa-8/huellas.txt").write_text(huellas + "\n", "utf-8")
    prueba = ("caso/percha", "probar", "nadia", "--evidencia", "evidencia")
    recuperar = ("caso/percha", "etapa-8/recuperacion.csv")
    salidas = [correr(casa, "huellas.py", "caso/percha", "--comparar", "etapa-8/huellas.txt")]
    shutil.copytree(casa / "evidencia", casa / "sin-cuidado")
    with open(casa / "sin-cuidado/registros/ingresos.txt", "a", encoding="utf-8") as archivo:
        archivo.write("\n")
    salidas += [
        correr(casa, "huellas.py", "sin-cuidado", "--comparar", "etapa-8/huellas.txt"),
        correr(casa, "juntar.py", "evidencia", "--horas"),
        correr(casa, "juntar.py", "evidencia", "--con", "cancelar", "--con", "pedidos/14"),
        correr(casa, "cortar.py", *prueba)]
    correr(casa, "cortar.py", "caso/percha", "clave", "nadia")
    salidas.append(correr(casa, "cortar.py", *prueba))
    correr(casa, "cortar.py", "caso/percha", "secreto")
    salidas.append(correr(casa, "cortar.py", *prueba))
    salidas.append(correr(casa, "recuperar.py", *recuperar, "--ensayo"))
    hecho = correr(casa, "recuperar.py", *recuperar)
    ver("Listo. En la tabla cambios" in hecho, f"{idioma}: la recuperación publicada anda", hecho)
    (casa / "etapa-8/recuperacion.txt").write_text("\n\n".join([*salidas[4:], hecho]), "utf-8")
    salidas.append(correr(casa, "check.sh", "caso", "evidencia", "etapa-8"))
    salidas.append(correr(casa, "respuesta.py", "caso", "etapa-8"))
    for numero, (salida, publicada) in enumerate(zip(salidas, publicadas), 1):
        ver(salida == publicada, f"{idioma}: la salida publicada {numero} es la real", salida)
    ver(len(salidas) == len(publicadas), f"{idioma}: no sobra ni falta ninguna salida")
    ver("coinciden" in correr(casa, "huellas.py", "evidencia", "--comparar",
                              "etapa-8/huellas.txt").casefold(),
        f"{idioma}: la evidencia sigue igual después de toda la práctica")
    copias = [correr(casa, "consultar.py", f"evidencia/copias/base-2026-11-{d}.db")
              for d in (23, 24, 25)]
    solucion = CLASE / ("solucion-practica.en.md" if idioma == "en" else "solucion-practica.md")
    ver(copias[0].startswith("integridad: ok") and copias[2].startswith("integridad: ok")
        and f"`{copias[1]}`" in solucion.read_text("utf-8"),
        f"{idioma}: las tres copias están como dice la solución", copias)
    return casa


# --- Otros números: el caso es coherente y una entrega correcta pasa ---

def escribir(archivo, columnas, filas):
    with open(archivo, "w", encoding="utf-8", newline="") as salida:
        tabla = csv.writer(salida, lineterminator="\n")
        tabla.writerow(columnas)
        tabla.writerows(filas)


def estado(base, prestamo):
    with consultar.duplicado(base) as abierta:
        return abierta.execute(
            "SELECT prestamos.estado, pedidos.estado, pedidos.id FROM prestamos JOIN pedidos "
            "ON pedidos.id = pedido_id WHERE prestamos.id = ?", (prestamo,)).fetchone()


def coherente(caso, r):
    """Lo que la respuesta dice, buscado en la evidencia sin usarla."""
    percha, faltas = caso / "percha", []
    renglones = juntar.leer(percha)
    suyos = [(m, a, t) for m, a, _, t in renglones if r["origen"] in t]
    trazas = {t for t in r["trazas"]}
    if {x for _, _, t in suyos for x in trazas if x in t} != trazas:
        faltas.append("una traza de quien entró no está en ningún registro")
    dia = [(m, t) for m, a, _, t in renglones
           if a == "base.csv" and ",cancelar," in t and m.startswith("2026-11-25")]
    desde_ahi = [t for _, t in dia if t.rsplit(",", 1)[1] in trazas]
    if len(desde_ahi) != len(r["afectados"]) or len(dia) != len(desde_ahi) + 2:
        faltas.append(f"el miércoles hay {len(dia)} cancelaciones y {len(desde_ahi)} son de ahí")
    horas = {a: h for a, h in juntar.horas_sin_senal(renglones).items() if h}
    if list(horas) != ["web.jsonl"] or horas["web.jsonl"][0] != r["hueco"]["desde"][:13]:
        faltas.append(f"el hueco no es el que dice la respuesta: {horas}")
    if any(r["hueco"]["desde"] <= m < r["hueco"]["hasta"] for m, a, _, _ in renglones
           if a == "web.jsonl"):
        faltas.append("la web anotó algo en el hueco")
    if consultar.comprobar(percha / "copias" / r["copia_buena"]) or not consultar.comprobar(
            percha / "copias" / r["copia_rota"]):
        faltas.append("la copia buena o la rota no son esas")
    for prestamo in r["afectados"]:
        if estado(percha / "base.db", prestamo)[:2] != ("cancelado", "cancelado"):
            faltas.append(f"el préstamo {prestamo} no quedó cancelado")
        antes = estado(percha / "copias" / r["copia_buena"], prestamo)
        if (antes is None) != (prestamo == r["sin_copia"]) or antes and antes[0] != "reservado":
            faltas.append(f"el préstamo {prestamo} no está como se espera en la copia buena")
    ingresos = [t for _, a, t in suyos if a == "ingresos.txt" and f"usuario={r['cuenta']} " in t]
    if bool(ingresos) != (r["camino"] == "clave"):
        faltas.append("los ingresos no van con el camino")
    return faltas


def entrega_minima(caso, r, propia):
    """Una entrega correcta, armada con la respuesta: sirve para cualquier número."""
    propia.mkdir()
    (propia / "huellas.txt").write_text(
        "".join(f"{h}  {a}\n" for a, h in r["huellas"].items()), "utf-8")
    hechos = [(m, "-", "Un pedido desde esa dirección", f"{a}:{n}", "hecho")
              for m, a, n, t in juntar.leer(caso / "percha")
              if any(x in t for x in r["trazas"]) and m < r["hueco"]["desde"]]
    hechos += [(m, "", "Una cancelación", f"registros/{a}:{n}", "Hecho")
               for m, a, n, t in juntar.leer(caso / "percha") if ",cancelar," in t]
    hueco = (r["hueco"]["desde"][:16], r["hueco"]["hasta"][:16], "Qué se miró", "web.jsonl",
             "no se sabe")
    escribir(propia / "linea.csv", comprobar.COLUMNAS["linea.csv"], [*hechos, hueco])
    for nombre in ("explicaciones.csv", "decisiones.csv", "aviso.md", "recuperacion.txt"):
        shutil.copy(TMP / "proyecto-es/etapa-8" / nombre, propia)
    escribir(propia / "explicaciones.csv", comprobar.COLUMNAS["explicaciones.csv"],
             [(f"E{n}", "Otra", "Algo", "base.csv:3", "contradicha") for n in range(3)])
    escribir(propia / "afirmaciones.csv", comprobar.COLUMNAS["afirmaciones.csv"],
             [(n, v, "-" if v == "sin sustento" else "base.csv:12", "Se ve ahí")
              for n, (v, _) in r["veredictos"].items()])
    escribir(propia / "recuperacion.csv", comprobar.COLUMNAS["recuperacion.csv"],
             [fila for p in r["afectados"] for fila in (
                 ("prestamos", p, "reservado", r["copia_buena"]),
                 ("pedidos", estado(caso / "percha/base.db", p)[2], "aceptado", "base.csv"))])


def otros_numeros():
    vistos = set()
    for numero in range(1, 31):
        casa = TMP / f"n{numero}"
        caso = armar.armar(numero, casa / "caso")
        r = armar.abrir(caso)
        vistos.add((r["camino"], r["cuenta"], r["copia_rota"][-5:-3], len(r["afectados"])))
        faltas = coherente(caso, r)
        shutil.copytree(caso / "percha", casa / "evidencia")
        entrega_minima(caso, r, casa / "e")
        correr(casa, "recuperar.py", "caso/percha", "e/recuperacion.csv")
        correr(casa, "cortar.py", "caso/percha", "secreto")
        cuenta = r["ajeno"] or r["cuenta"]
        correr(casa, "cortar.py", "caso/percha", "clave", cuenta)
        bien, salida = adentro(comprobar, caso, casa / "evidencia", casa / "e")
        if numero < 4:
            salida = correr(casa, "comprobar.py", "caso", "evidencia", "e")
            bien = "Las piezas encajan." in salida
        _, comparada = adentro(respuesta, caso, casa / "e")
        ver(not faltas and bien and "Coincide con la respuesta." in comparada,
            f"caso {numero}: es coherente y una entrega correcta pasa",
            "\n".join([*faltas, salida, comparada]))
        shutil.rmtree(casa)
    ver({v[0] for v in vistos} == {"clave", "sesion"} and {v[1] for v in vistos} == {
        "nadia", "gaspar"} and {v[2] for v in vistos} == {"23", "24"} and {
        v[3] for v in vistos} == {3, 4}, "entre 30 números aparecen todas las variantes", vistos)


# --- El verificador: otras entregas válidas y otras que no ---

def variante(nombre, cambios=None, base=None, evidencia=None):
    """Un duplicado de la práctica con archivos cambiados. cambios: {archivo: función}"""
    casa = TMP / "variantes" / nombre
    shutil.copytree(TMP / "proyecto-es", casa)
    for archivo, funcion in (cambios or {}).items():
        camino = casa / "etapa-8" / archivo
        antes = camino.read_text("utf-8")
        despues = funcion(antes)
        assert despues != antes, f"{nombre}: el cambio en {archivo} no cambió nada"
        camino.write_text(despues, "utf-8")
    if base:
        base(casa)
    if evidencia:
        evidencia(casa)
    return casa


def por(*pares):
    def cambiar(texto):
        for viejo, nuevo in pares:
            assert viejo in texto, f"no está: {viejo}"
            texto = texto.replace(viejo, nuevo)
        return texto
    return cambiar


def acepta(que, nombre, **datos):
    casa = variante(nombre, **datos)
    bien, salida = adentro(comprobar, casa / "caso", casa / "evidencia", casa / "etapa-8")
    ver(bien, f"acepta {que}", salida)
    shutil.rmtree(casa)


def rechaza(que, mensaje, nombre, **datos):
    casa = variante(nombre, **datos)
    bien, salida = adentro(comprobar, casa / "caso", casa / "evidencia", casa / "etapa-8")
    ver(not bien and mensaje in salida, f"rechaza {que}", salida)
    shutil.rmtree(casa)


def responde(que, mensaje, nombre, **datos):
    casa = variante(nombre, **datos)
    _, salida = adentro(respuesta, casa / "caso", casa / "etapa-8")
    ver(mensaje in salida, f"la respuesta marca {que}", salida)
    shutil.rmtree(casa)


def sql(*ordenes):
    def cambiar(casa):
        base = sqlite3.connect(casa / "caso/percha/base.db")
        with base:
            for orden in ordenes:
                base.execute(orden)
        base.close()
    return cambiar


def con_punto_y_coma(texto):
    salida = io.StringIO()
    csv.writer(salida, delimiter=";", lineterminator="\r\n").writerows(csv.reader(
        io.StringIO(texto)))
    return "\ufeff" + salida.getvalue()


def horas_sueltas(texto):
    vieja = next(r for r in texto.splitlines() if r.endswith(",no se sabe"))
    return texto.replace(vieja, "\n".join(
        f"2026-11-25 {h}:00,2026-11-25 {h}:59,No se sabe qué se miró,registros/web.jsonl,No se sabe"
        for h in (16, 17, 18, 19)))


def sin_fila(final):
    return lambda texto: "\n".join(r for r in texto.splitlines() if not r.endswith(final)) + "\n"


def recuperar_de_mas(casa):
    """Recupera el préstamo 10, se da cuenta y lo vuelve atrás."""
    tabla = casa / "etapa-8/recuperacion.csv"
    buena = tabla.read_text("utf-8")
    for prestamo, pedido in (("reservado", "aceptado"), ("cancelado", "cancelado")):
        tabla.write_text(buena + f"prestamos,10,{prestamo},base.csv:96\n"
                         f"pedidos,17,{pedido},base.csv:96\n", "utf-8")
        correr(casa, "recuperar.py", "caso/percha", "etapa-8/recuperacion.csv")


def copia_entera(casa):
    shutil.copyfile(casa / "evidencia/copias/base-2026-11-23.db", casa / "caso/percha/base.db")


def otra_evidencia(casa):
    """La evidencia se copió después de arreglar, con sus huellas nuevas."""
    shutil.rmtree(casa / "evidencia")
    shutil.copytree(casa / "caso/percha", casa / "evidencia")
    (casa / "etapa-8/huellas.txt").write_text(correr(casa, "huellas.py", "evidencia"), "utf-8")


def sumar_renglon(casa):
    with open(casa / "evidencia/registros/base.csv", "a", encoding="utf-8") as archivo:
        archivo.write("\n")


def verificador():
    acepta("tablas con punto y coma, como las guarda una planilla", "planilla",
           cambios={t: con_punto_y_coma for t in TABLAS})
    acepta("el hueco hora por hora, con rutas y mayúsculas", "horas",
           cambios={"linea.csv": horas_sueltas})
    acepta("las huellas de sha256sum", "sha256sum",
           cambios={"huellas.txt": lambda t: re.sub(r"(?m)^(\w{64})  ", r"\1  ./", t)})
    acepta("dos explicaciones que no se pueden separar", "empate",
           cambios={"explicaciones.csv": por(("se sostiene", "No se puede decidir."))})
    acepta("palabras en inglés en la plantilla en español", "ingles",
           cambios={"linea.csv": por((",hecho", ",fact"), (",no se sabe", ",not known")),
                    "afirmaciones.csv": por(("sin sustento", "Unsupported"))})
    acepta("no avisar, con su razón", "no-avisar", cambios={"aviso.md": lambda t: re.sub(
        r"(?s)## 3\. El texto\n.*?\n## 4",
        "## 3. La razón para no avisar\n\nLa norma que miré no obliga, y Olga llama a cada grupo."
        "\n\n## 4", t)})
    acepta("algo recuperado de más y corregido", "corregido", base=recuperar_de_mas)
    otra = "5,La web entera por una hora,Todo,Nadie puede pedir,Olga,Las 13\n"
    acepta("otra decisión más y otro orden", "orden",
           cambios={"decisiones.csv": lambda t: t.replace("\n1,", "\n9,") + otra})
    acepta("los estados con mayúscula y préstamos con tilde", "tildes",
           cambios={"recuperacion.csv": por(("prestamos,", "Préstamos,"),
                                            ("reservado", "Reservado"))})

    acepta("una afirmación sin sustento con la evidencia vacía", "vacia",
           cambios={"afirmaciones.csv": por((",sin sustento,-,", ",sin sustento,,"))})
    razon = "\n\nLa norma que leí no lo pide, y Olga llama a cada grupo hoy.\n\n## 4"
    acepta("todas esas diferencias juntas", "juntas", cambios={
        "linea.csv": lambda t: con_punto_y_coma(horas_sueltas(t)),
        "explicaciones.csv": lambda t: con_punto_y_coma(t.replace("se sostiene",
                                                                  "No se puede decidir")),
        "decisiones.csv": lambda t: t.replace("\n1,", "\n9,") + otra,
        "aviso.md": lambda t: re.sub(r"(?s)(## 3\. El texto).*?\n## 4",
                                     lambda parte: parte[1] + razon, t)})

    rechaza("una evidencia que cambió", "la evidencia no coincide", "tocada",
            evidencia=sumar_renglon)
    rechaza("una evidencia copiada después de arreglar", "no es el caso como estaba", "tarde",
            evidencia=otra_evidencia)
    rechaza("un hueco que no está dicho", "le faltan señales", "sin-hueco",
            cambios={"linea.csv": sin_fila("no se sabe")})
    rechaza("un hueco dicho a medias", "le faltan señales", "medio-hueco",
            cambios={"linea.csv": por(("2026-11-25T19:59", "2026-11-25T18:59"))})
    rechaza("un hueco sin el nombre de la fuente", "le faltan señales", "hueco-ajeno",
            cambios={"linea.csv": por(("web.jsonl,no se sabe", "red.csv,no se sabe"))})
    rechaza("un renglón que no existe", "no tiene el renglón 9999", "inventado",
            cambios={"linea.csv": por(("base.csv:83", "base.csv:9999"))})
    rechaza("un hecho sin el renglón", "un hecho cita también el renglón", "sin-renglon",
            cambios={"linea.csv": por(("base.csv:83", "base.csv"))})
    rechaza("un hecho sin fuente", "falta citar un archivo", "sin-fuente",
            cambios={"linea.csv": por(("base.csv:83; base.db", "me lo contaron"))})
    rechaza("un hecho con el renglón de otro momento", "la fila dice otro momento", "otro",
            cambios={"linea.csv": por(("base.csv:83", "base.csv:91"))})
    rechaza("dos explicaciones", "van al menos 3 filas", "dos",
            cambios={"explicaciones.csv": lambda t: "\n".join(t.splitlines()[:3]) + "\n"})
    rechaza("una explicación contradicha sin nada en contra", "falta citar un archivo",
            "contradicha", cambios={"explicaciones.csv": por(("ingresos.txt:148", "el ingreso"))})
    rechaza("una afirmación sin fila", "una fila por cada afirmación", "faltante",
            cambios={"afirmaciones.csv": lambda t: "\n".join(t.splitlines()[:-1]) + "\n"})
    rechaza("un veredicto que no existe", "en veredicto va", "falsa",
            cambios={"afirmaciones.csv": por(("sin sustento", "falsa"))})
    rechaza("una probada sin evidencia", "falta citar un archivo", "porque-si",
            cambios={"afirmaciones.csv": por(("ingresos.txt:142-148", "Es obvio"))})
    rechaza("una contradicha con la evidencia vacía", "falta citar un archivo", "muda",
            cambios={"afirmaciones.csv": por(("web/sesiones.py:14-16", ""))})
    rechaza("una sola decisión", "van al menos 2 filas", "una",
            cambios={"decisiones.csv": lambda t: "\n".join(t.splitlines()[:2]) + "\n"})
    rechaza("la copia entera puesta encima", "falta o cambió una fila", "entera",
            base=copia_entera)
    rechaza("un cambio que no está en la tabla", "cambió algo que no está", "callado",
            base=sql("UPDATE prestamos SET estado = 'reservado' WHERE id = 10",
                     "UPDATE pedidos SET estado = 'aceptado' WHERE id = 17"))
    rechaza("un préstamo sin su pedido", "van juntos", "solo",
            cambios={"recuperacion.csv": lambda t: "\n".join(
                r for r in t.splitlines() if not r.startswith("pedidos,14,")) + "\n"},
            base=sql("UPDATE pedidos SET estado = 'cancelado' WHERE id = 14"))
    rechaza("una base sin recuperar", "esperabas «reservado»", "pendiente",
            base=sql("UPDATE prestamos SET estado = 'cancelado' WHERE id = 11"))
    rechaza("las cancelaciones borradas de la base", "falta o cambió una fila", "borradas",
            base=sql("DELETE FROM cambios WHERE accion = 'cancelar'"))
    rechaza("un aviso sin enlace a la norma", "falta el enlace", "sin-enlace",
            cambios={"aviso.md": lambda t: re.sub(r"https?://\S+", "la ley", t)})
    plantilla = (LAB / "plantillas/es/aviso.md").read_text("utf-8")
    rechaza("la plantilla del aviso sin completar", "falta completar la parte 1, 2, 3, 4",
            "plantilla", cambios={"aviso.md": lambda t: plantilla})
    casa = variante("rota", base=sql("UPDATE personas SET clave = 'otra' WHERE usuario = 'nadia'"))
    salida = correr(casa, "comprobar.py", "caso", "evidencia", "etapa-8")
    ver("Hay que arreglar" in salida and "nadia no pudo entrar" in salida,
        "rechaza una web que no pasa el uso normal", salida)

    secreto_viejo = {"base": lambda casa: shutil.copyfile(
        casa / "evidencia/web/ajustes.json", casa / "caso/percha/web/ajustes.json")}
    responde("que la sesión vieja sigue entrando", "mirá  la sesión vieja de nadia", "sesion",
             **secreto_viejo)
    responde("lo permitido puesto entre lo recuperado", "fue el trabajo de Nadia", "acusada",
             cambios={"recuperacion.csv": lambda t: t + "prestamos,10,reservado,base.csv:96\n"})
    responde("lo que faltó recuperar", "te faltó recuperar 19", "faltó",
             cambios={"recuperacion.csv": lambda t: "\n".join(
                 r for r in t.splitlines() if not r.startswith("prestamos,19,")) + "\n"})
    responde("un veredicto distinto", "la 2 es «sin sustento»", "veredicto",
             cambios={"afirmaciones.csv": por(("2,sin sustento,-", "2,probada,base.csv:91"))})


def programas(casa):
    """Lo que contestan cuando algo está mal."""
    for que, mensaje, args in (
            ("armar encima de otra carpeta", "ya existe y no la toqué",
             ("armar.py", "--numero", "27", "--destino", "caso")),
            ("borrar una carpeta que no es un caso", "no la borro",
             ("armar.py", "--numero", "27", "--destino", "evidencia", "--forzar")),
            ("una cuenta que no existe", "no hay una cuenta nadie",
             ("cortar.py", "caso/percha", "clave", "nadie")),
            ("probar sin la evidencia", "Falta --evidencia",
             ("cortar.py", "caso/percha", "probar", "nadia")),
            ("una consulta mal escrita", "La consulta no anduvo",
             ("consultar.py", "evidencia/base.db", "SELECT nada FROM ninguna")),
            ("un caso que no es", "no es un caso de armar.py",
             ("comprobar.py", "evidencia", "evidencia", "etapa-8"))):
        salida = correr(casa, *args)
        ver(mensaje in salida and "Traceback" not in salida, f"avisa ante {que}", salida)
    tabla = casa / "mala.csv"
    escribir(tabla, comprobar.COLUMNAS["recuperacion.csv"],
             [("prestamos", 10, "reservado", "x"), ("prestamos", 999, "reservado", "x")])
    antes = estado(casa / "caso/percha/base.db", 10)
    salida = correr(casa, "recuperar.py", "caso/percha", "mala.csv")
    ver("No cambié nada" in salida and estado(casa / "caso/percha/base.db", 10) == antes,
        "si una fila de la recuperación no se puede, no cambia ninguna", salida)


def reglas_propias(casa):
    """Las reglas de la etapa 7 corren sobre este caso, si esa clase está en el repositorio."""
    otro = LAB.parent / "07-vigilar-y-saber-cuando-no-se-ve"
    solucion = LAB.parents[1] / "clases" / otro.name / "solucion-practica.md"
    if not (otro / "vigilar.py").is_file() or not solucion.is_file():
        print("aviso no probé las reglas de la etapa 7: todavía no está en el repositorio")
        return
    etapa = casa / "etapa-7"
    etapa.mkdir()
    codigo = bloques(solucion, "python")
    for nombre, texto in zip(("leer.py", "reglas.py"), codigo):
        (etapa / nombre).write_text(texto + "\n", "utf-8")
    hecho = subprocess.run([sys.executable, "-B", str(otro / "vigilar.py"), "evidencia", "etapa-7"],
                           cwd=casa, capture_output=True, text=True, encoding="utf-8")
    ver("nadia entró desde 203.0.113.32 después de 6 fallos" in hecho.stdout,
        "la regla de los fallos de la etapa 7 ve el ingreso del caso 27",
        hecho.stdout + hecho.stderr)


def main():
    casa = practica("es")
    practica("en")
    programas(casa)
    verificador()
    reglas_propias(casa)
    otros_numeros()
    sys.exit(f"\n{fallas} comprobaciones fallaron." if fallas else None)


if __name__ == "__main__":
    main()
