"""Pasa los casos de mis_pruebas.json por tus reglas. Uso: python3 correr_pruebas.py"""
import pathlib
import sys

from leer import abrir
from revisar import contestar

AQUI = pathlib.Path(__file__).resolve().parent


def armar(caso):
    """Un cambio como los de un plan, a partir de un caso corto."""
    return {
        "address": caso["type"] + ".prueba",
        "type": caso["type"],
        "change": {"actions": caso["actions"], "after": caso.get("after"), "after_unknown": caso.get("after_unknown", {})},
    }


def main():
    try:
        casos, excepciones = abrir(AQUI / "mis_pruebas.json"), abrir(AQUI / "excepciones.json")
    except (OSError, ValueError) as error:
        sys.exit(f"No se puede leer: {error}")
    for numero, caso in enumerate(casos, 1):
        try:
            dicho, espero = contestar(armar(caso), excepciones)[caso["regla"]] or "sin completar", caso["espero"]
        except (KeyError, TypeError, AttributeError) as error:
            print(f"FALLA  {numero}. No se entiende el caso: falta un campo o tiene otra forma ({type(error).__name__}: {error})")
            continue
        bien = dicho == espero
        print(f"{'bien ' if bien else 'FALLA'}  {numero}. {caso['regla']}: esperabas «{espero}» y contestó «{dicho}»")


if __name__ == "__main__":
    main()
