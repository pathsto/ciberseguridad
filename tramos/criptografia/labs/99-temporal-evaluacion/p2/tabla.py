import pathlib
import tempfile

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey
from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.hpke import MLKEM768X25519PrivateKey

from canal import Rechazo, abrir, copiar, ordenar, restaurar

carpeta = pathlib.Path(tempfile.mkdtemp())
usados, destino = carpeta / "usados.json", carpeta / "catalogo.csv"
editorial = MLKEM768X25519PrivateKey(MLKEM768PrivateKey.generate(), X25519PrivateKey.generate())
agente, maite_1, maite_2 = (MLDSA65PrivateKey.generate() for _ in range(3))
permitidas = {"maite-1": maite_1.public_key()}
HOY = "2027-06-08"


def fila(nombre, espero, orden, datos):
    try:
        restaurar(orden, datos, permitidas, usados, destino, "agente-deposito", HOY)
        dio = "se escribe"
    except Rechazo:
        dio = "se rechaza"
    print("bien " if dio == espero else "FALLA", "|", nombre, "|", espero, "|", dio)


datos = b"titulo;ejemplares\nLa marea;40\n"
copia, registro = copiar(editorial.public_key(), agente, 1, "2027-06-07", datos)
abiertos = abrir(editorial, copia)

buena = ordenar(maite_1, "maite-1", 1, "agente-deposito", "2027-06-09", abiertos)
fila("orden buena", "se escribe", buena, abiertos)
fila("la misma otra vez", "se rechaza", buena, abiertos)
o = ordenar(maite_1, "maite-1", 2, "agente-deposito", "2027-06-09", abiertos)
fila("un byte cambiado", "se rechaza", o, b"T" + abiertos[1:])
o = ordenar(maite_1, "maite-1", 3, "agente-taller", "2027-06-09", abiertos)
fila("para otro agente", "se rechaza", o, abiertos)
o = ordenar(maite_1, "maite-1", 4, "agente-deposito", "2027-06-09", abiertos)
o["texto"] = o["texto"].replace("2027-06-09", "2027-06-01")
fila("vencida", "se rechaza", o, abiertos)
o = ordenar(maite_1, "maite-1", 5, "agente-deposito", "2027-06-09", abiertos, uso=b"tinta-lenta/ensayo/v1")
fila("firmada para un ensayo", "se rechaza", o, abiertos)
permitidas.clear()
permitidas["maite-2"] = maite_2.public_key()
o = ordenar(maite_1, "maite-1", 6, "agente-deposito", "2027-06-09", abiertos)
fila("con la clave retirada", "se rechaza", o, abiertos)
o = ordenar(maite_2, "maite-2", 6, "agente-deposito", "2027-06-09", abiertos)
fila("con la clave nueva", "se escribe", o, abiertos)
