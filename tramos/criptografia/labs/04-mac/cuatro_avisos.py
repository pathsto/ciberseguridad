"""Comprueba cuatro avisos que llegan a la cuadra.

  python3 cuatro_avisos.py              con un MAC
  python3 cuatro_avisos.py --hash       con un hash sin clave (INSEGURO, para comparar)
  python3 cuatro_avisos.py --acomodar   lee el JSON y lo reescribe antes de comprobar
"""
import hashlib
import json
import sys

from avisos import CLAVE_COMUN, calcular, pasa

con_hash = "--hash" in sys.argv
acomodar = "--acomodar" in sys.argv


def codigo(clave, cuerpo):
    """Lo que viaja al lado del aviso: un MAC o, con --hash, un hash, que no usa la clave."""
    if con_hash:
        return hashlib.sha256(cuerpo).digest()
    return calcular(clave, cuerpo)


def comprobar(cuerpo, recibido):
    if acomodar:
        cuerpo = json.dumps(json.loads(cuerpo)).encode()
    if con_hash:
        return hashlib.sha256(cuerpo).digest() == recibido
    return pasa(CLAVE_COMUN, cuerpo, recibido)


original = b'{"sucursal":"puerto","pan":"figaza","bandejas":4}'
bueno = codigo(CLAVE_COMUN, original)

# Alguien en el camino cambia el 4 por 40 y rehace el código. No tiene la clave: prueba con una inventada.
alterado = original.replace(b"4", b"40")
rehecho = codigo(b"clave inventada", alterado)

# Un programa intermedio lee el JSON y lo vuelve a escribir. El código queda como estaba.
reescrito = json.dumps(json.loads(original)).encode()

casos = [
    ("1 intacto", original, bueno),
    ("2 alterado", alterado, rehecho),
    ("3 reescrito", reescrito, bueno),
    ("4 repetido", original, bueno),
]

for nombre, cuerpo, recibido in casos:
    resultado = "PASA" if comprobar(cuerpo, recibido) else "NO PASA"
    print(f"{nombre:12} {resultado:8} {cuerpo.decode()}")
