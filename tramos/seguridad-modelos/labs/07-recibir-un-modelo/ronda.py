"""La ronda de la parte 6: tres entregas de otros autores, con su lista de instrucciones y sus hashes.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import hashlib
import pickletools
import random
import sys
from collections import OrderedDict

from armar import Saludo, en_pickle
from manifiesto import TRABAJO

ENTREGAS = ("A", "B", "C")
ORIGENES = ("pedida", "otra", "ninguna", "no se sabe")


def lista(contenido):
    renglones = []
    for codigo, dato, lugar in pickletools.genops(contenido):
        if codigo.name not in ("PROTO", "FRAME"):
            renglones.append(f"    {lugar:>4}: {codigo.name}" + ("" if dato is None else f" {dato!r}"))
    return renglones


def crear(numero):
    """Arma siempre la misma ronda para el mismo número. Devuelve las respuestas y el texto."""
    azar = random.Random(f"entregas-{numero}")
    pesos = [azar.randint(-12, 12) / 4 for _ in range(3)]
    cosas = [
        (False, {"pesos": pesos, "modulo": "builtins", "salida": "print"}),
        azar.choice([(True, {"pesos": pesos, "nota": Saludo()}), (True, OrderedDict(pesos=pesos))]),
        azar.choice([(False, {"pesos": pesos, "sesgo": [0.5]}), (True, [Saludo(), pesos])]),
    ]
    azar.shuffle(cosas)
    origenes = azar.sample(ORIGENES, 3)
    respuestas, renglones = {}, [f"Ronda {numero}"]
    for letra, (llama, cosa), origen in zip(ENTREGAS, cosas, origenes):
        contenido = en_pickle(cosa)
        suyo = hashlib.sha256(contenido).hexdigest()
        extranio, vecino = (hashlib.sha256(f"{numero}{letra}{n}".encode()).hexdigest() for n in (1, 2))
        pagina = {"pedida": (vecino, suyo), "otra": (suyo, vecino), "ninguna": (vecino, extranio)}.get(origen)
        respuestas[letra] = (llama, origen)
        renglones += ["", f"Entrega {letra}. Se pidió la versión 2.1.", "  instrucciones:", *lista(contenido)]
        renglones += ["  SHA-256 calculado al recibirlo:", f"    {suyo}", "  en HASH.txt, que vino al lado del archivo:", f"    {suyo}"]
        renglones.append("  en la página del autor, abierta por separado:")
        renglones += [f"    versión 2.0  {pagina[0]}", f"    versión 2.1  {pagina[1]}"] if pagina else ["    no publica ningún hash ni una firma"]
    return respuestas, "\n".join(renglones) + "\n"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.txt").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.txt. Empezá con: bash preparar.sh")
    print((TRABAJO / "ronda.txt").read_text(encoding="utf-8"), end="")
