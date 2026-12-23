import os

from vales import alta, canjear, dar_vale, entra


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


clave = os.urandom(32)
tabla = {}
usados = []
alta(tabla, "ines", "dado de siete caras")
vale = dar_vale(clave, 61, "ines", "castillos", "2027-08-14")
probar("ines entra", True, entra(tabla, "ines", "dado de siete caras"))
probar("el vale 61", "acepta", canjear(clave, vale, usados, "2027-08-10"))
probar("el vale 61 otra vez", "repetido", canjear(clave, vale, usados, "2027-08-10"))
