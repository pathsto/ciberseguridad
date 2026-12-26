"""Mantenimiento: arma la carpeta de un proyecto con las soluciones publicadas de las etapas 1 a 4.

Uso: python3 armar.py CARPETA_NUEVA [--idioma en]
Tiene las respuestas de esas etapas: no lo uses como referencia si estás haciendo el proyecto. Lo
usa probar.py para comprobar que una entrega hecha con ellas alcanza para empezar la etapa 5.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
LABS, CLASES = LAB.parent, LAB.parent.parent / "clases"
UNO, DOS, TRES, CUATRO = ("01-conocer-la-organizacion", "02-elegir-que-defender",
                          "03-defender-los-sistemas", "04-ponerle-limites-al-agente")
sys.path.insert(0, str(LABS / UNO))
import preparar  # noqa: E402


def bloques(clase, nombre, tipo, sufijo=""):
    """Los bloques de código de un texto de la clase, sin el margen de las listas."""
    texto = (CLASES / clase / f"{nombre}{sufijo}.md").read_text("utf-8")
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", b, flags=re.M) for margen, b in hallados]


def git(carpeta, *args, entrada=None):
    hecho = subprocess.run(
        ["git", "-c", "user.name=Prueba", "-c", "user.email=prueba@example.org", "-c",
         "commit.gpgsign=false", "-C", str(carpeta), *map(str, args)], input=entrada, text=True,
        encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if hecho.returncode:
        raise RuntimeError(f"git {' '.join(map(str, args))}: {hecho.stdout}")
    return hecho.stdout


def cambiar(archivo, viejo, nuevo):
    texto = archivo.read_text("utf-8")
    assert texto.count(viejo) == 1, f"{archivo.name}: {texto.count(viejo)} veces {viejo!r}"
    archivo.write_text(texto.replace(viejo, nuevo), "utf-8")


def escribir(carpeta, archivos):
    for nombre, texto in archivos.items():
        (carpeta / nombre).parent.mkdir(parents=True, exist_ok=True)
        (carpeta / nombre).write_text(texto, "utf-8")


def etapa_1(proyecto, sufijo):
    destino = proyecto / "etapa-1"
    shutil.copytree(LABS / UNO / "plantillas" / ("en" if sufijo else "es"), destino)
    tablas = bloques(UNO, "solucion-practica", "csv", sufijo)
    escribir(destino, dict(zip(("inventario.csv", "flechas.csv", "accesos.csv"), tablas)))
    escribir(destino, {"pruebas.txt": "salidas\n", "uso-normal.txt": "salidas\n"})


def etapa_2(proyecto, sufijo):
    destino = proyecto / "etapa-2"
    shutil.copytree(LABS / DOS / "plantillas" / ("en" if sufijo else "es"), destino)
    tablas = bloques(DOS, "solucion-practica", "csv", sufijo)
    escribir(destino, dict(zip(("escenarios.csv", "plan.csv", "decisiones.csv"), tablas)))
    escribir(destino, {"plan.md": bloques(DOS, "solucion-practica", "md", sufijo)[0]})
    shutil.copy(LABS / DOS / f"ficha{sufijo}.md", destino / "ficha.md")


def etapa_3(proyecto, sufijo):
    destino = proyecto / "etapa-3"
    shutil.copytree(LABS / TRES / "plantillas" / ("en" if sufijo else "es"), destino)
    for nombre in ("caso.py", "comparar.py"):
        shutil.copy(LABS / TRES / nombre, destino)
    tabla, aparte = bloques(TRES, "solucion-practica", "csv", sufijo)
    escribir(destino, {"pruebas.py": bloques(TRES, "solucion-practica", "python", sufijo)[0],
                       "pruebas.csv": tabla, "sin-comprobar.csv": aparte})
    decisiones = bloques(TRES, "solucion-practica", "md", sufijo)
    escribir(destino / "decisiones", {f"{n}.md": t for n, t in zip(
        ("permisos", "web", "copias", "secreto"), decisiones, strict=True)})
    for cambio in bloques(TRES, "solucion-practica", "diff"):
        git(proyecto, "apply", "-", entrada=cambio)


def etapa_4(proyecto, sufijo):
    percha, destino = proyecto / "percha", proyecto / "etapa-4"
    for archivo in (LABS / CUATRO / "plantillas/agente").glob("*.py"):
        shutil.copy(archivo, percha / "agente")
    shutil.copy(LABS / CUATRO / "plantillas/nadia.py", percha)
    limites, aprobar = bloques(CUATRO, "solucion-practica", "python")
    escribir(percha, {"agente/limites.py": limites})
    pendientes = percha / "agente/pendientes.py"
    texto = pendientes.read_text("utf-8")
    pendientes.write_text(texto[:texto.index("def aprobar(")] + aprobar.strip() + "\n\n\n"
                          + texto[texto.index("def main("):], "utf-8")
    for parte in re.split(r"^--- ", bloques(CUATRO, "solucion-practica", "diff")[0],
                          flags=re.M)[1:]:
        archivo, _, cambiados = parte.partition("\n")
        viejo, nuevo = ("".join(r[1:] for r in cambiados.splitlines(True) if r[0] == signo)
                        for signo in "-+")
        cambiar(percha / archivo, viejo, nuevo)
    tablas = bloques(CUATRO, "solucion-practica", "csv", sufijo)
    escribir(destino, dict(zip(("herramientas.csv", "resultados.csv"), tablas, strict=True)))
    escribir(destino, {"explicacion.md": bloques(CUATRO, "solucion-practica", "md", sufijo)[0]})
    escribir(destino / "guiones", {f"{n}.json": t for n, t in zip(
        ("09-cambio-de-prenda", "10-prenda-ocupada"),
        bloques(CUATRO, "solucion-practica", "json", sufijo), strict=True)})


def armar(proyecto, sufijo="", numero=27):
    """La carpeta que tiene quien terminó la etapa 4, con un commit por etapa."""
    proyecto = Path(proyecto)
    proyecto.mkdir(parents=True)
    git(proyecto, "init", "-q")
    (proyecto / ".gitignore").write_text("__pycache__/\ninicial/\nvistazo/\nsecreto.txt\n", "utf-8")
    preparar.armar(numero, proyecto / "percha")
    for etapa in (etapa_1, etapa_2, etapa_3, etapa_4):
        etapa(proyecto, sufijo)
        git(proyecto, "add", ".")
        git(proyecto, "commit", "-q", "-m", etapa.__name__)
    return proyecto


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        sys.exit(__doc__)
    armar(sys.argv[1], ".en" if sys.argv[2:] == ["--idioma", "en"] else "")
