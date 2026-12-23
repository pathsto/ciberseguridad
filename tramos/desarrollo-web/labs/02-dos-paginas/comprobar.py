"""Revisa lo que se puede contar en arreglos.html, nuevo.html, estilos.css y revisar.py.

No abre un navegador: no sabe si una página se entiende, se usa con el teclado o entra en 320 píxeles.
"""
import importlib.util
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
VACIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
CONTROLES = {"input", "select", "textarea"}
ETIQUETABLES = CONTROLES | {"button", "meter", "output", "progress"}
SIN_ETIQUETA = {"hidden", "submit", "reset", "button", "image"}
TITULOS = {"h1", "h2", "h3", "h4", "h5", "h6"}
fallas = 0


def informar(bien, texto, ayuda=""):
    global fallas
    fallas += not bien
    print("bien " if bien else "FALLA", texto + ("" if bien or not ayuda else f" [{ayuda}]"), flush=True)


class Nodo:
    def __init__(self, nombre, atributos, padre):
        self.nombre, self.atributos, self.padre = nombre, atributos, padre
        self.textos, self.hijos, self.cerrado = [], [], False

    def dato(self, nombre):
        return (self.atributos.get(nombre) or "").strip()

    def texto(self):
        partes = [x if isinstance(x, str) else x.texto() for x in self.textos]
        return " ".join(" ".join(partes).split())

    def todos(self):
        for hijo in self.hijos:
            yield hijo
            yield from hijo.todos()


class Pagina(HTMLParser):
    """Arma un árbol simple. No es un validador de HTML."""

    def __init__(self, texto):
        super().__init__()
        self.raiz = self.actual = Nodo("", {}, None)
        self.doctype = False
        self.feed(texto)
        self.close()

    def handle_decl(self, declaracion):
        self.doctype = self.doctype or declaracion.lower().split()[:2] == ["doctype", "html"]

    def subir(self, nombres, freno):
        """Cierra el elemento abierto más cercano de esa lista, sin salir del freno."""
        nodo = self.actual
        while nodo.padre and nodo.nombre not in freno:
            if nodo.nombre in nombres:
                self.actual = nodo.padre
                return
            nodo = nodo.padre

    def handle_starttag(self, nombre, atributos):
        # HTML permite no escribir algunos cierres: el siguiente elemento los cierra.
        if nombre in ("td", "th"):
            self.subir({"td", "th"}, {"table", "tr"})
        elif nombre == "tr":
            self.subir({"tr"}, {"table"})
        elif nombre in ("thead", "tbody", "tfoot"):
            self.subir({"thead", "tbody", "tfoot"}, {"table"})
        elif nombre == "option":
            self.subir({"option"}, {"select", "datalist"})
        datos = {}
        for clave, valor in atributos:
            datos.setdefault(clave, valor)  # si un atributo se repite, vale el primero
        nodo = Nodo(nombre, datos, self.actual)
        self.actual.hijos.append(nodo)
        self.actual.textos.append(nodo)
        if nombre in VACIOS:
            nodo.cerrado = True
        else:
            self.actual = nodo

    def handle_startendtag(self, nombre, atributos):
        self.handle_starttag(nombre, atributos)  # en HTML la barra final no cierra nada

    def handle_endtag(self, nombre):
        nodo = self.actual
        while nodo.padre and nodo.nombre != nombre:
            nodo = nodo.padre
        if nodo.padre:
            nodo.cerrado = True
            self.actual = nodo.padre

    def handle_data(self, texto):
        if self.actual.nombre not in ("script", "style"):
            self.actual.textos.append(texto)

    def hallar(self, *nombres):
        return [n for n in self.raiz.todos() if n.nombre in nombres]


def archivo_de(direccion):
    """nuevo.html, ./nuevo.html y nuevo.html#titulo son el mismo archivo."""
    return re.sub(r"^(\./)+", "", re.split(r"[?#]", direccion)[0])


def etiqueta_de(pagina, campo):
    """La etiqueta unida al campo, con for o porque lo envuelve, que tenga texto."""
    for etiqueta in pagina.hallar("label"):
        if not etiqueta.texto():
            continue
        if "for" in etiqueta.atributos:
            destino = next((n for n in pagina.raiz.todos() if etiqueta.dato("for")
                            and n.atributos.get("id") == etiqueta.atributos["for"]), None)
        else:
            destino = next((n for n in etiqueta.todos() if n.nombre in ETIQUETABLES
                            and n.dato("type").lower() != "hidden"), None)
        if destino is campo:
            return etiqueta
    return None


def revisar_comun(nombre, pagina, carpeta):
    informar(pagina.doctype, f"{nombre}: empieza con <!doctype html>")
    html = pagina.hallar("html")
    informar(bool(html and html[0].dato("lang")), f"{nombre}: dice en qué idioma está", "falta lang en <html>")
    juego = any(m.dato("charset").lower() == "utf-8" or "charset=utf-8" in m.dato("content").lower().replace(" ", "")
                for m in pagina.hallar("meta"))
    informar(juego, f"{nombre}: declara charset utf-8")
    vista = any(m.dato("name").lower() == "viewport" and "width=device-width" in m.dato("content").lower().replace(" ", "")
                for m in pagina.hallar("meta"))
    informar(vista, f"{nombre}: tiene el meta viewport con width=device-width")
    informar(any(t.texto() for t in pagina.hallar("title")), f"{nombre}: tiene un <title> con texto")

    hojas = [archivo_de(e.dato("href")) for e in pagina.hallar("link") if "stylesheet" in e.dato("rel").lower().split()]
    informar(any(h and (carpeta / h).is_file() for h in hojas), f"{nombre}: enlaza una hoja de estilos que existe",
             "si la dejaste comentada para probar, sacale el comentario")
    sueltos = [n.nombre for n in pagina.raiz.todos() if "style" in n.atributos or n.nombre in ("style", "font", "center")]
    informar(not sueltos, f"{nombre}: el aspecto está solo en la hoja de estilos", "mirá " + ", ".join(sueltos))

    informar(len(pagina.hallar("main")) == 1, f"{nombre}: tiene un solo <main>")
    titulos = pagina.hallar(*TITULOS)
    niveles = [int(t.nombre[1]) for t in titulos]
    informar(niveles.count(1) == 1 and all(t.texto() for t in titulos), f"{nombre}: tiene un solo <h1>, y ningún encabezado vacío")
    informar(all(b - a <= 1 for a, b in zip([0] + niveles, niveles)), f"{nombre}: los encabezados no saltean niveles",
             "niveles: " + " ".join(map(str, niveles)))
    ids = [n.atributos["id"] for n in pagina.raiz.todos() if n.atributos.get("id")]
    repetidos = sorted({i for i in ids if ids.count(i) > 1})
    informar(not repetidos, f"{nombre}: ningún id repetido", ", ".join(repetidos))
    abiertos = [n.nombre for n in pagina.hallar("label", "button", "a", "table", "form", "select", "textarea", "title",
                                                "caption", *TITULOS) if not n.cerrado]
    informar(not abiertos, f"{nombre}: no quedó abierto ningún elemento de los que hay que cerrar", ", ".join(abiertos))


def revisar_lista(pagina):
    nombre = "arreglos.html"
    tablas = pagina.hallar("table")
    informar(len(tablas) == 1, f"{nombre}: tiene una tabla")
    if len(tablas) == 1:
        tabla = tablas[0]
        informar(any(n.nombre == "caption" and n.texto() for n in tabla.todos()), f"{nombre}: la tabla tiene un <caption> con texto")
        filas = [[n for n in fila.hijos if n.nombre in ("td", "th")] for fila in tabla.todos() if fila.nombre == "tr"]
        cabeza, cuerpo = (filas[0], filas[1:]) if filas else ([], [])
        informar(bool(cabeza) and all(c.nombre == "th" and c.texto() for c in cabeza),
                 f"{nombre}: la primera fila son encabezados <th> con texto")
        informar(len(cabeza) >= 4, f"{nombre}: hay al menos cuatro columnas", f"hay {len(cabeza)}")
        informar(len(cuerpo) >= 4, f"{nombre}: hay al menos cuatro arreglos", f"hay {len(cuerpo)}")
        if not any(c.dato("colspan") or c.dato("rowspan") for fila in filas for c in fila):
            informar(all(len(fila) == len(cabeza) for fila in cuerpo),
                     f"{nombre}: cada fila tiene tantas celdas como encabezados")
    informar(any(archivo_de(a.dato("href")) == "nuevo.html" and a.texto() for a in pagina.hallar("a")),
             f"{nombre}: tiene un enlace con texto a nuevo.html")


def revisar_formulario(pagina):
    nombre = "nuevo.html"
    formularios = pagina.hallar("form")
    informar(any(f.dato("method").lower() == "post" and f.dato("action") == "/arreglos" for f in formularios),
             f'{nombre}: el formulario tiene method="post" y action="/arreglos"')
    dentro = [n for f in formularios for n in f.todos()]
    campos = [n for n in dentro if n.nombre in CONTROLES and n.dato("type").lower() not in SIN_ETIQUETA]
    nombres = {c.dato("name") for c in campos}
    informar({"titulo", "sector", "detalle"} <= nombres, f"{nombre}: tiene los campos titulo, sector y detalle",
             "falta el name " + ", ".join(sorted({"titulo", "sector", "detalle"} - nombres)))
    faltan = [c.dato("name") or c.nombre for c in campos if etiqueta_de(pagina, c) is None]
    informar(bool(campos) and not faltan, f"{nombre}: cada campo tiene su <label>, con texto", ", ".join(faltan))
    informar(all(c.dato("name") for c in campos), f"{nombre}: cada campo tiene name")

    def envia(n):
        if n.nombre == "button":
            return n.dato("type").lower() not in ("button", "reset") and bool(n.texto())
        return n.nombre == "input" and n.dato("type").lower() == "submit"
    informar(any(envia(n) for n in dentro), f"{nombre}: tiene un botón que envía el formulario")
    informar(any(archivo_de(a.dato("href")) == "arreglos.html" and a.texto() for a in pagina.hallar("a")),
             f"{nombre}: tiene un enlace con texto a arreglos.html")


def revisar_funcion(carpeta):
    ruta = carpeta / "revisar.py"
    casos = [
        ([{"name": "a", "id": "uno"}, {"name": "b", "id": "dos"}], ["dos", "uno"], []),
        ([{"name": "a", "id": "uno"}, {"name": "b", "id": None}, {"name": "c", "id": "tres"}], ["uno"], ["b", "c"]),
        ([{"name": "z", "id": "nombre"}], ["z"], ["z"]),
        ([], ["uno"], []),
    ]
    motivo = ""
    try:
        spec = importlib.util.spec_from_file_location("revisar_propio", ruta)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        for campos, destinos, esperado in casos:
            dio = modulo.campos_sin_etiqueta([dict(c) for c in campos], list(destinos))
            if dio is None or isinstance(dio, str) or list(dio) != esperado:
                motivo = f"con campos={campos} y destinos={destinos} tenía que dar {esperado} y dio {dio!r}"
                break
    except Exception as error:
        motivo = f"{type(error).__name__}: {error}"
    informar(not motivo, "revisar.py: campos_sin_etiqueta contesta bien en cuatro casos", motivo)


def main(carpeta):
    paginas = {}
    for nombre in ("arreglos.html", "nuevo.html"):
        try:
            paginas[nombre] = Pagina((carpeta / nombre).read_text("utf-8-sig"))
        except FileNotFoundError:
            informar(False, f"no encontré {nombre} en {carpeta}")
        except UnicodeDecodeError:
            informar(False, f"{nombre} no está guardado en UTF-8")
    for nombre, pagina in paginas.items():
        revisar_comun(nombre, pagina, carpeta)
        (revisar_lista if nombre == "arreglos.html" else revisar_formulario)(pagina)
    if len(paginas) == 2:
        titulos = [" ".join(t.texto() for t in p.hallar("title")) for p in paginas.values()]
        informar(titulos[0] != titulos[1], "cada página tiene su propio <title>")

    hoja = carpeta / "estilos.css"
    css = re.sub(r"/\*.*?\*/", "", hoja.read_text("utf-8-sig"), flags=re.S) if hoja.is_file() else ""
    informar("{" in css, "estilos.css existe y tiene al menos una regla")
    informar("@media" in css, "estilos.css tiene una consulta de medios")
    revisar_funcion(carpeta)
    if re.search(r"outline(-style|-width)?\s*:\s*(none|0)(?![\w.])", css):
        print("MIRÁ  estilos.css saca un outline: comprobá con Tab que igual se vea dónde está el foco")

    print()
    if fallas:
        sys.exit(f"{fallas} para corregir.")
    print("Lo que se puede contar está bien. Las cuatro pruebas a mano son tuyas.")


main(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
