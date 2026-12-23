"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import html as entidades
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

INICIAL = Path(__file__).resolve().parent / "inicial"
COMUNES = [
    'Cambiar <b>vidrio</b> & marco',
    "D'Ávila de la Fuente",
    'Consola de 7" con "\\n" en la pantalla',
    "Precio < 5000 y > 100 🔋",
    "a &lt; b",
]
FOTOS_BUENAS = ["https://fotos.example/1.jpg?lado=a&n=2", "http://fotos.example/2.jpg"]
FOTOS_MALAS = [
    "javascript:void(document.title = 'cambiado')",
    "JavaScript:void(0)",
    " javascript:void(0)",
    "java\tscript:void(0)",
    "\x01javascript:void(0)",
    "data:text/html,hola",
    "vbscript:hola",
]
# Convierten un texto en HTML, o no lo muestran tal como se escribió.
DE_RIESGO = ("innerHTML", "outerHTML", "insertAdjacentHTML", "setHTML", "setHTMLUnsafe",
             "createContextualFragment", "parseFromString", "srcdoc", "document.write",
             "document.writeln")


# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---

def cargar_modulo(nombre):
    """Los archivos originales de la clase: los de la carpeta pueden tener cambios."""
    definicion = importlib.util.spec_from_file_location(nombre, INICIAL / f"{nombre}.py")
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def forma(pagina):
    """Etiquetas y nombres de atributos: lo que un texto no tiene que poder cambiar."""
    return [(e["etiqueta"], sorted(e["atributos"])) for e in pagina.elementos]


def esquema(direccion):
    """El esquema como lo lee un navegador: sin espacios ni controles adelante, y sin tabulaciones."""
    limpia = re.sub(r"[\t\n\r]", "", direccion or "").lstrip("".join(map(chr, range(33))))
    hallado = re.match(r"([A-Za-z][A-Za-z0-9+.\-]*):", limpia)
    return hallado[1].lower() if hallado else ""


def leer_datos(pagina):
    """El objeto REPARACION, escrito como JSON o como objeto de JavaScript con datos simples."""
    for script in pagina.buscar("script"):
        hallado = re.search(r"REPARACION\s*=\s*", script["texto"])
        if not hallado:
            continue
        resto = script["texto"][hallado.end():]
        # Nombres sin comillas y una coma al final valen en JavaScript y no en JSON.
        como_json = re.sub(r'("(?:\\.|[^"\\])*")|([A-Za-z_]\w*)(?=\s*:)|,(?=\s*})',
                           lambda m: m[1] or (f'"{m[2]}"' if m[2] else ""), resto)
        try:
            datos = json.JSONDecoder().raw_decode(como_json)[0]
        except ValueError:
            return None
        return datos if isinstance(datos, dict) else None  # un texto ya armado no es el objeto
    return None


def sin_notas(texto):
    texto = re.sub(r"/\*.*?\*/|<!--.*?-->|\{#.*?#\}", "", texto, flags=re.S)
    return re.sub(r"(?m)(^|\s)//.*$", "", texto)


def revisar_aplicacion():
    apoyo = cargar_modulo("apoyo")
    variantes = cargar_modulo("variantes").VARIANTES
    textos = list(variantes.values()) + COMUNES
    renglones = []

    def anotar(bien, texto, detalle=""):
        renglones.append([bool(bien), texto, "" if bien else detalle])

    def con_taller(hacer):
        taller = apoyo.Taller()
        taller.app.config["TESTING"] = False
        try:
            return hacer(taller, taller.cliente("carla"))
        finally:
            taller.cerrar()

    def ver(**campos):
        def hacer(taller, carla):
            respuesta = carla.get(f"/reparaciones/{taller.cargar(**campos)}")
            return respuesta.status_code, apoyo.Pagina(respuesta.text)
        return con_taller(hacer)

    codigo, comun = ver()
    anotar(codigo == 200, "la página de una reparación común se ve", f"respuesta {codigo}")
    if codigo != 200:
        return renglones

    def recorrer(campo, que, leer):
        malos = []
        for texto in textos:
            codigo, pagina = ver(**{campo: texto})
            if codigo != 200 or forma(pagina) != forma(comun) or leer(pagina) != texto:
                malos.append(texto)
        anotar(not malos, que, f"no con {malos}")

    recorrer("titulo", "título: se ve igual que como se escribió y no agrega elementos",
             lambda p: "".join(e["texto"] for e in p.buscar("h1")[:1]).strip())
    recorrer("apellido", "apellido: queda entero en su atributo y no agrega otros",
             lambda p: next((e["atributos"].get("value") for e in p.buscar("input", name="apellido")), None))
    recorrer("equipo", "equipo: llega igual a JavaScript y no cierra el script",
             lambda p: (leer_datos(p) or {}).get("equipo"))

    def numero_bien(taller, carla):
        numero = taller.cargar()
        datos = leer_datos(apoyo.Pagina(carla.get(f"/reparaciones/{numero}").text)) or {}
        return datos.get("numero") in (numero, str(numero))
    anotar(con_taller(numero_bien), "equipo: REPARACION sigue trayendo el número",
           "falta «numero», o los datos quedaron con otra forma")

    malas = []
    for foto in FOTOS_MALAS:
        codigo, pagina = ver(foto=foto)
        destinos = [e["atributos"].get(a) for e in pagina.elementos
                    for a in ("href", "src", "action", "formaction")]
        if codigo != 200 or any(esquema(d) not in ("", "http", "https") for d in destinos):
            malas.append(foto)
    anotar(not malas, "foto: solo se enlaza http y https", f"no con {malas}")
    malas = []
    for foto in FOTOS_BUENAS:
        codigo, pagina = ver(foto=foto)
        if codigo != 200 or not pagina.buscar("a", href=foto):
            malas.append(foto)
    anotar(not malas, "foto: una dirección común sigue siendo un enlace", f"no con {malas}")
    normal, rara = ver(foto="https://fotos.example/a")[1], ver(foto='https://fotos.example/" onfocus="a')[1]
    anotar(forma(normal) == forma(rara) or forma(rara) == forma(comun),
           "foto: una dirección con comillas no agrega atributos", "la página cambió de forma")

    def comentarios(taller, carla):
        malos = []
        for texto in textos:
            numero = taller.cargar(comentario=texto)
            respuesta = carla.get(f"/reparaciones/{numero}/comentarios")
            if respuesta.mimetype != "application/json" or respuesta.get_json()[0]["texto"] != texto:
                malos.append(texto)
        return malos
    malos = con_taller(comentarios)
    anotar(not malos, "comentario: el servidor lo manda como dato y sin cambiarlo", f"no con {malos}")

    archivos = sorted(Path("taller").rglob("*.js")) + sorted(Path("taller").rglob("*.html"))
    fuente = "\n".join(sin_notas(a.read_text(encoding="utf-8")) for a in archivos)
    # Vaciar un elemento no lleva ningún texto ajeno.
    fuente = re.sub(r"innerHTML\s*=\s*(\"\"|''|``)", "", fuente)
    hallados = [f for f in DE_RIESGO if re.search(rf"(?<!\w){re.escape(f)}(?!\w)", fuente)]
    anotar(not hallados, "comentario: ningún script lo pega como HTML (leído, no ejecutado)",
           f"encontré {hallados}")
    anotar(re.search(r"\btexto\b", "\n".join(sin_notas(a.read_text(encoding="utf-8")) for a in archivos
                                              if a.suffix == ".js")),
           "comentario: un script lo sigue mostrando (leído, no ejecutado)", "ningún .js nombra «texto»")

    def resumen(titulo, comentario):
        def hacer(taller, carla):
            taller.cargar(titulo=titulo, comentario=comentario)
            respuesta = carla.get("/resumen")
            return respuesta.status_code, apoyo.Pagina(respuesta.text)
        return con_taller(hacer)
    base = forma(resumen("Uno", "dos")[1])
    malos = []
    for texto in textos:
        for par in ((texto, "dos"), ("Uno", texto)):
            codigo, pagina = resumen(*par)
            visto = pagina.buscar("body")[0]["texto"] if codigo == 200 else ""
            if forma(pagina) != base or not all(p in visto for p in par):
                malos.append(par)
    anotar(not malos, "resumen: lo que repite el agente se ve como texto", f"no con {malos}")
    visto = resumen("Uno", "dos")[1].buscar("body")[0]["texto"]
    anotar("<br>" not in visto, "resumen: no quedan etiquetas a la vista", "se lee «<br>» en la página")

    def guardado(taller, _):
        titulo = COMUNES[0]
        ana = taller.cliente("ana")
        codigo = ana.post("/reparaciones", data={"tipo": "revision", "titulo": titulo, "equipo": "Tableta",
                                                 "apellido": "D'Ávila", "foto": FOTOS_BUENAS[0]}).status_code
        return codigo in (302, 303) and titulo in [e["texto"] for e in
                                                   apoyo.Pagina(taller.cliente("carla").get("/").text).buscar("a")]
    anotar(con_taller(guardado), "cargar una reparación guarda el título como se escribió",
           "la reparación no entró, o su título cambió")
    return renglones


def fila_de(app, ruta):
    from taller.base import conectar
    hallado = re.fullmatch(r"/reparaciones/(\d+)", ruta)
    con = conectar(app.config["BASE"])
    try:
        if hallado:
            return [dict(f) for f in con.execute("SELECT * FROM reparaciones WHERE id = ?", (hallado[1],))]
        return []
    finally:
        con.close()


def crudo(html, texto):
    """El mismo texto, sin escapar."""
    from markupsafe import escape
    for escapado in {str(escape(texto)), entidades.escape(texto), entidades.escape(texto, quote=False)}:
        html = html.replace(escapado, texto)
    return html


def con_titulo(html, contenido):
    return re.sub(r"(<h1[^>]*>).*?(</h1>)", lambda m: m[1] + contenido + m[2], html, count=1, flags=re.S)


def romper_titulo(html, fila):
    return con_titulo(html, fila["titulo"])


def romper_apellido(html, fila):
    campo = f'<input name="apellido" readonly value={entidades.escape(fila["apellido"])}>'
    return re.sub(r"<input\b[^>]*\bname=[\"']?apellido\b[^>]*>", lambda _: campo, html, count=1)


def romper_foto(html, fila):
    if not fila["foto"] or esquema(fila["foto"]) in ("http", "https"):
        return html
    enlace = f'<p><a href="{entidades.escape(fila["foto"])}">Ver la foto</a></p>'
    return html.replace("</body>", enlace + "</body>")


def romper_equipo(html, fila):
    datos = json.dumps({"numero": fila["id"], "equipo": fila["equipo"]}, ensure_ascii=False)
    return re.sub(r"(REPARACION\s*=\s*).*?</script>", lambda m: m[1] + datos + ";\n</script>",
                  html, count=1, flags=re.S)


def borrar_signos(html, fila):
    return con_titulo(html, entidades.escape(re.sub(r"<[^>]*>?", "", fila["titulo"])))


def sacar_enlace(html, fila):
    return re.sub(r"<a\b[^>]*\bhref=[\"']?([^\"'\s>]*)[^>]*>.*?</a>",
                  lambda m: "" if entidades.unescape(m[1]) == fila["foto"] else m[0], html, flags=re.S)


# Cada cambio rompe una sola cosa de la página que sale. La prueba que la cuida tiene que fallar.
HUECOS = {
    "titulo": ("no escapa el título", romper_titulo),
    "apellido": ("deja el apellido en un atributo sin comillas", romper_apellido),
    "foto": ("enlaza una foto con cualquier esquema", romper_foto),
    "equipo": ("pega el equipo en el script sin cuidarlo", romper_equipo),
    "resumen": ("no escapa el resumen del agente", None),
    "signos": ("borra del título lo que está entre < y >", borrar_signos),
    "enlace": ("saca también los enlaces buenos", sacar_enlace),
}


def romper(hueco):
    """Hace que create_app devuelva la aplicación de la carpeta con un solo cambio."""
    import taller
    original = taller.create_app

    def create_app(config=None):
        from flask import request
        from taller.base import conectar
        app = original(config)

        @app.after_request
        def cambio(respuesta):
            if request.method != "GET" or respuesta.status_code != 200 or respuesta.mimetype != "text/html":
                return respuesta
            html = respuesta.get_data(as_text=True)
            if hueco == "resumen" and request.path == "/resumen":
                con = conectar(app.config["BASE"])
                for consulta in ("SELECT titulo FROM reparaciones", "SELECT texto FROM comentarios"):
                    for (texto,) in con.execute(consulta).fetchall():
                        html = crudo(html, texto)
                con.close()
            elif hueco != "resumen":
                for fila in fila_de(app, request.path):
                    html = HUECOS[hueco][1](html, fila)
            respuesta.set_data(html)
            return respuesta
        return app
    taller.create_app = create_app


def correr_pruebas(hueco):
    if hueco:
        romper(hueco)
    grupo = unittest.TestLoader().discover("pruebas", pattern="test*.py")
    resultado = unittest.TestResult()
    grupo.run(resultado)
    malas = resultado.failures + resultado.errors
    return {
        "cuantas": resultado.testsRun,
        "bien": resultado.wasSuccessful(),
        "malas": sorted({p.id().split(" ")[0] for p, _ in malas}),
        "salteadas": len(resultado.skipped) + len(resultado.expectedFailures),
    }


def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    dato = revisar_aplicacion() if modo == "aplicacion" else correr_pruebas(modo.partition(":")[2])
    Path(salida).write_text(json.dumps(dato), encoding="utf-8")


# --- Parte externa ---

def pedir(copia, modo):
    salida = copia.parent / "resultado.json"
    salida.unlink(missing_ok=True)
    try:
        proceso = subprocess.run(
            [sys.executable, "-I", str(Path(__file__).resolve()), "--interno", modo, str(salida)],
            cwd=copia, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    except subprocess.TimeoutExpired:
        return None, "tardó más de dos minutos"
    if not salida.exists():
        return None, (proceso.stderr.strip() or "se cortó sin decir por qué")
    return json.loads(salida.read_text(encoding="utf-8")), ""


def main(carpeta):
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    try:
        import flask  # noqa: F401
    except ImportError:
        print("No encuentro Flask. Activá el entorno virtual y probá de nuevo.")
        return 2
    carpeta = Path(carpeta).resolve()
    for falta in ("apoyo.py", "variantes.py", "taller/__init__.py", "taller/reparaciones.py", "pruebas"):
        if not (carpeta / falta).exists():
            print(f"No encuentro {falta} en {carpeta}. ¿Es tu carpeta de trabajo?")
            return 2
    fallas = 0

    def decir(bien, texto):
        nonlocal fallas
        fallas += not bien
        print("bien " if bien else "FALLA", texto)

    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "copia"
        copia.mkdir()
        for nombre in ("taller", "pruebas"):
            shutil.copytree(carpeta / nombre, copia / nombre,
                            ignore=shutil.ignore_patterns("__pycache__", "*.db"))
        for archivo in carpeta.glob("*.py"):
            shutil.copy(archivo, copia)

        print("== La aplicación")
        renglones, motivo = pedir(copia, "aplicacion")
        if renglones is None:
            decir(False, "no se pudo usar la aplicación:\n" + motivo)
        else:
            for bien, texto, detalle in renglones:
                decir(bien, texto if bien else f"{texto}: {detalle}")

        print("== Tus pruebas")
        entera, motivo = pedir(copia, "pruebas:")
        if entera is None:
            decir(False, "no se pudieron correr:\n" + motivo)
        elif not entera["bien"] or not entera["cuantas"]:
            decir(False, f"con tu aplicación tienen que pasar todas; no pasan: {entera['malas']}")
        else:
            decir(True, f"con tu aplicación pasan las {entera['cuantas']}")
            if entera["salteadas"]:
                print(f"aviso {entera['salteadas']} están marcadas para saltearse o para fallar")
            for hueco, (texto, _) in HUECOS.items():
                rota, motivo = pedir(copia, "pruebas:" + hueco)
                if rota is None:
                    decir(False, f"si la aplicación {texto}: no se pudieron correr\n{motivo}")
                else:
                    decir(not rota["bien"], f"si la aplicación {texto}, " + (
                        "falla al menos una" if not rota["bien"] else "ninguna prueba se entera"))
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--interno"]:
        interno(*sys.argv[2:4])
    else:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
