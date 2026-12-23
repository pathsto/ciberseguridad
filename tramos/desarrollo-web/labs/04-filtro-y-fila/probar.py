"""Mantenimiento: prueba el arreglos.js publicado en la clase con check.sh y con navegadores.

Las salidas que publican los textos de la clase tienen que ser las de esta corrida.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

lab = Path(sys.argv[1])
sys.path.insert(0, str(lab))
sys.dont_write_bytecode = True
from navegador import Navegador  # noqa: E402

clase = lab.parent.parent / "clases" / "04-javascript-en-la-pagina"
inicial = lab / "inicial"
problemas = []


def leer(nombre, sufijo):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def publicado(sufijo):
    return re.search(r"^`arreglos\.js`[^\n]*:\n\n```js\n(.*?)^```$", leer("solucion-practica", sufijo), re.M | re.S)[1]


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}", end="", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def cambiar(texto, *cambios):
    for viejo, nuevo in cambios:
        assert viejo in texto, viejo
        texto = texto.replace(viejo, nuevo, 1)
    return texto


def probar_check(tmp, buena):
    def check(texto, **entorno):
        with tempfile.TemporaryDirectory(dir=tmp) as otra:
            if texto is not None:
                (Path(otra) / "arreglos.js").write_text(texto, "utf-8")
            r = subprocess.run(["sh", str(lab / "check.sh"), otra], text=True, encoding="utf-8", capture_output=True,
                               timeout=120, env={**os.environ, **entorno})
            assert sorted(p.name for p in Path(otra).iterdir()) == ["arreglos.js"][:texto is not None], "tocó la carpeta"
            return r.returncode, r.stdout + r.stderr

    codigo, salida = check(buena)
    mostrar("check.sh con la solución", salida)
    assert codigo == 0 and "FALLA" not in salida and "MIRÁ" not in salida, salida

    codigo, salida = check(buena, NAVEGADOR="/no/existe")
    print("\n--- sin navegador\n" + salida)
    assert codigo == 2 and "Abrí pruebas.html" in salida

    corte = buena[:buena.index("function celda")]
    escucha = 'formulario.addEventListener("submit", function (evento) {\n  evento.preventDefault();\n'
    pone = 'fila.append(celda("sin guardar"), celda(titulo.value), celda(sector.value), celda("Nuevo"));'
    bucle = buena[buena.index("  for (const fila"):buena.index("  aviso.textContent")]
    valen = {
        "evento input": cambiar(buena, ('"change"', '"input"')),
        "sin comparar primero con el vacío": cambiar(buena, ('elegido === "" || fila.dataset.estado === elegido', '!elegido || elegido === fila.dataset.estado')),
        "visibles += 1": cambiar(buena, ("visibles = visibles + 1", "visibles += 1")),
        "getAttribute": cambiar(buena, ("fila.dataset.estado === elegido", 'fila.getAttribute("data-estado") === elegido')),
        "display en lugar de hidden": cambiar(buena, ("fila.hidden = !coincide", 'fila.style.display = coincide ? "" : "none"')),
        "forEach y función flecha": cambiar(buena, (bucle, '''  document.querySelectorAll("#filas tr").forEach((fila) => {
    const coincide = ["", fila.dataset.estado].includes(elegido);
    fila.hidden = !coincide;
    visibles += coincide ? 1 : 0;
  });
''')),
        "insertRow e insertCell": corte + '''formulario.addEventListener("submit", (e) => {
  e.preventDefault();
  const fila = filas.insertRow(0);
  fila.setAttribute("data-estado", "nuevo");
  for (const texto of ["Sin guardar", formulario.elements.titulo.value, formulario.elements.sector.value, "Nuevo"]) {
    fila.insertCell().append(texto);
  }
  formulario.elements.titulo.value = "";
  filtrar();
});
''',
        "createTextNode": cambiar(buena, ("td.textContent = texto;", "td.appendChild(document.createTextNode(texto));")),
        "innerText": cambiar(buena, ("td.textContent = texto;", "td.innerText = texto;")),
        "FormData": cambiar(buena, ("celda(titulo.value)", 'celda(new FormData(formulario).get("titulo"))')),
        "vuelve a mostrar todos": cambiar(buena, ("  titulo.focus();\n", '  titulo.focus();\n  filtro.value = "";\n')),
        "número como encabezado de fila": cambiar(buena, (pone, '''const numero = document.createElement("th");
  numero.scope = "row";
  numero.textContent = "sin guardar";
  fila.append(numero, celda(titulo.value), celda(sector.value), celda("Nuevo"));''')),
        "clic en el botón, con sus controles": cambiar(buena, (escucha, '''formulario.querySelector("button").addEventListener("click", function (evento) {
  evento.preventDefault();
  if (!formulario.reportValidity()) {
    return;
  }
''')),
        "preventDefault al final": cambiar(buena, ("  evento.preventDefault();\n", ""), ("  filtrar();\n});", "  filtrar();\n  evento.preventDefault();\n});")),
        "nombres que usa pruebas.js": buena + "\nconst cargar = 1;\nlet elegir = 2;\nconst informar = 3;\n",
    }
    with ThreadPoolExecutor(4) as varios:  # cada prueba abre su propio navegador
        for motivo, (codigo, salida) in zip(valen, varios.map(check, valen.values())):
            print("check.sh acepta:", motivo)
            if codigo != 0 or "FALLA" in salida:
                problemas.append(f"check.sh no aceptó «{motivo}»:\n{salida}")
    codigo, salida = check(cambiar(buena, (pone, '''fila.innerHTML = "<td>sin guardar</td><td></td><td></td><td>Nuevo</td>";
  fila.cells[1].textContent = titulo.value;
  fila.cells[2].textContent = sector.value;''')))
    assert codigo == 0 and "MIRÁ" in salida, salida
    print("check.sh acepta y avisa: innerHTML con texto fijo y textContent para el título")

    rechaza = {
        "sin arreglos.js": (None, "no encontré"),
        "sin completar": ((inicial / "arreglos.js").read_text("utf-8"), "hueco"),
        "solo el filtro": (corte, "la página no se va"),
        "sin el caso de todos": (cambiar(buena, ('elegido === "" || ', "")), "Todos: 3 a la vista"),
        "esconde al revés": (cambiar(buena, ("!coincide", "coincide")), "En curso: 2 a la vista"),
        "no cuenta": (cambiar(buena, ("visibles = visibles + 1", "visibles")), "el aviso dice «Se ven 3 de 3.»"),
        "evento mal escrito": (cambiar(buena, ('"change"', '"cambio"')), "En curso: 2 a la vista"),
        "filtrar con paréntesis": (cambiar(buena, ('"change", filtrar)', '"change", filtrar())')), "En curso: 2 a la vista"),
        "sin preventDefault": (cambiar(buena, ("  evento.preventDefault();\n", "")), "la página no se va"),
        "innerHTML con el título": (cambiar(buena, ("td.textContent = texto", "td.innerHTML = texto")), "<b>gotera</b>"),
        "borra los signos": (cambiar(buena, ("celda(titulo.value)", 'celda(titulo.value.replace(/[<>]/g, ""))')), "<b>gotera</b>"),
        "la pone al final": (cambiar(buena, ("filas.prepend", "filas.append")), "la fila de arriba es la nueva"),
        "no vuelve a filtrar": (cambiar(buena, ("  filtrar();\n});", "});")), "Todos, con la fila nueva"),
        "sin data-estado": (cambiar(buena, ('  fila.dataset.estado = "nuevo";\n', "")), "Nuevos, con la fila nueva"),
        "estado con mayúscula": (cambiar(buena, ('fila.dataset.estado = "nuevo"', 'fila.dataset.estado = "Nuevo"')), "Nuevos, con la fila nueva"),
        "tres celdas": (cambiar(buena, ('celda("sin guardar"), ', "")), "tiene 4 celdas"),
        "número inventado": (cambiar(buena, ('celda("sin guardar")', 'celda("4")')), "sin guardar"),
        "no vacía el campo": (cambiar(buena, ("  formulario.reset();\n", "")), "queda vacío"),
        "clic sin control del vacío": (cambiar(buena, (escucha, 'formulario.querySelector("button").addEventListener("click", function (evento) {\n  evento.preventDefault();\n')), "título vacío"),
        "agrega dos veces": (buena + "\n" + buena[buena.index("formulario.addEventListener"):], "4 filas"),
        "error de sintaxis": (cambiar(buena, ("  return td;\n}", "  return td;\n")), "sin errores"),
        "error al agregar": (cambiar(buena, ("titulo.focus()", "titulo.enfocar()")), "mientras se usaba"),
    }
    with ThreadPoolExecutor(4) as varios:
        for (motivo, (_, esperado)), (codigo, salida) in zip(rechaza.items(), varios.map(check, [t for t, _ in rechaza.values()])):
            renglon = next((x for x in salida.splitlines() if x.startswith("FALLA") and esperado in x), None)
            print("check.sh rechaza:", motivo, "|", renglon)
            if codigo != 1 or not renglon:
                problemas.append(f"check.sh no rechazó «{motivo}» como se esperaba:\n{salida}")


ESTADO = """const filas = [...document.querySelectorAll('#filas tr')];
return [filas.filter((f) => !f.hidden).length, filas.length, document.querySelector('#aviso').textContent,
        document.querySelector('#filtro').value];"""
CELDA = """const c = document.querySelector('#filas tr').cells[1];
const b = c.querySelector('b');
return [c.innerText, b && getComputedStyle(b).fontWeight >= 600, c.innerHTML];"""


def cargar(nav, titulo):
    nav.escribir("#titulo", titulo)
    nav.tocar("#carga button")


def probar_pagina(nav, carpeta, buena, chrome):
    lista = carpeta / "arreglos.html"

    def con(texto):
        (carpeta / "arreglos.js").write_text(texto, "utf-8")
        nav.abrir(lista)

    def correr(programa, *valores):
        return nav.correr(programa, *valores)

    con(buena)
    salida = f"recién abierta: {correr(ESTADO)[2]}\n"
    for valor, nombre in (("en_curso", "En curso"), ("cerrado", "Cerrados"), ("nuevo", "Nuevos"), ("", "Todos")):
        nav.elegir("#filtro", valor)
        ve, _, aviso, _ = correr(ESTADO)
        salida += f"{nombre}: {ve} a la vista. {aviso}\n"
    cargar(nav, "Timbre roto")
    ve, _, aviso, _ = correr(ESTADO)
    salida += f"después de agregar: {ve} a la vista. {aviso}\n"
    print("foco después de agregar:", correr("return document.activeElement.id"))
    nav.recargar()
    ve, _, aviso, _ = correr(ESTADO)
    salida += f"después de recargar: {ve} a la vista. {aviso}\n"
    cargar(nav, "Timbre roto")
    assert correr(ESTADO)[1] == 4
    nav.tocar('a[href="nuevo.html"]')
    nav.tocar('a[href="arreglos.html"]')
    ve, _, aviso, _ = correr(ESTADO)
    salida += f"después de ir al formulario y volver por el enlace: {ve} a la vista. {aviso}\n"
    if chrome:
        mostrar("la página en Chrome", salida)
        dijo = nav.consola()
        assert not dijo, dijo
    else:
        print("\n--- la página en Firefox\n" + salida)
        assert f"```text\n{salida}```" in leer("solucion-practica", ""), "Firefox dio distinto"

    # Lo que cada navegador recuerda al recargar y al usar Atrás: se informa, no se exige.
    nav.elegir("#filtro", "cerrado")
    nav.recargar()
    ve, _, aviso, valor = correr(ESTADO)
    print("al recargar con «Cerrados» elegido:", ve, aviso, repr(valor))
    assert (ve, valor) in ((1, "cerrado"), (3, "")), "lo que se ve no coincide con lo elegido"
    nav.elegir("#filtro", "")
    cargar(nav, "Timbre roto")
    nav.tocar('a[href="nuevo.html"]')
    nav.atras()
    print("con Atrás:", correr(ESTADO))

    salida = ""
    for modo, texto in (("textContent", buena), ("innerHTML", cambiar(buena, ("td.textContent = texto", "td.innerHTML = texto")))):
        for titulo in ("<b>gotera</b>", "Canilla <la del patio>"):
            con(texto)
            cargar(nav, titulo)
            ve, negrita, adentro = correr(CELDA)
            salida += f"{modo}, {titulo}: se ve {ve.strip()}{' en negrita' if negrita else ''}\n"
            print("adentro de la celda:", adentro)
    if chrome:
        mostrar("los títulos con signos", salida)
    else:
        print("\n--- los títulos con signos en Firefox\n" + salida)
        assert f"```text\n{salida}```" in leer("solucion-practica", ""), "Firefox dio distinto"

    # Sin preventDefault el navegador sale a /arreglos. Con la fila agregada antes, igual se pierde.
    con(cambiar(buena, ("  evento.preventDefault();\n", "")))
    antes = nav.direccion()
    try:
        cargar(nav, "Timbre roto")
        nav.direccion()
    except RuntimeError as error:
        print("al enviar:", str(error).splitlines()[0])
    if chrome:
        for _ in range(100):
            if nav.direccion() != antes:
                break
        assert nav.direccion().endswith("/arreglos"), nav.direccion()
        nav.consola()

    # Un nombre de evento mal escrito no da error: la consola queda vacía y el filtro no anda.
    con(cambiar(buena, ('"change"', '"cambio"')))
    nav.elegir("#filtro", "cerrado")
    assert correr(ESTADO)[0] == 3
    assert not chrome or not nav.consola()
    # Sin completar, y sin el defer.
    con((inicial / "arreglos.js").read_text("utf-8"))
    if chrome:
        print("sin completar:", nav.consola())
    con(buena)
    (carpeta / "sindefer.html").write_text(cambiar(lista.read_text("utf-8"), (" defer", "")), "utf-8")
    nav.abrir(carpeta / "sindefer.html")
    if chrome:
        dijo = nav.consola()
        print("sin defer:", dijo)
        assert any("null" in x for x in dijo)
    assert correr(ESTADO)[2] == ""


def probar_comparar(nav, carpeta, chrome):
    """El programa y sus cuatro versiones con un cambio."""
    base = (inicial / "comparar.js").read_text("utf-8")
    versiones = (("original", base),
                 ("cambio 1", cambiar(base, ("  return total;", "      return total;"))),
                 ("cambio 2", cambiar(base, ("estado of", "estado in"))),
                 ("cambio 3", cambiar(base, ("let total = 0;", 'let total = "0";'))),
                 ("cambio 4", cambiar(base, ("estado === buscado", "estado = buscado"))))
    salida = ""
    for nombre, texto in versiones:
        if chrome:
            (carpeta / "comparar.js").write_text(texto, "utf-8")
            nav.abrir(carpeta / "comparar.html")
            dijo = [re.sub(r"^\S+ \d+:\d+ ", "", x).strip('"') for x in nav.consola()]
        else:
            dijo = nav.correr("const s = []; const falsa = {log: (x) => s.push(x)};"
                              "try { new Function('console', arguments[0])(falsa); } catch (e) { s.push(e.name + ': ' + e.message); } return s;", texto)
        assert len(dijo) == 1, dijo
        salida += f"{nombre}: {dijo[0]}\n"
    if chrome:
        mostrar("comparar.js en Chrome", salida)
    else:
        print("\n--- comparar.js en Firefox\n" + salida)


def probar_preguntas(nav, carpeta):
    """Lo que afirman las lecturas, los chequeos, el error plantado y la autoevaluación."""
    pagina = carpeta / "pregunta.html"

    def dar(cuerpo, programa):
        pagina.write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><title>x</title><body>{cuerpo}', "utf-8")
        nav.abrir(pagina)
        return nav.correr(programa)
    pone = "const p = document.querySelector('p'); p.innerHTML = {}; return p.innerText.trim();"
    casos = {
        "campo + 1": ('<input value="2">', "return document.querySelector('input').value + 1", "21"),
        "dataset con número": ('<p data-fila="3">x</p>', "return document.querySelector('p').dataset.fila === 3", False),
        "dataset con texto": ('<p data-fila="3">x</p>', "return document.querySelector('p').dataset.fila === '3'", True),
        "tag que no existe": ("<p></p>", pone.format("'Estante <el de arriba>'"), "Estante"),
        "menor y un espacio": ("<p></p>", pone.format("'2 < 3'"), "2 < 3"),
        "sin signos da igual": ("<p></p>", pone.format("'gotera'"), "gotera"),
        "textContent no saca nada": ("<p></p>", "const p = document.querySelector('p'); p.textContent = '<b>gotera</b>'; return [p.textContent, p.childNodes.length, p.children.length]", ["<b>gotera</b>", 1, 0]),
        "textContent borra las celdas": ("<table><tr><td>Ana</td><td>Hola</td></tr></table>", "const f = document.querySelector('tr'); f.textContent = f.textContent + ' (leído)'; return [f.cells.length, f.textContent]", [0, "AnaHola (leído)"]),
        "con paréntesis no escucha": ("<button>x</button>", "let n = 0; const suma = () => { n += 1; }; const b = document.querySelector('button'); b.addEventListener('click', suma()); const antes = n; b.click(); return [antes, n]", [1, 1]),
        "sin paréntesis escucha": ("<button>x</button>", "let n = 0; const suma = () => { n += 1; }; const b = document.querySelector('button'); b.addEventListener('click', suma); const antes = n; b.click(); return [antes, n]", [0, 1]),
        "escondida y presente": ("<ul><li hidden>555 0100</li></ul>", "const l = document.querySelector('li'); return [l.getClientRects().length, l.textContent]", [0, "555 0100"]),
        "quitar es solo acá": ("<ul><li>Ana</li></ul>", "document.querySelector('li').remove(); return document.querySelectorAll('li').length", 0),
        "un texto más otro": ("<p></p>", "return ['3' + 1, 'Hay ' + 2]", ["31", "Hay 2"]),
    }
    for motivo, (cuerpo, programa, esperado) in casos.items():
        dio = dar(cuerpo, programa)
        assert dio == esperado, (motivo, dio)
    nav.abrir(pagina)
    assert nav.correr("return document.querySelectorAll('p').length") == 1  # el archivo no cambió
    print("preguntas: bien")


print(sys.version)
buena = publicado("")
assert buena == publicado(".en"), "arreglos.js no es el mismo en las dos ediciones"
assert buena.startswith((inicial / "arreglos.js").read_text("utf-8").split("// 3.")[0]), "la solución no parte de arreglos.js"
con_pruebas = (inicial / "pruebas.html").read_text("utf-8")
assert con_pruebas.replace('    <script defer src="pruebas.js"></script>\n', "") == (inicial / "arreglos.html").read_text("utf-8")

with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    r = subprocess.run([sys.executable, str(inicial / "comparar.py")], text=True, capture_output=True, timeout=60)
    mostrar("comparar.py", r.stdout + r.stderr)
    probar_check(tmp, buena)
    for nombre in ("chrome", "firefox"):
        try:
            nav = Navegador(nombre)
        except FileNotFoundError:
            print(f"\nNo hay {nombre} con su WebDriver: esta parte no se probó.")
            continue
        print(f"\n=== {nombre} {nav.version}", flush=True)
        carpeta = tmp / nombre
        shutil.copytree(inicial, carpeta)
        try:
            probar_comparar(nav, carpeta, nombre == "chrome")
            probar_pagina(nav, carpeta, buena, nombre == "chrome")
            probar_preguntas(nav, carpeta)
        finally:
            nav.cerrar()

if problemas:
    sys.exit("\n" + "\n".join(problemas))
print("\nLas salidas publicadas coinciden con esta corrida.")
