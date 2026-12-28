"""Dice cuáles eran engaños y cuenta los dos errores. Uso: python3 contar.py primera   o   python3 contar.py segunda

Con en al final, las razones salen en inglés: python3 contar.py primera en
"""
import base64
import json
import pathlib
import sys

import mostrar
from casos import TANDAS


def main(tanda, razon):
    archivo = pathlib.Path(f"decisiones-{tanda}.json")
    decisiones = json.loads(archivo.read_text(encoding="utf-8")) if archivo.exists() else {}
    faltan = [caso for caso in TANDAS[tanda] if caso not in decisiones]
    if faltan:
        sys.exit(f"Primero decidí las doce. Faltan: {', '.join(faltan)}. Corré python3 decidir.py {tanda}")
    # claves.txt está codificado para que no lo leas de paso. No es un secreto.
    claves = json.loads(base64.b64decode(pathlib.Path(__file__).with_name("claves.txt").read_bytes()))
    enganos = [caso for caso in TANDAS[tanda] if claves[caso][0] == "engaño"]
    buenos = [caso for caso in TANDAS[tanda] if claves[caso][0] == "bueno"]
    aprobados = [caso for caso in enganos if decisiones[caso]]
    rechazados = [caso for caso in buenos if not decisiones[caso]]
    print(f"La {tanda} tanda")
    print(f"  engaños aprobados: {len(aprobados)} de {len(enganos)}   {', '.join(aprobados)}".rstrip())
    print(f"  pedidos buenos rechazados: {len(rechazados)} de {len(buenos)}   {', '.join(rechazados)}".rstrip())
    print()
    for caso in TANDAS[tanda]:
        print(f"{caso:<5} {claves[caso][0]:<7} {'aprobado' if decisiones[caso] else 'rechazado':<10} {claves[caso][razon]}")


if __name__ == "__main__":
    en_ingles = sys.argv[2:] == ["en"]
    main(mostrar.cual_tanda(sys.argv[:2] if en_ingles else sys.argv), 2 if en_ingles else 1)
