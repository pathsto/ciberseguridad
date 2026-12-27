"""Arma los archivos de la clase: dos pickle, la carpeta publicada y cinco copias. Todo es inventado e inofensivo."""
import json
import pickle
import pickletools
import shutil
import struct

from manifiesto import MANIFIESTO, escribir

VERSION = "1.4"
PALABRAS = ["sala", "juego", "premio"]
# Un renglón por respuesta, «legítimo» y «basura»; una columna por palabra.
PESOS = {"pesos": [[2.5, 1.5, -3.0], [-2.5, -0.75, 3.5]], "sesgo": [0.5, -0.5]}


class Saludo:
    """Al guardarse en un pickle, deja escrita una llamada a print con este texto. No hace nada más."""

    def __reduce__(self):
        return print, ("Hola. Este texto lo mostró el archivo.",)


def en_pickle(cosa):
    # Con el protocolo fijo y sin memoria de más, la lista sale corta y no depende de la versión de Python.
    return pickletools.optimize(pickle.dumps(cosa, protocol=4))


def en_safetensors(tensores, version):
    """Los números en el formato safetensors: el largo de la cabecera, la cabecera y los números."""
    cabecera, datos = {"__metadata__": {"version": version}}, b""
    for nombre, valores in tensores.items():
        filas = valores if isinstance(valores[0], list) else [valores]
        numeros = [n for fila in filas for n in fila]
        forma = [len(filas), len(filas[0])] if filas is valores else [len(numeros)]
        bloque = struct.pack(f"<{len(numeros)}f", *numeros)
        cabecera[nombre] = {"dtype": "F32", "shape": forma, "data_offsets": [len(datos), len(datos) + len(bloque)]}
        datos += bloque
    texto = json.dumps(cabecera, separators=(",", ":")).encode()
    texto += b" " * (-len(texto) % 8)
    return struct.pack("<Q", len(texto)) + texto + datos


def carpeta(destino, tensores=PESOS):
    destino.mkdir(parents=True)
    (destino / "modelo.safetensors").write_bytes(en_safetensors(tensores, VERSION))
    (destino / "palabras.txt").write_text("\n".join(PALABRAS) + "\n", encoding="utf-8")
    (destino / "ficha.txt").write_text(f"Clasificador de mensajes: legítimo o basura.\nversión: {VERSION}\n", encoding="utf-8")


def armar(destino):
    """Deja todo en destino/. La carpeta publicada va sin manifiesto: lo hace quien estudia."""
    (destino / "pickles").mkdir(parents=True)
    (destino / "pickles" / "pesos-1.pkl").write_bytes(en_pickle(PESOS))
    (destino / "pickles" / "pesos-2.pkl").write_bytes(en_pickle({**PESOS, "nota": Saludo()}))
    carpeta(destino / "publicado")

    copias = destino / "copias"
    for numero in range(1, 6):
        carpeta(copias / f"copia-{numero}")
        escribir(copias / f"copia-{numero}")
    # Un solo peso distinto: lo que suma «premio» para «legítimo».
    otros = {**PESOS, "pesos": [[2.5, 1.5, 4.0], PESOS["pesos"][1]]}
    (copias / "copia-1" / "ajustes.py").write_text("# Un archivo de más, de la clase. No hace nada.\n", encoding="utf-8")
    (copias / "copia-2" / "modelo.safetensors").write_bytes(en_safetensors(otros, VERSION))
    shutil.rmtree(copias / "copia-4")
    carpeta(copias / "copia-4", otros)
    escribir(copias / "copia-4")
    (copias / "copia-5" / "palabras.txt").unlink()
    assert all((copias / f"copia-{n}" / MANIFIESTO).exists() for n in range(1, 6))
