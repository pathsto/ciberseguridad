"""Prueba tu detector con renglones de muestra.

Uso:
  python3 medir.py lineas    muestra los renglones, sin decir cuáles son secretos
  python3 medir.py           compara tu detector con las muestras que viste
  python3 medir.py nuevas    lo mismo, con muestras que no viste
"""
import json
import sys
from pathlib import Path

from detector import sospechosa


def main(orden="vistas"):
    muestras = json.loads((Path(__file__).resolve().parent / "muestras.json").read_text("utf-8"))
    if orden == "lineas":
        for numero, (renglon, _) in enumerate(muestras["vistas"], 1):
            print(f"{numero:2} {renglon}")
        return
    de_mas = escapan = 0
    for numero, (renglon, secreto) in enumerate(muestras[orden], 1):
        dijo = bool(sospechosa(renglon))
        de_mas += dijo and not secreto
        escapan += secreto and not dijo
        juicio = "bien     " if dijo == secreto else "de más   " if dijo else "se escapa"
        print(f"{numero:2} {juicio} {renglon}")
    print(f"De más: {de_mas}. Se escapan: {escapan}. Secretos: {sum(s for _, s in muestras[orden])} "
          f"de {len(muestras[orden])} renglones.")


if __name__ == "__main__":
    orden = sys.argv[1] if len(sys.argv) > 1 else "vistas"
    main(orden) if orden in ("lineas", "vistas", "nuevas") else print(__doc__)
