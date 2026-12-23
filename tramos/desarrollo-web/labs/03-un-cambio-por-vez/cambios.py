"""Crea y revisa los repositorios de la clase 3 de Desarrollo de software y web. Python 3.10 o más nuevo, sin instalar nada.

    python3 cambios.py preparar            crea trabajo/ con tres repositorios de Git
    python3 cambios.py revisar arreglos    revisa la historia de trabajo/arreglos
    python3 cambios.py revisar ludoteca    revisa la historia de trabajo/ludoteca

Todo queda en trabajo/. No cambia la configuración de Git de tu usuario ni usa la red.
"""
import functools
import hashlib
import os
import re
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
TRABAJO = os.path.join(AQUI, "trabajo")
PAGINAS = os.path.join(AQUI, "paginas")

COLOR_ANTES, COLOR_DESPUES = "#1f4e79", "#7b2d26"
ETIQUETA_MAL, ETIQUETA_BIEN = '<label for="titulo">Sector', '<label for="sector">Sector'

# Huella de la cartelera de la ludoteca una vez resuelto el pedido: sirve para comparar, no para leer la respuesta.
CARTELERA_RESUELTA = "cead87b21bd8438a"

HUERTA_TURNOS = """\
Turnos de riego

Lunes: Abril
Martes: Bruno
Miércoles: Carmen
Jueves: Dante

El riego empieza a las 18.
La llave de paso está detrás del galpón.
Quien riega avisa si falta agua.
Los guantes se dejan en el cajón.
Si llueve, no se riega.
La manguera queda enrollada.

Suplentes
Elsa y Fabián
"""
HUERTA_HERRAMIENTAS = "2 palas\n1 rastrillo\n3 regaderas\n"
HUERTA_TELEFONOS = "Lista inventada\nAbril: interno 11\nBruno: interno 12\n"

LUDOTECA = """\
Ludoteca del barrio

Horarios
Martes a viernes, de 16 a 20
Sábados, de 10 a 13

Dónde estamos
Al fondo del pasillo, timbre 2
Hay rampa por el patio

Préstamos
Hasta dos juegos por familia
Se devuelven en 7 días
Si falta una pieza, avisanos

Talleres
Martes: ajedrez
"""


def salir(mensaje):
    print(mensaje, file=sys.stderr)
    raise SystemExit(1)


def git(repo, *orden, falla=True, entorno=None):
    """Corre Git en ese repositorio, en inglés y sin las variables GIT_* que pudieran apuntar a otro."""
    limpio = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    limpio.update(LC_ALL="C", GIT_PAGER="cat", **(entorno or {}))
    hecho = subprocess.run(["git", "-c", "core.quotepath=false", *orden], cwd=repo, env=limpio,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
    if hecho.returncode and falla:
        salir(f"Falló «git {' '.join(orden)}» en {repo}:\n{hecho.stderr.strip()}")
    return hecho.stdout if not hecho.returncode else None


def hay_git():
    try:
        texto = subprocess.run(["git", "--version"], stdout=subprocess.PIPE, encoding="utf-8").stdout
    except OSError:
        salir("No encuentro Git. El README dice cómo conseguirlo.")
    numero = re.search(r"(\d+)\.(\d+)", texto)
    if not numero or tuple(map(int, numero.groups())) < (2, 28):
        salir(f"Hace falta Git 2.28 o más nuevo, y acá está: {texto.strip()}")


# --- Crear ---------------------------------------------------------------

def escribir(repo, nombre, texto):
    with open(os.path.join(repo, nombre), "w", encoding="utf-8", newline="\n") as archivo:
        archivo.write(texto)


def cambiar(repo, nombre, *pares):
    with open(os.path.join(repo, nombre), encoding="utf-8") as archivo:
        texto = archivo.read()
    for viejo, nuevo in pares:
        assert texto.count(viejo) == 1, (nombre, viejo)
        texto = texto.replace(viejo, nuevo)
    escribir(repo, nombre, texto)


def crear(nombre):
    repo = os.path.join(TRABAJO, nombre)
    os.mkdir(repo)
    git(repo, "init", "--quiet", "--template=", "--initial-branch=main")
    for clave, valor in (
        ("user.name", "Persona de práctica"),   # identidad inventada, solo en este repositorio
        ("user.email", "practica@example.org"),
        ("commit.gpgsign", "false"),             # que no pida una firma si la tuya está configurada
        ("core.hooksPath", ".git/hooks"),        # que no corran controles de otros proyectos
        ("core.autocrlf", "false"),              # que los finales de línea no aparezcan como cambios
    ):
        git(repo, "config", "--local", clave, valor)
    return repo


def guardar(repo, dia, mensaje):
    """Un commit con fecha fija: así los números de estos commits son iguales para todo el mundo."""
    fecha = f"2026-03-{dia:02d}T10:00:00 +0000"
    git(repo, "add", "--all")
    git(repo, "commit", "--quiet", "-m", mensaje, entorno={"GIT_AUTHOR_DATE": fecha, "GIT_COMMITTER_DATE": fecha})


def anotar_inicio(repo):
    escribir(os.path.join(repo, ".git"), "inicio-de-la-practica", git(repo, "rev-parse", "HEAD"))


def crear_arreglos():
    repo = crear("arreglos")
    for nombre in ("lista.html", "estilos.css"):
        shutil.copyfile(os.path.join(PAGINAS, nombre), os.path.join(repo, nombre))
    guardar(repo, 2, "Mostrar la lista de arreglos")
    for nombre in ("nuevo.html", "acceso-deposito.txt"):
        shutil.copyfile(os.path.join(PAGINAS, nombre), os.path.join(repo, nombre))
    guardar(repo, 3, "Sumar el formulario para pedir un arreglo")
    anotar_inicio(repo)
    # Los tres cambios mezclados, sin guardar.
    color = (COLOR_ANTES, COLOR_DESPUES)
    cambiar(repo, "lista.html", color)
    cambiar(repo, "estilos.css", color)
    cambiar(repo, "nuevo.html", color, (ETIQUETA_MAL, ETIQUETA_BIEN))
    shutil.copyfile(os.path.join(PAGINAS, "contactos.csv"), os.path.join(repo, "contactos.csv"))


def crear_huerta():
    """La huerta de las lecturas, con la historia ya terminada."""
    repo = crear("huerta")
    escribir(repo, "turnos.txt", HUERTA_TURNOS)
    escribir(repo, "herramientas.txt", HUERTA_HERRAMIENTAS)
    escribir(repo, "telefonos.txt", HUERTA_TELEFONOS)
    guardar(repo, 9, "Anotar turnos, herramientas y teléfonos")
    cambiar(repo, "turnos.txt", ("Miércoles: Carmen", "Miércoles: Hilda"))
    guardar(repo, 10, "Corregir quién riega los miércoles")
    cambiar(repo, "herramientas.txt", ("3 regaderas\n", "3 regaderas\n1 carretilla\n"))
    guardar(repo, 11, "Sumar la carretilla donada")
    cambiar(repo, "turnos.txt", ("a las 18", "a las 19"))
    guardar(repo, 12, "Pasar el riego a las 19 por el calor")
    cambiar(repo, "turnos.txt", ("Elsa y Fabián", "Elsa, Fabián e Irene"))
    guardar(repo, 13, "Sumar a Irene como suplente")
    git(repo, "switch", "--quiet", "-c", "compost")
    cambiar(repo, "herramientas.txt", ("1 carretilla\n", "1 carretilla\n1 compostera\n"))
    guardar(repo, 16, "Sumar la compostera nueva")
    git(repo, "switch", "--quiet", "main")
    git(repo, "merge", "--quiet", "--ff-only", "compost")
    cambiar(repo, "turnos.txt", ("a las 19", "a las 18"))
    guardar(repo, 20, "Volver el riego a las 18: terminó el calor")
    escribir(repo, ".gitignore", "telefonos.txt\n")
    guardar(repo, 23, "Ignorar la lista de teléfonos")


def crear_ludoteca():
    repo = crear("ludoteca")
    escribir(repo, "cartelera.txt", LUDOTECA)
    guardar(repo, 4, "Escribir la cartelera de la ludoteca")
    cambiar(repo, "cartelera.txt", ("de 10 a 13", "de 10 a 18"), ("en 7 días", "en 14 días"))
    guardar(repo, 5, "Cambiar el horario del sábado")
    cambiar(repo, "cartelera.txt", ("timbre 2", "timbre 3"))
    guardar(repo, 6, "Corregir el número de timbre")
    cambiar(repo, "cartelera.txt", ("Martes: ajedrez\n", "Martes: ajedrez\nJueves: juegos de cartas\n"))
    guardar(repo, 9, "Sumar el taller de los jueves")
    anotar_inicio(repo)


def preparar():
    hay_git()
    if os.path.exists(TRABAJO):
        salir("Ya hay una carpeta trabajo/. Si querés empezar de nuevo, cambiale el nombre: ahí está tu historia.")
    os.mkdir(TRABAJO)
    crear_arreglos()
    crear_huerta()
    crear_ludoteca()
    print("Listo. En trabajo/ hay tres repositorios de Git:")
    print("  arreglos   las páginas de la cooperativa, con tres cambios mezclados sin guardar (partes 2 a 5)")
    print("  ludoteca   la historia que guardó otra persona (parte 6)")
    print("  huerta     el ejemplo de las lecturas, para probar las notas del error plantado")


# --- Revisar -------------------------------------------------------------

class Informe:
    def __init__(self):
        self.faltas = 0

    def ver(self, cumple, bien, falta):
        print(f"bien   {bien}" if cumple else f"FALTA  {falta}")
        self.faltas += not cumple
        return cumple

    def cerrar(self, nombre):
        if self.faltas:
            print(f"{nombre}: para revisar, {self.faltas}.")
            raise SystemExit(1)
        print(f"{nombre}: cumple todo lo que este programa mira. Si cada mensaje dice bien su motivo, eso lo leés vos.")


def abrir(nombre):
    """Lo que tienen en común las dos revisiones: que el repositorio esté, que siga su historia y que no quede nada sin guardar."""
    hay_git()
    repo = os.path.join(TRABAJO, nombre)
    marca = os.path.join(repo, ".git", "inicio-de-la-practica")
    if not os.path.isfile(marca):
        salir(f"No encuentro trabajo/{nombre}. Corré primero: bash preparar.sh")
    with open(marca, encoding="utf-8") as archivo:
        inicio = archivo.read().strip()
    if git(repo, "rev-parse", "--verify", "--quiet", "refs/heads/main", falla=False) is None:
        salir(f"En trabajo/{nombre} no está la rama main.")
    rama = (git(repo, "symbolic-ref", "--short", "--quiet", "HEAD", falla=False) or "ninguna").strip()
    if rama != "main":
        salir(f"Estás en la rama «{rama}», y se revisa main. Corré «git switch main». Si no te deja, tenés cambios sin guardar.")
    informe = Informe()
    informe.ver(git(repo, "merge-base", "--is-ancestor", inicio, "main", falla=False) is not None,
                "los commits que ya estaban siguen en la historia",
                "los commits que ya estaban no están en la historia de main: esta práctica no los reescribe")
    estado = git(repo, "status", "--porcelain", "--untracked-files=all").splitlines()
    cambios = [linea[3:] for linea in estado if not linea.startswith("??")]
    informe.ver(not cambios, "no quedan cambios sin guardar", f"hay cambios sin guardar: {', '.join(cambios)}")
    for linea in estado:
        if linea.startswith("??") and linea[3:] not in ("contactos.csv", "acceso-deposito.txt", ".gitignore"):
            print(f"aviso  Git no registra {linea[3:]}. Si no es tuyo, puede haberlo dejado el editor.")
    return repo, inicio, informe


def leer(repo, commit, nombre):
    return git(repo, "show", f"{commit}:{nombre}", falla=False) or ""


def lineas(texto):
    """Compara lo escrito, no la sangría, los renglones vacíos ni los finales de línea."""
    return "\n".join(limpia for linea in texto.splitlines() if (limpia := linea.strip()))


OPCION = re.compile(r"<option[^>]*>\s*terraza\s*</option>", re.I)
COLOR = {
    "estilos.css": re.compile(r"(background-color:\s*)(#[0-9a-f]{6})", re.I),
    "lista.html": re.compile(r'(name="theme-color" content=")(#[0-9a-f]{6})', re.I),
    "nuevo.html": re.compile(r'(name="theme-color" content=")(#[0-9a-f]{6})', re.I),
}


@functools.lru_cache(maxsize=None)
def estado_de(repo, commit):
    """Separa lo guardado en un commit según el pedido al que pertenece."""
    archivos = {}
    for linea in git(repo, "ls-tree", "-r", commit).splitlines():
        datos, nombre = linea.split("\t")
        archivos[nombre] = datos.split()[2]
    partes = {
        "no guardar los contactos": archivos.pop("contactos.csv", None),
        "ignorar": archivos.pop(".gitignore", None),
        "el código del depósito": archivos.pop("acceso-deposito.txt", None),
    }
    colores, resto = [], []
    for nombre, patron in COLOR.items():
        archivos.pop(nombre, None)
        texto = leer(repo, commit, nombre)
        colores += [hallado[1].lower() for hallado in patron.findall(texto)]
        texto = patron.sub(r"\1", texto)
        if nombre == "nuevo.html":
            partes["la corrección"] = ETIQUETA_BIEN in texto
            texto = texto.replace(ETIQUETA_MAL, "").replace(ETIQUETA_BIEN, "")
            lista = re.search(r'<select id="sector".*?</select>', texto, re.S)
            partes["el sector nuevo"] = len(OPCION.findall(lista[0])) if lista else 0
            texto = OPCION.sub("", texto)
        resto.append(lineas(texto))
    partes["el color"] = tuple(colores)
    partes["otra cosa"] = (tuple(resto), tuple(sorted(archivos.items())))
    return partes


def ignorado(repo, nombre):
    """Que lo ignore el .gitignore guardado en main, no la configuración de tu usuario."""
    if git(repo, "cat-file", "-e", "main:.gitignore", falla=False) is None:
        return False
    regla = git(repo, "check-ignore", "-v", "--no-index", "--", nombre, falla=False)
    if not regla:
        return False
    origen, _, patron = regla.split("\t")[0].split(":", 2)
    return origen == ".gitignore" and not patron.startswith("!")


def revisar_arreglos():
    repo, inicio, informe = abrir("arreglos")
    azul, bordo = (COLOR_ANTES,) * 3, (COLOR_DESPUES,) * 3
    pasos = []
    for linea in git(repo, "log", "--reverse", "--topo-order", "--no-merges", "--format=%H%x09%P%x09%h %s", f"{inicio}..main").splitlines():
        commit, padre, titulo = linea.split("\t", 2)
        antes, despues = estado_de(repo, padre), estado_de(repo, commit)
        motivos = {parte for parte in despues if antes[parte] != despues[parte]}
        pasos.append((titulo, motivos, antes, despues))

    informe.ver(bool(pasos), f"commits tuyos en main, sin contar uniones: {len(pasos)}", "todavía no hay commits tuyos en main")
    for titulo, motivos, _, _ in pasos:
        junta = len(motivos) > 1 and not motivos <= {"ignorar", "el código del depósito"}
        if junta:
            informe.ver(False, "", f"«{titulo}» junta más de un motivo: {', '.join(sorted(motivos))}")
    final = estado_de(repo, "main")
    informe.ver(final["la corrección"], "la etiqueta «Sector» lleva a su campo", "en main, la etiqueta «Sector» no lleva a su campo")
    informe.ver(git(repo, "log", "--all", "--format=%h", "--", "contactos.csv") == "",
                "contactos.csv no está en ningún commit",
                "contactos.csv está en algún commit, aunque después lo hayas sacado. Mirá «Si algo falla» en la práctica")
    informe.ver(os.path.isfile(os.path.join(repo, "contactos.csv")) and ignorado(repo, "contactos.csv"),
                "contactos.csv sigue en tu carpeta y lo ignora el .gitignore guardado",
                "contactos.csv tiene que seguir en tu carpeta y estar en un .gitignore guardado en un commit")

    puesto = next((i for i, (_, m, a, d) in enumerate(pasos) if a["el color"] == azul and d["el color"] == bordo), None)
    if informe.ver(puesto is not None, "el color cambió entero en un solo commit",
                   "no hay un commit que cambie el color en los tres archivos a la vez: así, un solo git revert no lo deshace"):
        deshecho = any(a["el color"] == bordo and d["el color"] == azul for _, _, a, d in pasos[puesto + 1:])
        informe.ver(deshecho and final["el color"] == azul, "otro commit lo deshizo, y la historia muestra los dos",
                    "falta un commit posterior que devuelva el color en los tres archivos")

    informe.ver(final["el sector nuevo"] == 1, "el formulario ofrece el sector Terraza",
                "en main, la lista de sectores tiene que ofrecer Terraza una vez, como otra <option>")
    ramas = [r for r in git(repo, "for-each-ref", "--format=%(refname:short)", "refs/heads").split() if r != "main"]
    con_rama = any(estado_de(repo, r)["el sector nuevo"] and git(repo, "merge-base", "--is-ancestor", r, "main", falla=False) is not None for r in ramas)
    con_union = any(l.startswith("merge ") for l in (git(repo, "reflog", "show", "--format=%gs", "main", falla=False) or "").splitlines())
    informe.ver(con_rama or con_union, "llegó desde una rama unida a main", "no encuentro una rama unida a main con ese cambio")

    informe.ver(final["el código del depósito"] is None, "main ya no registra acceso-deposito.txt", "main todavía registra acceso-deposito.txt")
    informe.ver(os.path.isfile(os.path.join(repo, "acceso-deposito.txt")) and ignorado(repo, "acceso-deposito.txt"),
                "acceso-deposito.txt sigue en tu carpeta y lo ignora el .gitignore guardado",
                "acceso-deposito.txt tiene que seguir en tu carpeta y estar en un .gitignore guardado en un commit")
    informe.ver(final["otra cosa"] == estado_de(repo, inicio)["otra cosa"], "lo que nadie pidió cambiar está como al principio",
                "en main cambió algo que ningún pedido nombra. Comparalo con: git diff " + inicio[:7] + " main")
    informe.cerrar("arreglos")


def revisar_ludoteca():
    repo, inicio, informe = abrir("ludoteca")
    informe.ver(git(repo, "rev-list", "--count", f"{inicio}..main").strip() != "0", "hay al menos un commit tuyo", "todavía no hay commits tuyos en main")
    huella = hashlib.sha256(("desarrollo-03 " + lineas(leer(repo, "main", "cartelera.txt"))).encode("utf-8")).hexdigest()[:16]
    informe.ver(huella == CARTELERA_RESUELTA, "la cartelera quedó como se pidió",
                "la cartelera no quedó como se pidió. Comparala, línea por línea, con: git diff " + inicio[:7] + " main")
    archivos = git(repo, "ls-tree", "-r", "--name-only", "main").split("\n")
    informe.ver(archivos == ["cartelera.txt", ""], "no hay archivos de más", "en main hay otros archivos, además de la cartelera")
    informe.cerrar("ludoteca")


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    ordenes = {("preparar",): preparar, ("revisar", "arreglos"): revisar_arreglos, ("revisar", "ludoteca"): revisar_ludoteca}
    orden = ordenes.get(tuple(sys.argv[1:]))
    if not orden:
        salir(__doc__)
    orden()
