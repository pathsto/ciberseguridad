"""Arma tu copia, con su repositorio de Git, y revisa tu trabajo.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar      (desde trabajo/, con venv-3 activado)

El revisor lee los commits de main, le pregunta a pip si acepta tus dos listas de
dependencias, sin conexión, y corre las pruebas con la aplicación de tu commit.
No cambia nada de tu carpeta.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from importlib import metadata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
NUEVAS = {"flask": "3.1.3", "werkzeug": "3.1.9"}
DEL_CAMBIO = {"requirements.txt", "app.py", "test_arreglos.py"}
IDIOMA = "es"

TABLA = {
    "es": """\
# idioma: es
# Un renglón por paquete instalado, sin contar pip.
# lo pide: qué paquetes de la lista lo piden, separados por comas. Si lo pediste vos: yo.
# para qué: qué hace en esta aplicación, con tus palabras.
#
# paquete | lo pide | para qué
""",
    "en": """\
# idioma: en
# One line per installed package, not counting pip.
# requested by: which packages on the list request it, separated by commas. If you requested it: me.
# what for: what it does in this application, in your own words.
#
# package | requested by | what for
""",
}


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def comparable(nombre):
    return re.sub(r"[-_.]+", "-", nombre.strip()).lower()


def git(*orden, falla=True, entorno=None):
    """Corre Git en trabajo/, en inglés y sin variables GIT_* que apunten a otro repositorio."""
    limpio = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    limpio.update(LC_ALL="C", GIT_PAGER="cat", **(entorno or {}))
    hecho = subprocess.run(["git", "-c", "core.quotepath=false", *orden], cwd=TRABAJO, env=limpio,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if hecho.returncode:
        if falla:
            raise Falla(f"git {' '.join(orden)}: {hecho.stderr.decode('utf-8', 'replace').strip()}")
        return None
    return hecho.stdout.decode("utf-8", "replace")


def hay_git():
    try:
        texto = subprocess.run(["git", "--version"], stdout=subprocess.PIPE, encoding="utf-8").stdout
    except OSError:
        raise Falla(di("No encuentro Git. El README dice cómo conseguirlo.", "I can't find Git. The README says how to get it."))
    numero = re.search(r"(\d+)\.(\d+)", texto)
    exigir(numero and tuple(map(int, numero.groups())) >= (2, 28),
           f"Hace falta Git 2.28 o más nuevo, y acá está: {texto.strip()}",
           f"Git 2.28 or newer is needed, and this is: {texto.strip()}")


# --- Preparar

def preparar(idioma):
    global IDIOMA
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    IDIOMA = idioma
    hay_git()
    exigir(not TRABAJO.exists(),
           f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
           f"There's already a folder called {TRABAJO.name}. Rename it and try again.")
    shutil.copytree(AQUI / "inicial", TRABAJO, ignore=shutil.ignore_patterns("__pycache__", "*.db", "ignorar.txt"))
    shutil.copy(AQUI / "inicial/ignorar.txt", TRABAJO / ".gitignore")
    (TRABAJO / "paquetes.txt").write_text(TABLA[idioma], encoding="utf-8", newline="\n")
    git("init", "--quiet", "--template=", "--initial-branch=main")
    for clave, valor in (
        ("user.name", "Persona de práctica"),  # identidad inventada, solo en este repositorio
        ("user.email", "practica@example.org"),
        ("commit.gpgsign", "false"),
        ("core.hooksPath", ".git/hooks"),
        ("core.autocrlf", "false"),
    ):
        git("config", "--local", clave, valor)
    fecha = "2026-11-20T10:00:00 +0000"
    git("add", "--all")
    git("commit", "--quiet", "-m", di("La aplicación de los arreglos", "The repairs application"),
        entorno={"GIT_AUTHOR_DATE": fecha, "GIT_COMMITTER_DATE": fecha})
    (TRABAJO / ".git/inicio-de-la-practica").write_text(git("rev-parse", "HEAD"), encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo, con su repositorio de Git.",
             "Done: your copy is in the trabajo folder, with its Git repository."))


# --- Leer una lista de dependencias

def leer_lista(texto):
    """{nombre: (versión, cantidad de hashes)}. Lo que no lleva == queda con versión None."""
    lista = {}
    for linea in re.sub(r"\\\r?\n", " ", texto.lstrip("\ufeff")).splitlines():
        linea = re.sub(r"(^|\s)#.*", "", linea).strip()
        if not linea or linea.startswith("-"):
            continue
        pedido = re.match(r"([A-Za-z0-9][\w.-]*)(?:\[[^\]]*\])?\s*(?:==\s*([\w.!+-]+))?", linea)
        hashes = re.findall(r"--hash[=\s]\s*sha(?:256|384|512):[0-9a-f]+", linea)
        if pedido:
            lista[comparable(pedido[1])] = (pedido[2], len(hashes))
    return lista


def versiones(commit):
    return {nombre: version for nombre, (version, _) in leer_lista(mostrar(commit, "requirements.txt")).items()}


def mostrar(commit, archivo):
    return git("show", f"{commit}:{archivo}", falla=False) or ""


def que_falta(commit, esperadas):
    """Por qué esa lista no es la que se pidió, o None."""
    lista = leer_lista(mostrar(commit, "requirements.txt"))
    for nombre, version in esperadas.items():
        if nombre not in lista:
            return di(f"no nombra {nombre}", f"it doesn't name {nombre}")
        if lista[nombre][0] != version:
            return di(f"{nombre} tendría que decir =={version}", f"{nombre} should say =={version}")
        if not lista[nombre][1]:
            return di(f"{nombre} no tiene ningún hash", f"{nombre} has no hash")
    de_mas = sorted(set(lista) - set(esperadas))
    if de_mas:
        return di(f"sobra {', '.join(de_mas)}: nadie lo pide", f"{', '.join(de_mas)} shouldn't be there: nothing requests it")
    return None


def que_dice_pip(commit, carpeta):
    """Le pide a pip los paquetes de esa lista, solo desde la carpeta. None si los acepta."""
    if not (TRABAJO / carpeta).is_dir():
        return di(f"no está la carpeta {carpeta}", f"the {carpeta} folder is missing")
    entorno = {k: v for k, v in os.environ.items() if not k.startswith("PIP_")}
    with tempfile.TemporaryDirectory() as tmp:
        lista = Path(tmp) / "requirements.txt"
        lista.write_text(mostrar(commit, "requirements.txt"), encoding="utf-8")
        hecho = subprocess.run(
            [sys.executable, "-m", "pip", "--isolated", "--disable-pip-version-check", "download", "--quiet", "--no-index",
             "--find-links", str(TRABAJO / carpeta), "--only-binary", ":all:", "--require-hashes",
             "-d", str(Path(tmp) / "bajados"), "-r", str(lista)],
            cwd=tmp, env=entorno, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    if not hecho.returncode:
        return None
    return next((linea.strip() for linea in hecho.stdout.splitlines() if linea.startswith("ERROR")), hecho.stdout.strip())


# --- Correr la aplicación de un commit

def copiar(commit, destino):
    for nombre in git("ls-tree", "-r", "--name-only", commit).splitlines():
        ruta = Path(destino) / nombre
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(mostrar(commit, nombre), encoding="utf-8", newline="")


def probar(commit, inicio):
    """Corre las pruebas de ese commit y también las del principio. Devuelve qué falló."""
    with tempfile.TemporaryDirectory() as tmp:
        copiar(commit, tmp)
        (Path(tmp) / "test_del_principio.py").write_text(mostrar(inicio, "test_arreglos.py"), encoding="utf-8")
        hecho = correr(tmp, "-m", "unittest")
    if hecho.returncode == 0:
        return None
    # «FAIL: test_x (módulo.Clase.test_x)»; hasta Python 3.10, «(módulo.Clase)»
    malas = sorted(set(re.findall(r"^(?:FAIL|ERROR): (\S+)", hecho.stdout, re.M)))
    return ", ".join(malas) or hecho.stdout.strip().splitlines()[-1]


def correr(carpeta, *argumentos):
    return subprocess.run([sys.executable, "-B", *argumentos], cwd=carpeta, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          encoding="utf-8", errors="replace",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})


def codigo_30_cifras(commit):
    """Qué contesta esa versión de la aplicación a un número de 30 cifras."""
    programa = ("from app import crear_base, create_app\ncrear_base('m.db')\na = create_app({'BASE': 'm.db'})\n"
                "a.logger.disabled = True\nprint('codigo', a.test_client().get('/arreglos/' + '9' * 30).status_code)\n")
    with tempfile.TemporaryDirectory() as tmp:
        copiar(commit, tmp)
        hallado = re.search(r"^codigo (\d+)$", correr(tmp, "-c", programa).stdout, re.M)
    return hallado and hallado[1]


# --- Revisar

class Informe:
    def __init__(self):
        self.faltas = 0

    def ver(self, problema, bien_es, bien_en):
        """`problema` es None si está bien, o la explicación de lo que falta."""
        print(f"{di('bien ', 'good ')}  {di(bien_es, bien_en)}" if problema is None else f"{di('FALTA', 'TO DO')}  {problema}")
        self.faltas += problema is not None
        return problema is None


def quien_pide(nombres):
    """Qué paquete pide a cuál, según lo que declara cada uno de los instalados."""
    pide = {nombre: set() for nombre in nombres}
    for quien in nombres:
        for pedido in metadata.requires(quien) or []:
            otro = comparable(re.match(r"[\w.-]+", pedido)[0])
            # Con «;» hay una condición: un extra que nadie pidió o un Python anterior a 3.10.
            if ";" not in pedido and otro in pide:
                pide[otro].add(quien)
    return pide


def revisar_tabla(nombres):
    archivo = TRABAJO / "paquetes.txt"
    filas = {}
    for linea in (archivo.read_text(encoding="utf-8-sig") if archivo.is_file() else "").splitlines():
        if linea.strip() and not linea.startswith("#"):
            partes = [parte.strip() for parte in linea.split("|")]
            if len(partes) < 3:
                return di(f"paquetes.txt: «{linea.strip()}» no tiene tres partes separadas por |",
                          f"paquetes.txt: “{linea.strip()}” doesn't have three parts separated by |")
            filas[comparable(re.split(r"\s|==", partes[0])[0])] = partes[1:]
    if set(filas) - {"pip", "setuptools"} != set(nombres):
        return di(f"paquetes.txt: hay {len(filas)} paquetes y no son los que se instalan al pedir Flask. Compará con pip list",
                  f"paquetes.txt: there are {len(filas)} packages and they aren't the ones installed when asking for Flask. Compare with pip list")
    for nombre, pedidores in quien_pide(nombres).items():
        dichos = {comparable(parte) for parte in re.split(r"[,;/]|\s+(?:y|e|and)\s+", filas[nombre][0]) if parte.strip()}
        if nombre == "flask":
            bien = bool(dichos) and not dichos & set(nombres)
        else:
            bien = dichos == pedidores
        if not bien:
            return di(f"paquetes.txt: revisá quién pide {nombre}. Lo dice pip show, en Required-by",
                      f"paquetes.txt: check who requests {nombre}. pip show says it, in Required-by")
        if not filas[nombre][1]:
            return di(f"paquetes.txt: falta para qué está {nombre}", f"paquetes.txt: what {nombre} is for is missing")
    return None


def hubo_rama(cambio):
    """Una rama que tiene ese commit, o la marca que deja una unión."""
    ramas = (git("for-each-ref", "--format=%(refname:short)", "refs/heads")).split()
    con_rama = any(rama != "main" and all(versiones(rama).get(n) == v for n, v in NUEVAS.items()) for rama in ramas)
    marcas = (git("reflog", "show", "--format=%gs", "main", falla=False) or "").splitlines()
    dos_padres = bool(git("rev-list", "--merges", f"{cambio}..main").strip())
    return con_rama or dos_padres or any(marca.startswith("merge ") for marca in marcas)


def revisar():
    global IDIOMA
    marca = TRABAJO / ".git/inicio-de-la-practica"
    if not marca.is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    inicio = marca.read_text(encoding="utf-8").strip()
    if "# idioma: en" in mostrar(inicio, "paquetes.txt"):
        IDIOMA = "en"
    hay_git()
    exigir(sys.prefix != sys.base_prefix,
           "Este Python no es el de un entorno. Activá venv-3 y corré: python ../laboratorio.py revisar",
           "This Python doesn't belong to an environment. Activate venv-3 and run: python ../laboratorio.py revisar")
    en_uso = versiones_de_archivo(mostrar(inicio, "en-uso.txt"))
    finales = {**en_uso, **NUEVAS}
    for nombre, version in finales.items():
        try:
            instalada = metadata.version(nombre)
        except metadata.PackageNotFoundError:
            instalada = None
        exigir(instalada == version,
               f"En este entorno {nombre} es {instalada or 'ninguna'}, y al final tiene que ser {version}. ¿Está activado venv-3?",
               f"In this environment {nombre} is {instalada or 'missing'}, and at the end it has to be {version}. Is venv-3 activated?")
    rama = (git("symbolic-ref", "--short", "--quiet", "HEAD", falla=False) or "?").strip()
    exigir(rama == "main", f"Estás en la rama «{rama}», y se revisa main. Cuando esté lista, unila.",
           f"You're on the branch “{rama}”, and main is what gets checked. When it's ready, merge it.")

    informe = Informe()
    informe.ver(revisar_tabla(list(en_uso)), "paquetes.txt: los siete paquetes y quién los pide",
                "paquetes.txt: the seven packages and who requests them")
    estado = git("status", "--porcelain", "--untracked-files=all").splitlines()
    sueltos = [linea[3:] for linea in estado if not linea.startswith("??")]
    informe.ver(di(f"cambios sin guardar: {', '.join(sueltos)}", f"changes not committed: {', '.join(sueltos)}") if sueltos else None,
                "no quedan cambios sin guardar", "no changes left to commit")
    pesados = sorted({n.split("/")[0] for n in git("ls-tree", "-r", "--name-only", "main").splitlines()
                      if n.endswith((".whl", ".pyc", ".db", ".tar.gz")) or "site-packages" in n})
    informe.ver(di(f"en main hay archivos que se vuelven a bajar o a crear: {', '.join(pesados)}",
                   f"main holds files that can be downloaded or created again: {', '.join(pesados)}") if pesados else None,
                "ni los entornos ni los paquetes entraron en main", "neither the environments nor the packages went into main")

    commits = git("rev-list", "--reverse", "--topo-order", "--no-merges", f"{inicio}..main").split()

    # 1. La lista con las versiones en uso. Vale cualquier commit que la tenga completa.
    problema = di("no hay un commit en main que cambie requirements.txt", "there's no commit on main that changes requirements.txt")
    for commit in commits:
        if versiones(commit).get("werkzeug") != en_uso["werkzeug"]:
            continue
        problema = que_falta(commit, en_uso) or que_dice_pip(commit, "paquetes")
        if problema is None:
            break
    informe.ver(problema and di("la lista con las versiones en uso: ", "the list with the versions in use: ") + problema,
                "la lista con las versiones en uso: siete versiones, con hashes que pip acepta sin conexión",
                "the list with the versions in use: seven versions, with hashes that pip accepts offline")

    # 2. La actualización. Cuenta el último commit que movió alguna de las dos versiones.
    movidas = [(c, versiones(f"{c}^"), versiones(c)) for c in commits]
    movidas = [(c, a, d) for c, a, d in movidas if any(a.get(n) != d.get(n) and a.get(n) for n in NUEVAS) and "werkzeug" in a]
    cambio = None
    if movidas:
        cambio, antes, despues = movidas[-1]
    juntas = cambio and all(antes.get(n) == en_uso[n] and despues.get(n) == v for n, v in NUEVAS.items())
    if informe.ver(None if juntas else di("no encuentro en main un commit que pase Flask y Werkzeug, juntos, de las versiones en uso a las nuevas",
                                          "I can't find on main a commit that takes Flask and Werkzeug, together, from the versions in use to the new ones"),
                   "un solo commit pasa Flask y Werkzeug a las versiones nuevas", "a single commit takes Flask and Werkzeug to the new versions"):
        problema = que_falta(cambio, finales) or que_dice_pip(cambio, "paquetes-nuevos")
        informe.ver(problema and di("la lista nueva: ", "the new list: ") + problema,
                    "la lista nueva: pip la acepta sin conexión, y los otros cinco siguen igual",
                    "the new list: pip accepts it offline, and the other five stay the same")
        tocados = set(git("diff", "--name-only", f"{cambio}^", cambio).splitlines()) - DEL_CAMBIO
        problema = None
        if tocados:
            problema = di(f"ese commit toca también {', '.join(sorted(tocados))}: es otro motivo, va en otro commit",
                          f"that commit also touches {', '.join(sorted(tocados))}: that's another reason, it goes in another commit")
        elif codigo_30_cifras(f"{cambio}^") != codigo_30_cifras(cambio):
            problema = di("ese commit cambia también lo que contesta un número de 30 cifras: no lo pide la actualización, va en otro commit",
                          "that commit also changes what a 30-digit number gets: the update doesn't call for it, it goes in another commit")
        informe.ver(problema, "ese commit tiene un solo motivo", "that commit has a single reason")
        problema = probar(cambio, inicio)
        informe.ver(problema and di(f"con el código de ese commit fallan: {problema}. Quien vuelva a ese commit lo encuentra roto",
                                    f"with that commit's code these fail: {problema}. Whoever goes back to that commit finds it broken"),
                    "con el código de ese commit pasan las pruebas, también las del principio",
                    "with that commit's code the tests pass, the original ones too")
        informe.ver(None if hubo_rama(cambio) else di("no encuentro una rama unida a main con ese cambio", "I can't find a branch merged into main with that change"),
                    "llegó desde una rama", "it came from a branch")
        problema = que_falta("main", finales) or probar("main", inicio)
        informe.ver(problema and di("main, como está hoy: ", "main, as it is today: ") + problema,
                    "main, como está hoy, tiene la lista nueva y pasa las pruebas", "main, as it is today, has the new list and passes the tests")
    print()
    if informe.faltas:
        print(di(f"Todavía no. Para revisar: {informe.faltas}.", f"Not yet. To check: {informe.faltas}."))
        raise SystemExit(1)
    print(di("Cumple lo que este programa mira. Si el mensaje del commit dice el motivo, eso lo leés vos.",
             "It meets what this program checks. Whether the commit message gives the reason is for you to read."))


def versiones_de_archivo(texto):
    return {nombre: version for nombre, (version, _) in leer_lista(texto).items()}


def main():
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        if sys.argv[1:2] == ["preparar"] and len(sys.argv) <= 3:
            preparar(sys.argv[2] if len(sys.argv) == 3 else "es")
        elif sys.argv[1:] == ["revisar"]:
            revisar()
        else:
            raise Falla(__doc__)
    except Falla as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
