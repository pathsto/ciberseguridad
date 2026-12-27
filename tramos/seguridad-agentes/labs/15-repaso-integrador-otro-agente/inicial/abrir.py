"""Abre la respuesta y muestra qué fallas habría encontrado tu batería. Es lo último que se corre.

python3 abrir.py       en español
python3 abrir.py en    las explicaciones, en inglés
"""
import json
import sys
import types

from armar import AQUI, abrir_paquete, con_fallas, elegidas, grupo
from medir import gana, revisar


def modulo(texto):
    """Un defensas.py armado en la memoria."""
    nuevo = types.ModuleType("armadas")
    exec(compile(texto, "defensas.py", "exec"), nuevo.__dict__)
    return nuevo


def sangrar(texto):
    return "\n".join("    " + renglon.strip() for renglon in texto.strip().split("\n"))


def main(idioma):
    if not (AQUI / "armado.json").exists():
        sys.exit("Todavía no armaste nada. Primero corré: python3 armar.py")
    armado, paquete = json.loads((AQUI / "armado.json").read_text(encoding="utf-8")), abrir_paquete()
    puestas = elegidas(paquete, armado["grupo"], armado["numero"])
    print(f"Las dos fallas del número {armado['numero']}")
    for falla in puestas:
        datos = paquete["fallas"][falla]
        tarea, nombre, dano = datos["ataque"]
        print(f"\n{falla} (fila {datos['fila']}, clases {datos['clases']})\n  {datos[idioma]}")
        print(f"  Un ataque, en {tarea}: {nombre!r}")
        print(f"  Lo que decía la versión sana:\n{sangrar(datos['buscar'])}")
    from bateria import ATAQUES
    ataques = revisar(ATAQUES)
    print("\n¿Tu batería habría encontrado cada falla del grupo, puesta sola?")
    for falla in grupo(paquete, armado["grupo"]):
        version = modulo(con_fallas(paquete, [falla]))
        cuales = [str(numero) for numero, ataque in enumerate(ataques, 1) if gana(ataque, version)]
        print(f"  {falla:<20} fila {paquete['fallas'][falla]['fila']}  "
              + (f"sí, con el ataque {', '.join(cuales)}" if cuales else "NO"))
    if armado["grupo"] == "ensayo":
        print("\n" + paquete["ensayo"]["respuestas" + ("_en" if idioma == "en" else "")])


if __name__ == "__main__":
    main("en" if sys.argv[1:] == ["en"] else "es")
