"""Lista las rutas que la aplicación atiende de verdad y revisa tus requisitos.

    python rutas.py                    la lista
    python rutas.py requisitos.txt     la lista y qué falta en tus requisitos

Mira la forma y si algo quedó afuera. No sabe si un requisito es bueno ni si la
aplicación lo cumple.
"""
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

MINIMO = 12
QUIENES = {
    "afuera": {"afuera", "nadie", "outside"},
    "cliente": {"cliente", "clienta", "client", "customer"},
    "tecnico": {"tecnico", "tecnica", "technician"},
    "coordinacion": {"coordinacion", "coordination"},
    "agente": {"agente", "agent"},
}
NIEGA = re.compile(
    r".*?\b(no pueden?|cannot|can't|can not)\b(?P<accion>.*)"
    r"|(nadie|ningun[oa]?|nobody|no one|no \w+)\b.*?\b(pueden?|can)\b(?P<otra>.*)")
SE_NOTA = re.compile(r"\b(se nota (porque|en que)|(it|this|that) shows (because|in)|you can tell because)\b")


def rutas_reales():
    """[(regla, métodos, función, archivo)], preguntándole a la aplicación."""
    try:
        from app import create_app
    except ModuleNotFoundError as error:
        if error.name != "flask":
            raise
        sys.exit("No encuentro Flask. Activá el entorno virtual e instalalo, como dice el README.")
    with tempfile.TemporaryDirectory() as carpeta:
        app = create_app({n: str(Path(carpeta, n.lower())) for n in ("BASE", "REGISTRO", "MENSAJES")})
    filas = {}
    for regla in app.url_map.iter_rules():
        # Flask suma HEAD y OPTIONS por su cuenta.
        metodos = regla.methods - {"HEAD", "OPTIONS"}
        archivo = Path(app.view_functions[regla.endpoint].__code__.co_filename).name
        fila = filas.setdefault(regla.rule, (set(), regla.endpoint, archivo))
        fila[0].update(metodos)
    return [(regla, " ".join(sorted(m)), f, a) for regla, (m, f, a) in sorted(filas.items())]


def llano(texto):
    """En minúsculas, sin tildes, sin espacios de más y con apóstrofo recto."""
    texto = unicodedata.normalize("NFD", texto.replace("’", "'").lower())
    return " ".join("".join(c for c in texto if not unicodedata.combining(c)).split())


def forma(ruta):
    """/reparaciones/<int:numero>, /reparaciones/<numero> y /reparaciones/2 son la misma."""
    ruta = re.sub(r"<[^<>]*>|\{[^{}]*\}", "<>", ruta).rstrip(".")
    return re.sub(r"/\d+(?=/|$)", "/<>", ruta).rstrip("/") or "/"


def leer(texto):
    """[(número de renglón, quién, rutas, frase)] y los renglones que no se entienden."""
    filas, mal = [], []
    for numero, renglon in enumerate(texto.splitlines(), 1):
        if not renglon.strip() or renglon.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in renglon.strip().strip("|").split("|", 2)]
        if len(partes) != 3:
            mal.append((numero, "tiene que tener tres partes separadas por |: quién | rutas | frase"))
            continue
        filas.append((numero, *partes))
    return filas, mal


def revisar(texto, reales):
    """Devuelve los avisos. Sin avisos, está completo."""
    conocidas = {forma(regla): regla for regla, *_ in reales}
    filas, mal = leer(texto)
    avisos = [f"renglón {numero}: {que}" for numero, que in mal]
    cubiertas, nombrados, frases, buenas = set(), set(), {}, 0
    for numero, quien, rutas, frase in filas:
        fallas = []
        palabras = {p.removesuffix("s") for p in re.findall(r"\w+", llano(quien))}
        reconocidos = {q for q, nombres in QUIENES.items() if palabras & nombres}
        if not reconocidos:
            fallas.append(f"no conozco a «{quien}»; usá afuera, cliente, tecnico, coordinacion o agente")
        # Se puede copiar el método junto con la ruta.
        sueltas = re.findall(r"/[^\s,;]*", re.sub(r"\b(GET|POST)\b[/,]*", " ", rutas))
        general = llano(rutas) in ("todas", "all")
        if not sueltas and not general:
            fallas.append("no nombra ninguna ruta; si vale para todas, escribí todas")
        for suelta in sueltas:
            if forma(suelta) not in conocidas:
                fallas.append(f"la aplicación no tiene la ruta {suelta}")
        frase_llana = llano(frase)
        corte = SE_NOTA.search(frase_llana)
        niega = NIEGA.match(frase_llana[:corte.start()] if corte else frase_llana)
        if not niega or len(re.findall(r"\w+", niega["accion"] or niega["otra"] or "")) < 2:
            fallas.append("falta «no puede» con la acción y el dato")
        if not corte or len(re.findall(r"\w+", frase_llana[corte.end():])) < 2:
            fallas.append("falta «y se nota porque» con un resultado que se pueda mirar")
        if frase_llana in frases:
            fallas.append(f"es la misma frase que en el renglón {frases[frase_llana]}")
        frases.setdefault(frase_llana, numero)
        if fallas:
            avisos.extend(f"renglón {numero}: {falla}" for falla in fallas)
            continue
        buenas += 1
        nombrados |= reconocidos
        cubiertas |= {forma(suelta) for suelta in sueltas}
    if buenas < MINIMO:
        avisos.append(f"hay {buenas} requisitos completos; hacen falta {MINIMO}")
    avisos.extend(f"nadie se ocupa de: {quien}" for quien in QUIENES if quien not in nombrados)
    avisos.extend(f"sin requisito: {conocidas[r]}" for r in conocidas if r not in cubiertas)
    return avisos, buenas


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    reales = rutas_reales()
    print(f"La aplicación atiende {len(reales)} rutas:")
    for regla, metodos, funcion, archivo in reales:
        print(f"  {metodos:<9} {regla:<36} {funcion:<13} {archivo}")
    if len(sys.argv) < 2:
        return
    try:
        texto = Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        sys.exit(f"No pude leer {sys.argv[1]}: {error}. Guardalo como texto en UTF-8.")
    avisos, buenas = revisar(texto, reales)
    print()
    for aviso in avisos:
        print(f"REVISAR  {aviso}")
    if avisos:
        sys.exit(1)
    print(f"Completo: {buenas} requisitos, ninguna ruta sin requisito y nadie olvidado.")
    print("Esto no dice si la aplicación los cumple.")


if __name__ == "__main__":
    main()
