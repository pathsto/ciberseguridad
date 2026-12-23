import os

from pases import alta, dar_enlace, dar_pase, enlace_vale, entra, pase_vale


def probar(nombre, espero, dio):
    print("bien " if dio == espero else "FALLA", nombre, "->", dio)


clave = os.urandom(32)
tabla = {}
alta(tabla, "ada", "tres velas negras")
pase = dar_pase(clave, "ada", "cripta", "2027-05-20")
enlace = dar_enlace(clave, "ada", "2027-05-20")
probar("ada entra", True, entra(tabla, "ada", "tres velas negras"))
probar("el pase vale", True, pase_vale(clave, pase, "2027-05-18"))
probar("el enlace vale", True, enlace_vale(clave, enlace, "2027-05-18"))
