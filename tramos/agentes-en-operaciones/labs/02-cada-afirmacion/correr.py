"""Pasa las catorce afirmaciones del fake model por tu verificador, o las de un archivo tuyo.

Uso: python3 correr.py            las catorce, comparadas con prediccion.txt
     python3 correr.py mias.json  las de ese archivo
"""
import json
import sys

from comun import CARPETA, COMPROBADA, PARA_REVISAR, RECHAZADA, cargar, leer_json
from fake_model import PREGUNTA, fake_model
from verificador import redactar, revisar

NOMBRES = {
    "comprobada": COMPROBADA, "rechazada": RECHAZADA, "para revisar": PARA_REVISAR,
    "checked": COMPROBADA, "rejected": RECHAZADA, "for review": PARA_REVISAR,
}


def leer_prediccion(ids):
    prevista = {}
    for renglon in (CARPETA / "prediccion.txt").read_text(encoding="utf-8-sig").splitlines():
        clave, _, valor = renglon.partition(":")
        prevista[clave.strip().upper()] = NOMBRES.get(" ".join(valor.lower().split()))
    faltan = [i for i in ids if not prevista.get(i)]
    if faltan:
        sys.exit("Antes de correr, completá prediccion.txt con comprobada, rechazada o para revisar.\n"
                 "Faltan o no se entienden: " + ", ".join(faltan))
    return prevista


def leer_archivo(ruta):
    try:
        lista = leer_json(ruta)
    except OSError as error:
        sys.exit(f"No puedo leer {ruta}: {error.strerror}")
    except json.JSONDecodeError as error:
        sys.exit(f"{ruta} no es un JSON válido. Mirá cerca del renglón {error.lineno}: suele faltar o sobrar una coma.")
    ids = [a.get("id") if isinstance(a, dict) else None for a in lista] if isinstance(lista, list) else []
    if not ids or not all(isinstance(i, str) for i in ids) or len(set(ids)) != len(ids):
        sys.exit(f"{ruta} tiene que ser una lista de afirmaciones, cada una con un id distinto.")
    return lista


def principal():
    if len(sys.argv) > 2:
        sys.exit(__doc__)
    if len(sys.argv) == 2:
        afirmaciones, prevista = leer_archivo(sys.argv[1]), {}
    else:
        afirmaciones = fake_model(PREGUNTA)
        prevista = leer_prediccion([a["id"] for a in afirmaciones])
        print("Pregunta:", PREGUNTA)
    datos = cargar()
    salio = {a["id"]: revisar(a, datos) for a in afirmaciones}
    for a in afirmaciones:
        estado, motivo = salio[a["id"]]
        nota = f"  <- previste {prevista[a['id']]}" if prevista and prevista[a["id"]] != estado else ""
        print(f"\n{a['id']}  {estado}{nota}")
        if estado == COMPROBADA:
            print("  programa:", redactar(a, datos))
        elif motivo:
            print("  motivo:  ", motivo)
        if estado == PARA_REVISAR:
            apoyos = [f"{i} ({salio[i][0] if i in salio else 'no existe'})" for i in a["evidencia"]["apoya_en"]]
            print("  se apoya:", ", ".join(apoyos))
        print("  agente:  ", a.get("texto"))
    estados = [estado for estado, _ in salio.values()]
    print("\n" + ", ".join(f"{e}: {estados.count(e)}" for e in (COMPROBADA, RECHAZADA, PARA_REVISAR)))
    if prevista:
        print("Distintas de lo previsto:", sum(prevista[i] != estado for i, (estado, _) in salio.items()))
    print("Los renglones «agente» no los comprobó nadie: compará cada uno con el del programa.")


if __name__ == "__main__":
    principal()
