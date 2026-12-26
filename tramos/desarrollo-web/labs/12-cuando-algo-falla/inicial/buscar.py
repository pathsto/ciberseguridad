"""Lee registro.jsonl. / Reads registro.jsonl.

    python buscar.py              un renglón por suceso / one line per event
    python buscar.py 1f0c9a2e     lo que tenga ese texto, completo / whatever has that text, in full
"""
import json
import sys
from pathlib import Path


def main(argumentos):
    archivo = Path(__file__).with_name("registro.jsonl")
    if not archivo.exists():
        print("Todavía no hay registro. / There's no log yet.")
        return 1
    hallados = 0
    with open(archivo, encoding="utf-8") as renglones:
        for renglon in renglones:
            suceso = json.loads(renglon)
            if not argumentos:
                resto = [f"{campo}={valor}" for campo, valor in suceso.items()
                         if campo not in ("hora", "nivel", "suceso", "error")]
                print(suceso["hora"][11:19], suceso["nivel"], suceso["suceso"], *resto, sep=" | ")
            elif argumentos[0] in renglon:
                hallados += 1
                for campo, valor in suceso.items():
                    print(f"{campo}: {valor}".rstrip())
                print()
    if argumentos and not hallados:
        print("Nada con ese texto. / Nothing with that text.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
