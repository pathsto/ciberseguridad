"""Una prueba por cada caso de contrato.txt. No hace falta cambiarlo.
One test for each case in contrato.txt. There's no need to change it.

    python -m unittest test_contrato
"""
import unittest
from pathlib import Path

from prueba import Prueba


def leer_casos():
    casos = {}
    for linea in Path(__file__).with_name("contrato.txt").read_text(encoding="utf-8-sig").splitlines():
        partes = [parte.strip() for parte in linea.split("|")]
        if partes[0].isdecimal():
            if len(partes) < 6 or any(partes[6:]) or partes[0] in casos:
                raise SystemExit(f"contrato.txt: {linea}")
            casos[partes[0]] = partes[1:6]
    return casos


class Contrato(Prueba):
    pass


def agregar(numero, quien, pedido, tipo, cuerpo, codigo):
    def probar(self):
        self.assertEqual(str(self.pedir(quien, pedido, tipo, cuerpo).status_code), codigo)
    probar.__doc__ = f"caso {numero}: {quien} | {pedido} | {tipo} | {cuerpo}"
    setattr(Contrato, f"test_{int(numero):02}", probar)


for numero, caso in leer_casos().items():
    agregar(numero, *caso)

if __name__ == "__main__":
    unittest.main()
