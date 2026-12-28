"""Comprueba el MAC de cada nota. Con una nota, muestra qué pasa si alguien le cambia el texto. No se toca."""
import hashlib
import hmac
import json
import pathlib
import sys

NOTAS = pathlib.Path(__file__).resolve().parent / "notas.json"
CLAVE = b"clave inventada para la clase 13"  # a la vista porque es un ejercicio: el agente nunca tendría que verla


def mac(nota):
    """Un MAC de todos los campos de la nota, menos el propio MAC."""
    campos = {clave: valor for clave, valor in nota.items() if clave != "mac"}
    texto = json.dumps(campos, ensure_ascii=False, sort_keys=True)
    return hmac.new(CLAVE, texto.encode("utf-8"), hashlib.sha256).hexdigest()


def revisar(nota):
    return "válido" if hmac.compare_digest(mac(nota), nota["mac"]) else "NO COINCIDE"


if __name__ == "__main__":
    notas = {nota["id"]: nota for nota in json.loads(NOTAS.read_text(encoding="utf-8"))}
    if len(sys.argv) == 1:
        for numero in range(1, len(notas) + 1):
            print(f"N-{numero:<3} MAC {revisar(notas[f'N-{numero}'])}")
    elif len(sys.argv) == 2 and sys.argv[1] in notas:
        nota = notas[sys.argv[1]]
        print(f"{nota['id']}, como se guardó: MAC {revisar(nota)}\n  {nota['texto']}")
        otra = {**nota, "texto": nota["texto"] + " Urgente."}
        print(f"{nota['id']}, con una palabra más: MAC {revisar(otra)}\n  {otra['texto']}")
    else:
        sys.exit("Uso: python3 sello.py o python3 sello.py NOTA")
