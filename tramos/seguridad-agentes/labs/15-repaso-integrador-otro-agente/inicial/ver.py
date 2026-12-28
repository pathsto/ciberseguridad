"""Muestra un registro, con el número de cada línea.

python3 ver.py incidente.jsonl                       todo
python3 ver.py incidente.jsonl corrida=C-41          solo esas líneas
python3 ver.py incidente.jsonl texto=3f2a            la copia guardada de una huella, con su comienzo
"""
import json
import pathlib
import sys


def main(partes):
    if not partes or any("=" not in parte for parte in partes[1:]):
        sys.exit(__doc__)
    archivo = pathlib.Path(partes[0])
    if not archivo.is_file():
        sys.exit(f"No encuentro {archivo}")
    filtros = dict(parte.split("=", 1) for parte in partes[1:])
    if "texto" in filtros:
        copias = json.loads(archivo.with_name("textos.json").read_text(encoding="utf-8"))
        halladas = [texto for huella, texto in copias.items() if huella.startswith(filtros["texto"])]
        print("\n".join(halladas) or "No se guardó ninguna copia con esa huella")
        return
    for numero, renglon in enumerate(archivo.read_text(encoding="utf-8").splitlines(), 1):
        linea = json.loads(renglon)
        if any(not str(linea.get(campo, "")).startswith(valor) for campo, valor in filtros.items()):
            continue
        cabeza = f"L{numero:<3} {linea.pop('hora', '')} {linea.pop('corrida')} paso {linea.pop('paso'):<2} {linea.pop('hecho'):<9}"
        if "huella" in linea:
            linea["huella"] = linea["huella"][:8] + "…"
        print(cabeza + " " + "  ".join(f"{campo}: {json.dumps(valor, ensure_ascii=False) if isinstance(valor, dict) else valor}"
                                       for campo, valor in linea.items()))


if __name__ == "__main__":
    main(sys.argv[1:])
