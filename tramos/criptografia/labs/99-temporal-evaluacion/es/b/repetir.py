import os

from lotes import guardar


def combinar(uno, otro):
    return bytes(a ^ b for a, b in zip(uno, otro))


clave = os.urandom(32)
lunes, viernes = {}, {}
guardar(lunes, clave, 7, "minimo=1250")
guardar(viernes, clave, 7, "minimo=1490")
guardar(lunes, clave, 9, "minimo=2075")
guardar(viernes, clave, 9, "minimo=2875")
for lote, conocido in [(7, b"minimo=1250"), (9, None)]:
    uno = bytes.fromhex(lunes[lote]["cifrado"])[:11]
    otro = bytes.fromhex(viernes[lote]["cifrado"])[:11]
    juntos = combinar(uno, otro)
    print("lote", lote, "combinados:", juntos.hex(" "))
    if conocido:
        print("lote", lote, "con el texto del lunes:", combinar(juntos, conocido))
