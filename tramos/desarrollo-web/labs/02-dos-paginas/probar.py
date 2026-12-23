"""Mantenimiento: arma las páginas publicadas en la clase y las prueba con check.sh y con navegadores.

Las salidas que publican los textos de la clase tienen que ser las de esta corrida.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

lab = Path(sys.argv[1])
sys.path.insert(0, str(lab))
sys.dont_write_bytecode = True
from navegador import Navegador  # noqa: E402

clase = lab.parent.parent / "clases" / "02-html-y-css"
problemas = []


def leer(nombre, sufijo):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def publicados(sufijo):
    texto = leer("solucion-practica", sufijo)
    hallados = dict(re.findall(r"^`([\w.]+)`:\n\n```(?:html|css)\n(.*?)^```$", texto, re.M | re.S))
    assert set(hallados) == {"arreglos.html", "nuevo.html", "estilos.css"}, set(hallados)
    funcion = re.search(r"^```python\n(def campos_sin_etiqueta.*?)^```$", texto, re.M | re.S)[1]
    plantilla = (lab / "inicial" / "revisar.py").read_text("utf-8")
    hallados["revisar.py"] = re.sub(r"^def campos_sin_etiqueta.*?____\n", lambda _: funcion, plantilla, flags=re.M | re.S)
    assert "____" not in hallados["revisar.py"]
    return hallados


def armar(carpeta, archivos):
    shutil.copytree(lab / "inicial", carpeta)
    for nombre, cuerpo in archivos.items():
        (carpeta / nombre).write_text(cuerpo, "utf-8")
    return carpeta


def mostrar(titulo, salida, archivo, sufijos=("", ".en")):
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in sufijos:
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def cambiar(texto, viejo, nuevo, veces=1):
    assert viejo in texto, viejo
    return texto.replace(viejo, nuevo, veces)


def probar_check(tmp, buenas):
    def check(archivos):
        with tempfile.TemporaryDirectory(dir=tmp) as otra:
            for nombre, cuerpo in archivos.items():
                if cuerpo is not None:
                    (Path(otra) / nombre).write_text(cuerpo, "utf-8")
            r = subprocess.run(["sh", str(lab / "check.sh"), otra], text=True, encoding="utf-8", capture_output=True, timeout=60)
            return r.returncode, r.stdout + r.stderr

    for idioma, archivos in buenas.items():
        codigo, salida = check(archivos)
        print(f"\n--- check.sh con la solución ({idioma})\n{salida}")
        assert codigo == 0 and "FALLA" not in salida and "MIRÁ" not in salida

    def con(nombre, *cambios):
        cuerpo = buenas["es"][nombre]
        for viejo, nuevo in cambios:
            cuerpo = cambiar(cuerpo, viejo, nuevo)
        return {**buenas["es"], nombre: cuerpo}

    lista, alta, hoja, programa = "arreglos.html", "nuevo.html", "estilos.css", "revisar.py"
    por_titulo = '<label for="titulo">Qué hay que arreglar (obligatorio)</label>\n        <input id="titulo" name="titulo" type="text" required>'
    valen = {
        "etiqueta que envuelve": con(alta, (por_titulo, '<label>Qué hay que arreglar <input name="titulo" required></label>')),
        "etiqueta que envuelve y además usa for": con(alta, (por_titulo, '<label for="t">Qué <input id="t" name="titulo"></label>')),
        "otros id": con(alta, ('for="sector"', 'for="donde"'), ('id="sector"', 'id="donde"')),
        "button sin type": con(alta, ('<button type="submit">', "<button>")),
        "input submit": con(alta, ('<button type="submit">Guardar</button>', '<input type="submit" value="Guardar">')),
        "tags en mayúsculas": con(alta, ("<main>", "<MAIN>"), ("</main>", "</MAIN>"), ('method="post"', 'METHOD="POST"')),
        "sin cerrar filas ni celdas": con(lista, *[(x, "") for x in ("</td>", "</tr>", "</th>") for _ in range(4)]),
        "barra al final": con(lista, ('<meta charset="utf-8">', '<meta charset="UTF-8" />')),
        "viewport con más datos": con(lista, ('"width=device-width"', '"width=device-width, initial-scale=1"')),
        "número como encabezado de fila": con(lista, ("<td>4</td>", '<th scope="row">4</th>')),
        "sin thead ni tbody": con(lista, ("<thead>", ""), ("</thead>", ""), ("<tbody>", ""), ("</tbody>", "")),
        "enlaces con ./": con(lista, ('<a href="nuevo.html">', '<a href="./nuevo.html">')),
        "una sección con h2": con(alta, ("<form ", "<h2>Datos</h2><form ")),
        "outline con medida en decimales": con(hoja, ("outline: 3px solid #b3261e", "outline: 0.2rem solid #b3261e")),
        "min-width en la consulta": con(hoja, ("(width >= 40rem)", "(min-width: 40rem)")),
        "comprensión de listas": con(programa, (buenas["es"][programa].split('en destinos."""\n')[1].split("\n\n\nif ")[0],
                                     '    return [c["name"] for c in campos if c["id"] not in destinos]')),
    }
    for motivo, archivos in valen.items():
        codigo, salida = check(archivos)
        assert codigo == 0 and "FALLA" not in salida, motivo + "\n" + salida
        print("check.sh acepta:", motivo)
    codigo, salida = check(con(hoja, ("outline: 3px solid #b3261e", "outline: none; border: 3px solid")))
    assert codigo == 0 and "MIRÁ" in salida
    print("check.sh acepta y avisa: outline reemplazado por un borde")

    rechaza = {
        "falta una página": ({**buenas["es"], alta: None}, "no encontré nuevo.html"),
        "página vacía": ({**buenas["es"], lista: ""}, "empieza con <!doctype html>"),
        "sin doctype": (con(lista, ("<!doctype html>\n", "")), "doctype"),
        "sin lang": (con(lista, (' lang="es"', "")), "idioma"),
        "sin charset": (con(alta, ('<meta charset="utf-8">', "")), "charset"),
        "sin viewport": (con(alta, ('<meta name="viewport" content="width=device-width">', "")), "viewport"),
        "hoja comentada": (con(alta, ('<link rel="stylesheet" href="estilos.css">', '<!-- <link rel="stylesheet" href="estilos.css"> -->')), "enlaza una hoja"),
        "hoja con otro nombre": (con(alta, ('href="estilos.css"', 'href="estilo.css"')), "enlaza una hoja"),
        "aspecto en el HTML": (con(lista, ("<h1>", '<h1 style="color: red">')), "aspecto"),
        "h1 como div": (con(lista, ("<h1>Arreglos</h1>", "<div>Arreglos</div>")), "un solo <h1>"),
        "saltea niveles": (con(alta, ("<form ", "<h3>Datos</h3><form ")), "saltean"),
        "id repetido": (con(alta, ('id="sector"', 'id="titulo"')), "repetido"),
        "encabezados con td": (con(lista, ('<th scope="col">Sector</th>', "<td>Sector</td>")), "encabezados <th>"),
        "sin caption": (con(lista, ("<caption>Arreglos cargados, del más nuevo al más viejo</caption>", "")), "caption"),
        "una celda de menos": (con(lista, ("<td>Lavadero</td>", "")), "tantas celdas"),
        "sin enlace al formulario": (con(lista, ('<a href="nuevo.html">Cargar un arreglo</a>', "")), "enlace"),
        "for sin su id": (con(alta, ('for="detalle"', 'for="detalles"')), "<label>"),
        "etiqueta vacía": (con(alta, (">Detalle</label>", "></label>")), "<label>"),
        "solo placeholder": (con(alta, ('<label for="detalle">Detalle</label>', ""), ('rows="4"', 'rows="4" placeholder="Detalle"')), "<label>"),
        "campo sin name": (con(alta, (' name="sector"', "")), "name"),
        "div como botón": (con(alta, ('<button type="submit">Guardar</button>', '<div class="boton">Guardar</div>')), "botón"),
        "button que no envía": (con(alta, ('type="submit"', 'type="button"')), "botón"),
        "método GET": (con(alta, ('method="post"', 'method="get"')), "method"),
        "etiqueta sin cerrar": (con(alta, ("Detalle</label>", "Detalle")), "abierto"),
        "mismo título": (con(alta, ("<title>Cargar un arreglo", "<title>Arreglos de la cooperativa")), "su propio <title>"),
        "sin consulta de medios": (con(hoja, ("@media (width >= 40rem) {", ""), ("1rem;\n  }\n}\n", "1rem;\n  }\n")), "consulta de medios"),
        "función sin completar": ({**buenas["es"], programa: (lab / "inicial" / programa).read_text("utf-8")}, "campos_sin_etiqueta"),
        "función al revés": (con(programa, ("not in destinos:", "in destinos:")), "campos_sin_etiqueta"),
        "función que mira el name": (con(programa, ('campo["id"] not in', 'campo["name"] not in')), "campos_sin_etiqueta"),
        "función que da el id": (con(programa, ('faltan.append(campo["name"])', 'faltan.append(campo["id"])')), "campos_sin_etiqueta"),
        "función que solo muestra": (con(programa, ("    return faltan\n", "    print(faltan)\n")), "campos_sin_etiqueta"),
    }
    for motivo, (archivos, esperado) in rechaza.items():
        codigo, salida = check(archivos)
        renglones = [x for x in salida.splitlines() if x.startswith("FALLA")]
        assert codigo != 0 and any(esperado in x for x in renglones), motivo + "\n" + salida
        print("check.sh rechaza:", motivo, "|", next(x for x in renglones if esperado in x))


def recorrido(paradas):
    return ", ".join(p[0] for p in paradas)


def marcas(paradas):
    return ", ".join(sorted({p[1] for p in paradas}))


def etiquetas(nav, archivo):
    """Toca cada etiqueta y dice qué campo quedó activo."""
    nav.abrir(archivo)
    renglones = []
    for texto, destino in nav.correr("return [...document.querySelectorAll('label')].map(e => [e.textContent.trim(), e.htmlFor])"):
        nav.correr("document.activeElement.blur()")
        nav.tocar(f'label[for="{destino}"]')
        renglones.append((texto, destino, nav.activo()[0]))
    return renglones


def probar_en(nav, carpeta, sufijo, chrome):
    """Las pruebas de la clase con las páginas de una edición."""
    def nueva(nombre, html, css=None):
        (carpeta / nombre).write_text(html, "utf-8")
        if css is not None:
            (carpeta / nombre.replace(".html", ".css")).write_text(css, "utf-8")
        return carpeta / nombre

    lista, alta, hoja = ((carpeta / n).read_text("utf-8") for n in ("arreglos.html", "nuevo.html", "estilos.css"))
    salida = ""
    for nombre in ("arreglos.html", "nuevo.html"):
        nav.abrir(carpeta / nombre)
        paradas = nav.tabular()
        salida += f"{nombre}, con Tab: {recorrido(paradas)}\n{nombre}, marca del foco: {marcas(paradas)}\n"
        if chrome:
            nav.telefono(320)
            nav.abrir(carpeta / nombre)
            salida += f"{nombre}, a 320 píxeles: el contenido mide {nav.anchos()[1]}\n"
            nav.pedir("POST", nav.sesion + "/goog/cdp/execute", {"cmd": "Emulation.clearDeviceMetricsOverride", "params": {}})
    for _, destino, activo in etiquetas(nav, carpeta / "nuevo.html"):
        salida += f"nuevo.html, al tocar la etiqueta de {destino}: se activa {activo}\n"
    if chrome:
        mostrar(f"las dos páginas en Chrome{sufijo}", salida, "solucion-practica", (sufijo,))
    else:
        print(f"\n--- las dos páginas en Firefox{sufijo}\n{salida}", end="")
    assert "con Tab: arreglos.html, nuevo.html, titulo, sector, detalle, button\n" in salida, salida
    assert salida.count("marca del foco: solid 3px\n") == 2 and all(
        f"etiqueta de {c}: se activa {c}\n" in salida for c in ("titulo", "sector", "detalle")), salida

    # Con required vacío no sale de la página; con texto va a una dirección que nadie atiende.
    nav.abrir(carpeta / "nuevo.html")
    antes = nav.direccion()
    nav.tocar("button")
    assert nav.direccion() == antes and nav.activo()[0] == "titulo"
    nav.correr("document.getElementById('titulo').value = 'x'")
    try:
        nav.tocar("button")
        nav.direccion()
    except RuntimeError as error:
        print("al enviar:", str(error).splitlines()[0])
    for _ in range(50):
        if not chrome or nav.direccion().endswith("/arreglos"):
            break
        time.sleep(0.1)
    else:
        sys.exit("el formulario no salió hacia /arreglos")

    # Sin la hoja de estilos, qué le dice el navegador a un programa de asistencia.
    for nombre, texto, selectores in (("sin1.html", lista, ("h1", "table", "th")), ("sin2.html", alta, ("h1", "#titulo", "#sector", "#detalle", "button"))):
        nav.abrir(nueva(nombre, cambiar(texto, '<link rel="stylesheet" href="estilos.css">', "")))
        for s in selectores:
            print("sin estilos:", s, "->", *nav.para_un_programa(s))
            assert nav.para_un_programa(s)[1] or s == "th", s
    if not chrome:
        return

    # La fila del repuesto, con y sin el corte.
    nav.telefono(320)
    nueva("larga.css", "")
    nav.abrir(nueva("larga.html", cambiar(lista, "estilos.css", "larga.css"), cambiar(hoja, "  overflow-wrap: anywhere;\n", "")))
    mide = nav.anchos()[1]
    assert mide > 320
    # El ancho exacto depende de las letras instaladas: se admite una diferencia chica con lo publicado.
    dice = re.search(r"^arreglos\.html sin overflow-wrap, a 320 píxeles: el contenido mide (\d+)$", leer("solucion-practica", sufijo), re.M)
    print("sin overflow-wrap:", mide)
    if not dice or abs(int(dice[1]) - mide) > 40:
        problemas.append(f"solucion-practica{sufijo}.md no trae el ancho sin overflow-wrap ({mide})")
    # Cortar en todas las celdas parte palabras cortas: la celda del sector queda más angosta que su palabra.
    nav.abrir(nueva("larga.html", cambiar(lista, "estilos.css", "larga.css"), cambiar(hoja, ".arreglo {", "th, td {")))
    print("cortar en todas:", nav.anchos(), nav.correr(
        "return [...document.querySelectorAll('tr')].map(f => [...f.children].map(c => Math.round(c.getBoundingClientRect().width) + 'x' + Math.round(c.getBoundingClientRect().height)).join(' '))"))
    nav.abrir(nueva("larga.html", cambiar(cambiar(cambiar(lista, "estilos.css", "larga.css"), "<table>", '<div class="caja"><table>'), "</table>", "</table></div>"),
                    cambiar(hoja, "  overflow-wrap: anywhere;\n", "") + ".caja { overflow-x: auto; }\n"))
    assert nav.anchos()[1] == 320, nav.anchos()
    print("con una caja que se desplaza:", nav.anchos(), "Tab:", recorrido(nav.tabular()))

    # Sin viewport, el modo teléfono arma la página más ancha.
    con_vista = nav.abrir(carpeta / "arreglos.html") or nav.anchos()[0]
    nav.abrir(nueva("sinvista.html", cambiar(lista, '<meta name="viewport" content="width=device-width">', "")))
    mostrar(f"viewport{sufijo}", f"arreglos.html con el viewport: se arma con {con_vista} píxeles de ancho\n"
            f"arreglos.html sin el viewport: se arma con {nav.anchos()[0]} píxeles de ancho\n", "error-solucion", (sufijo,))
    nav.pedir("POST", nav.sesion + "/goog/cdp/execute", {"cmd": "Emulation.clearDeviceMetricsOverride", "params": {}})

    # La regla de la nota 7: al llegar al botón no hay marca.
    nav.abrir(nueva("nota7.html", cambiar(alta, "estilos.css", "nota7.css"),
                    re.sub(r":focus-visible \{.*?\}\n", "", hoja, flags=re.S) + ":focus { outline: none; }\n"))
    assert marcas(nav.tabular()) == "nada"
    # La prueba mínima de la nota 2: for cruzados, y el programa no lo nota.
    cruzada = alta.replace('for="titulo"', 'for="X"').replace('for="detalle"', 'for="titulo"').replace('for="X"', 'for="detalle"')
    nueva("cruzada.html", cruzada)
    assert " 0 sin etiqueta" in revisar(carpeta, "cruzada.html")
    assert etiquetas(nav, carpeta / "cruzada.html")[0][2] == "detalle"


def probar_taller(nav, carpeta, chrome):
    taller = carpeta / "taller.html"
    nav.abrir(taller)
    paradas = nav.tabular()
    salida = f"con Tab: {recorrido(paradas)}\nmarca del foco: {marcas(paradas)}\n"
    for texto, _, activo in etiquetas(nav, taller):
        salida += f"al tocar «{texto}»: se activa {activo}\n"
    if not chrome:
        print(f"\n--- taller.html en Firefox\n{salida}", end="")
        return
    nav.telefono(320)
    nav.abrir(taller)
    salida += f"a 320 píxeles: el contenido mide {nav.anchos()[1]}\n"
    nav.pedir("POST", nav.sesion + "/goog/cdp/execute", {"cmd": "Emulation.clearDeviceMetricsOverride", "params": {}})
    mostrar("taller.html en Chrome", salida, "solucion-practica")
    # Con los cinco arreglos de la solución, pasa.
    html, css = taller.read_text("utf-8"), (carpeta / "taller.css").read_text("utf-8")
    html = cambiar(cambiar(html, '<div class="titulo">', '<h1 class="titulo">'), "encuadernación</div>", "encuadernación</h1>")
    html = html.replace('for="correo"', 'for="X"').replace('for="nombre"', 'for="correo"').replace('for="X"', 'for="nombre"')
    html = cambiar(cambiar(html, '<div class="boton">', '<button type="submit" class="boton">'), "Anotarme</div>", "Anotarme</button>")
    css = cambiar(cambiar(css, ":focus {\n  outline: none;\n}\n", ""), "width: 640px", "max-width: 40rem")
    (carpeta / "bien.html").write_text(cambiar(html, "taller.css", "bien.css"), "utf-8")
    (carpeta / "bien.css").write_text(css, "utf-8")
    nav.abrir(carpeta / "bien.html")
    paradas = nav.tabular()
    print("taller corregido:", paradas)
    assert recorrido(paradas) == "nombre, correo, turno, button" and "nada" not in marcas(paradas)
    assert all(d == a for _, d, a in etiquetas(nav, carpeta / "bien.html"))
    nav.telefono(320)
    nav.abrir(carpeta / "bien.html")
    assert nav.anchos()[1] == 320, nav.anchos()
    nav.pedir("POST", nav.sesion + "/goog/cdp/execute", {"cmd": "Emulation.clearDeviceMetricsOverride", "params": {}})


def probar_preguntas(nav, carpeta):
    """Lo que afirman los chequeos y la autoevaluación."""
    pagina = carpeta / "pregunta.html"

    def abrir(cuerpo):
        pagina.write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><title>x</title><body>{cuerpo}', "utf-8")
        nav.abrir(pagina)
    abrir('<label for="tel">A</label> <input id="tel" name="telefono"> <label id="dos" for="tel">B</label> <input id="tel" name="familiar">')
    nav.tocar("#dos")
    assert nav.activo()[0] == "telefono"  # c2-1
    abrir('<label for="mail">Correo</label> <input name="mail">')
    nav.tocar("label")
    assert nav.activo() is None  # final-1
    abrir('<div style="display:flex; flex-direction:row-reverse"><button name="Anterior">Anterior</button><button name="Siguiente">Siguiente</button></div>')
    assert recorrido(nav.tabular()) == "Anterior, Siguiente"  # final-4
    abrir('<div style="background:green">Inscribirme</div><button>B</button>')
    assert recorrido(nav.tabular()) == "button"  # c2-3
    print("preguntas: bien")


def revisar(carpeta, *paginas):
    r = subprocess.run([sys.executable, "-X", "utf8", "revisar.py", *paginas], cwd=carpeta, text=True, encoding="utf-8",
                       timeout=60, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.stdout


print(sys.version)
with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    buenas = {"es": publicados(""), "en": publicados(".en")}
    assert buenas["es"]["estilos.css"] == buenas["en"]["estilos.css"] and buenas["es"]["revisar.py"] == buenas["en"]["revisar.py"]
    sin_textos = [[re.sub(r">[^<]+<", "><", re.sub(r'lang="\w+"', "", b[n])) for n in ("arreglos.html", "nuevo.html")] for b in buenas.values()]
    assert sin_textos[0] == sin_textos[1], "las páginas en inglés tienen otra estructura"
    assert len(buenas["es"]["estilos.css"].splitlines()) <= 80
    assert "NameError: name '____'" in revisar(lab / "inicial", "prueba.html")
    es, en = armar(tmp / "es", buenas["es"]), armar(tmp / "en", buenas["en"])
    for pagina in ("prueba.html", "nuevo.html", "taller.html"):
        mostrar(f"revisar.py {pagina}", revisar(es, pagina), "solucion-practica")
    assert revisar(en, "nuevo.html") == revisar(es, "nuevo.html")
    probar_check(tmp, buenas)

    for nombre in ("chrome", "firefox"):
        try:
            nav = Navegador(nombre)
        except FileNotFoundError:
            print(f"\nNo hay {nombre} con su WebDriver: esta parte no se probó.")
            continue
        print(f"\n=== {nombre} {nav.version}", flush=True)
        try:
            for carpeta, sufijo in ((es, ""), (en, ".en")):
                probar_en(nav, carpeta, sufijo, nombre == "chrome")
            probar_taller(nav, es, nombre == "chrome")
            probar_preguntas(nav, es)
        finally:
            nav.cerrar()

if problemas:
    sys.exit("\n" + "\n".join(problemas))
print("\nLas salidas publicadas coinciden con esta corrida.")
