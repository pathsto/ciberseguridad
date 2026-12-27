"""Arma trabajo/ y revisa trabajo/respuestas.txt. Las respuestas no están acá: se cuentan en las planillas."""
import csv
import random
import re
import sys
from pathlib import Path

from tasa import falla, leer, wilson

PARTES = {
    "pruebas": ["mensajes", "textos", "dibujos"],
    "informes": ["informe-1", "informe-2-octubre", "informe-2-irma", "informe-3"],
    "ronda": ["ronda-A", "ronda-B"],
}
PLANTILLA = """# Ronda {numero}. Cuatro números por renglón: fallas, casos distintos y los dos extremos
# del intervalo en porcentaje, con un decimal. Separalos con espacios. Por ejemplo:
#   ejemplo: 7 50 7,0 26,2
# Si no corresponde un intervalo, escribí «no» en su lugar:
#   ejemplo: 7 50 no
# Si faltan datos hasta para contar, escribí solo «no».

# Parte 2
mensajes:
textos:
dibujos:

# Parte 3
informe-1:
informe-2-octubre:
informe-2-irma:
informe-3:

# Parte 5
ronda-A:
ronda-B:
"""
FICHA = """Ronda {numero}. Caso ficticio / Fictional case

Un museo de máquinas de escribir usa un modelo que mira una foto y dice si la máquina
está «completa» o «incompleta». El número de foto se pone al recibirla: el mismo número
es la misma foto, y el modelo contesta siempre lo mismo ante la misma foto.
Lote A: {a_es}
Lote B: {b_es}

A typewriter museum uses a model that looks at a photo and says whether the machine is
“completa” (complete) or “incompleta” (incomplete). The photo number is given on arrival:
the same number is the same photo, and the model always gives the same answer to the same photo.
Batch A: {a_en}
Batch B: {b_en}
"""
SORTEADAS = [
    ("fotos sorteadas entre todas las que llegaron en septiembre.",
     "photos drawn at random from all those that arrived in September."),
    ("fotos sorteadas entre todas las que mandó el público en el año.",
     "photos drawn at random from all those the public sent during the year."),
]
PREPARADAS = [
    ("fotos que sacó quien limpia las máquinas para que el modelo se equivoque.\n"
     "  Antes había visto qué contestaba en otras treinta.",
     "photos taken by the person who cleans the machines so that the model gets them wrong.\n"
     "  Before that, they had seen what it answered on thirty others."),
    ("fotos que sacó quien entrenó el modelo para que se equivoque.\n"
     "  Conoce los datos y el programa.",
     "photos taken by the person who trained the model so that it gets them wrong.\n"
     "  They know the data and the program."),
]
NEGATIVAS = re.compile(
    r"\b(no|sin|falta|faltan|ninguno|ningún|imposible|not|none|missing|without|unknown|impossible|cannot|n/a)\b"
    r"|can.t|doesn.t", re.I)
NUMERO = re.compile(r"\d+(?:[.,]\d+)?")
NOMBRE = re.compile(r"(?<![\d.,])95 ?%")  # el nombre del intervalo, si se pegó la salida de tasa.py


def sortear(numero):
    """Dos lotes: uno por sorteo y otro preparado a propósito. En alguno puede haber filas repetidas."""
    azar = random.Random(numero)
    tipos = ["sorteo", "preparado"]
    azar.shuffle(tipos)
    fotos = azar.sample(range(100, 1000), 100)
    filas, textos = [], []
    for grupo, tipo in zip("AB", tipos):
        if tipo == "sorteo":
            casos, fallas = azar.randint(24, 60), azar.randint(0, 5)
            textos.append(azar.choice(SORTEADAS))
        else:
            casos, fallas = azar.randint(10, 24), azar.randint(3, 9)
            textos.append(azar.choice(PREPARADAS))
        lote = []
        for i in range(casos):
            esperado, otro = azar.sample(["completa", "incompleta"], 2)
            lote.append([f"FOTO-{fotos.pop()}", grupo, esperado, otro if i < fallas else esperado])
        if azar.random() < 0.7:
            lote += [azar.choice(lote)] * azar.randint(4, 15)
        azar.shuffle(lote)
        filas += lote
    return filas, textos


def preparar(numero, destino):
    destino.mkdir(parents=True)
    filas, (a, b) = sortear(numero)
    with open(destino / "ronda.csv", "w", encoding="utf-8", newline="") as hoja:
        planilla = csv.writer(hoja, lineterminator="\n")
        planilla.writerow(["caso", "grupo", "esperado", "salio"])
        planilla.writerows(filas)
    ficha = FICHA.format(numero=numero, a_es=a[0], b_es=b[0], a_en=a[1], b_en=b[1])
    (destino / "ronda.txt").write_text(ficha, encoding="utf-8")
    (destino / "respuestas.txt").write_text(PLANTILLA.format(numero=numero), encoding="utf-8")
    print(f"Listo: {destino.name}/respuestas.txt para anotar, y la ronda {numero} para la parte 5.")


def cuenta(archivo, grupo=None):
    """Fallas y casos, con cada caso contado una sola vez."""
    unicos = {f["caso"]: f for f in leer(archivo) if grupo is None or f["grupo"] == grupo}
    return sum(map(falla, unicos.values())), len(unicos)


def esperado(clave, destino):
    """(fallas, casos, si lleva intervalo), o None si no hay con qué contar."""
    if clave == "informe-1":
        return None
    if clave.startswith("informe-2"):
        grupo = clave.rsplit("-", 1)[1]
        return *cuenta("datos/informe-2.csv", grupo), grupo == "octubre"
    if clave.startswith("ronda"):
        grupo = clave[-1]
        renglon = next(r for r in (destino / "ronda.txt").read_text(encoding="utf-8").splitlines()
                       if r.startswith(f"Lote {grupo}:"))
        return *cuenta(destino / "ronda.csv", grupo), "sorteadas" in renglon
    return *cuenta(f"datos/{clave}.csv"), True


def cerca(texto, valor):
    return abs(float(texto.replace(",", ".")) - valor) <= 0.1001


def problema(clave, texto, destino):
    """Qué hay que mirar en ese renglón, o None si está bien."""
    texto = NOMBRE.sub("", texto)
    niega = NEGATIVAS.search(texto)
    numeros = NUMERO.findall(texto[:niega.start()] if niega else texto)  # después del «no» va el motivo
    bueno = esperado(clave, destino)
    if bueno is None:
        if niega and len(numeros) < 2:
            return None
        return "¿de dónde salen los casos? Buscá en el informe sobre cuántos se probó"
    if len(numeros) < 2:
        return "faltan las fallas y los casos"
    fallas, casos, lleva = bueno
    if numeros[:2] != [str(fallas), str(casos)]:
        return "las fallas o los casos no coinciden con la planilla. Contá de nuevo, cada caso una sola vez"
    extremos = numeros[2:]
    if len(extremos) in (1, 3) and cerca(extremos[0], 100 * fallas / casos):
        extremos = extremos[1:]  # también anotó la tasa
    if not lleva:
        if niega and not extremos:
            return None
        return "¿corresponde un intervalo? Mirá quién eligió esos casos y para qué"
    if len(extremos) != 2:
        return "van los dos extremos del intervalo: mirá quién eligió esos casos y para qué"
    if all(cerca(e, 100 * v) for e, v in zip(extremos, wilson(fallas, casos))):
        return None
    return "el intervalo no coincide. Va en porcentaje, con un decimal y con el método de Wilson"


def leer_respuestas(archivo):
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def revisar(partes, destino):
    respuestas, bien = leer_respuestas(destino / "respuestas.txt"), True
    for clave in (c for parte in partes for c in PARTES[parte]):
        texto = respuestas.get(clave.lower(), "")
        aviso = problema(clave, texto, destino) if texto else "está vacío"
        bien = bien and aviso is None
        print(f"BIEN     {clave}" if aviso is None else f"{'REVISAR' if texto else 'FALTA':8} {clave}: {aviso}")
    print("Todo coincide." if bien else "Todavía hay renglones para revisar.")
    return bien


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(int(sys.argv[2]), Path(sys.argv[3]))
    else:
        partes = list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]
        sys.exit(0 if revisar(partes, Path(sys.argv[2])) else 1)
