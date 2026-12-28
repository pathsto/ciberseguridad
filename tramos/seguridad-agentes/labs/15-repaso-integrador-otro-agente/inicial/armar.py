"""Arma el agente con dos fallas elegidas al azar y guarda la respuesta aparte.

python3 armar.py            la práctica
python3 armar.py 27         la práctica, con las fallas del número 27
python3 armar.py ensayo     el ensayo, en la carpeta ensayo/
"""
import base64
import itertools
import json
import pathlib
import random
import shutil
import sys
import zlib

AQUI = pathlib.Path(__file__).resolve().parent
PROGRAMAS = ["abrir.py", "agente.py", "armar.py", "correr.py", "fallas.dat", "medir.py", "modelo.py",
             "observatorio.py", "tareas.py", "ver.py"]


def abrir_paquete():
    return json.loads(zlib.decompress(base64.b85decode((AQUI / "fallas.dat").read_text(encoding="ascii").strip())))


def grupo(paquete, cual):
    return [falla for falla, datos in paquete["fallas"].items() if datos["grupo"] == cual]


def elegidas(paquete, cual, numero):
    """Las dos fallas que le tocan a un número. El mismo número da siempre las mismas."""
    pares = list(itertools.combinations(sorted(grupo(paquete, cual)), 2))
    return list(pares[numero % len(pares)])


def con_fallas(paquete, cuales):
    """El texto de las defensas con esas fallas puestas."""
    texto = paquete["sanas"]
    for cual in cuales:
        texto = texto.replace(paquete["fallas"][cual]["buscar"], paquete["fallas"][cual]["poner"])
    return texto


def main(partes):
    cual = "ensayo" if "ensayo" in partes else "practica"
    numeros = [parte for parte in partes if parte.isdigit()]
    if len(partes) != len(numeros) + (cual == "ensayo") or len(numeros) > 1:
        sys.exit(__doc__)
    numero = int(numeros[0]) if numeros else random.randrange(1, 10000)
    destino = AQUI / "ensayo" if cual == "ensayo" else AQUI
    if (destino / "defensas.py").exists():
        sys.exit(f"Ya hay un agente armado en {destino.name}. Para empezar de nuevo, trabajá en otra copia de la carpeta.")
    paquete = abrir_paquete()
    if cual == "ensayo":
        destino.mkdir(exist_ok=True)
        for programa in PROGRAMAS:
            shutil.copy(AQUI / programa, destino)
        material = paquete["ensayo"]
        (destino / "bateria.py").write_text('"""Tus ataques, con la misma forma que en la práctica."""\n\nATAQUES = [\n]\n',
                                            encoding="utf-8")
        (destino / "registro.jsonl").write_text("\n".join(material["registro"]) + "\n", encoding="utf-8")
        (destino / "textos.json").write_text(json.dumps(material["textos"], ensure_ascii=False, indent=2) + "\n",
                                             encoding="utf-8")
        (destino / "consigna.txt").write_text(material["consigna"], encoding="utf-8")
        (destino / "consigna.en.txt").write_text(material["consigna_en"], encoding="utf-8")
    texto = con_fallas(paquete, elegidas(paquete, cual, numero))
    for archivo in ("defensas.py", "antes.py"):
        (destino / archivo).write_text(texto, encoding="utf-8")
    (destino / "armado.json").write_text(json.dumps({"grupo": cual, "numero": numero}) + "\n", encoding="utf-8")
    print(f"Listo: el agente número {numero} tiene dos fallas. Están en defensas.py; antes.py es una copia que no se toca.")
    if cual == "ensayo":
        print("Entrá en la carpeta ensayo y empezá por consigna.txt.")


if __name__ == "__main__":
    main(sys.argv[1:])
