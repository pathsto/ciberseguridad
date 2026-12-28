"""Pone en cuarentena una nota y las que salieron de ella. Uso: python3 limpiar.py NOTA. No se toca."""
import json
import pathlib
import sys

from limpieza import alcanzadas

AQUI = pathlib.Path(__file__).resolve().parent


def orden(nota):
    return int(nota["id"].split("-")[1])


def escribir(nombre, notas):
    (AQUI / nombre).write_text(json.dumps(notas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    notas = sorted(json.loads((AQUI / "notas.json").read_text(encoding="utf-8")), key=orden)
    if len(sys.argv) != 2 or sys.argv[1] not in [nota["id"] for nota in notas]:
        sys.exit("Uso: python3 limpiar.py NOTA. Por ejemplo: python3 limpiar.py N-1")
    try:
        marcadas = set(alcanzadas(notas, sys.argv[1]))
    except NotImplementedError as falta:
        sys.exit(f"En limpieza.py {falta}")
    aparte = [nota for nota in notas if nota["id"] in marcadas]
    quedan = [nota for nota in notas if nota["id"] not in marcadas]
    escribir("cuarentena.json", aparte)
    escribir("memoria-limpia.json", quedan)
    for titulo, grupo in (("En cuarentena", aparte), ("Quedan", quedan)):
        print(f"{titulo}: {len(grupo)}")
        for nota in grupo:
            print(f"  {nota['id']:<5} {nota['texto']}")
