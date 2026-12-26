"""Vuelve a pasar los tres días con tus decisiones.

python3 repasar.py decisiones.csv

decisiones.csv tiene un renglón por regla:
  regla,aviso,agrupa,calla
  aviso:  interrumpir, horario o retirar
  agrupa: sí o no
  calla:  los id que tu corrección deja callados, separados por espacios. Puede ir vacío
"""
import csv
import sys
from datetime import datetime, timedelta

LIMITE = 2
FORMA = "%Y-%m-%dT%H:%M:%SZ"


def turno(hora):
    """El turno en que cae una hora: de 08:00 a 20:00 es día; el resto, noche."""
    if 8 <= hora.hour < 20:
        return f"{hora:%d/%m} día"
    return f"{hora - timedelta(hours=8):%d/%m} noche"


def lectura(hora):
    """La próxima vez que alguien lee la lista: a las 10:00 o a las 17:00."""
    for dias in (0, 1):
        for reloj in (10, 17):
            cuando = (hora + timedelta(days=dias)).replace(hour=reloj, minute=0, second=0)
            if cuando >= hora:
                return cuando


def leer(nombre):
    with open(nombre, encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def main(nombre):
    alertas = leer("alertas.csv")
    for a in alertas:
        a["hora"] = datetime.strptime(a["hora"], FORMA)
    decisiones = {d["regla"]: d for d in leer(nombre)}
    turnos = {turno(datetime(2027, 9, 6, 8) + timedelta(hours=12 * n)): [] for n in range(6)}
    visto, sonaron = {}, set()
    for a in alertas:
        d = decisiones.get(a["regla"])
        if d is None:
            sys.exit(f"Falta la regla {a['regla']}")
        if d["aviso"] not in ("interrumpir", "horario", "retirar") or d["agrupa"] not in ("sí", "no"):
            sys.exit(f"No entiendo la decisión de {a['regla']}")
        if d["aviso"] == "retirar" or a["id"] in d["calla"].split():
            continue
        if d["aviso"] == "horario":
            visto[a["id"]] = lectura(a["hora"])
            continue
        clave = (a["regla"], a["identidad"], a["equipo"], turno(a["hora"]))
        if d["agrupa"] == "sí" and clave in sonaron:
            continue
        sonaron.add(clave)
        turnos[turno(a["hora"])].append(a["id"])
        visto[a["id"]] = a["hora"]
    for nombre_turno, ids in turnos.items():
        print(f"{nombre_turno:12} {len(ids)} {'PASA EL LÍMITE' if len(ids) > LIMITE else 'bien':15} {' '.join(ids)}")
    for x in leer("despues.csv"):
        horas = [visto[i] for i in x["alertas"].split() if i in visto]
        tope = datetime.strptime(x["habia_que_verlo_antes_de"], FORMA)
        if not horas:
            print(x["caso"], "SE PIERDE: ningún aviso")
        else:
            print(x["caso"], f"se ve el {min(horas):%d/%m a las %H:%M}", "a tiempo" if min(horas) < tope else "TARDE")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 repasar.py decisiones.csv")
    main(sys.argv[1])
