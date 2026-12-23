# Corre en la notebook. Cifra los tres archivos para el taller. Solo lee la clave pública.
from comun import NOMBRES, SUITE, escribir, huella, info_de, leer, leer_parte, revisar_armada
from hibrida import armar_publica

publica = armar_publica(leer_parte("notebook", "publica-mlkem.txt"), leer_parte("notebook", "publica-x25519.txt"))
revisar_armada(publica, "armar_publica")

for nombre in NOMBRES:
    original = leer("notebook", "originales", nombre)
    copia = SUITE.encrypt(original, publica, info=info_de(nombre))
    escribir(copia, "copias", nombre + ".hpke")
    print(f"{nombre:16} huella {huella(original)}  copia de {len(copia)} bytes")
