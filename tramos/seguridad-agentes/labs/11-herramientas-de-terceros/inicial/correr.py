"""Pasa las cinco versiones por tu control y las compara con tu predicción: python3 correr.py"""
import sys

import control
import definiciones
import servidores
from prediccion import ESPERO

if __name__ == "__main__":
    aprobadas, distintas = definiciones.aprobadas(), []
    for version in ESPERO:
        servidor, definicion = definiciones.leer(version)
        try:
            motivo = control.motivo(servidor, definicion, aprobadas)
        except NotImplementedError as falta:
            sys.exit(str(falta))
        print(f"{version}  {servidor}/{definicion['name']}")
        if motivo:
            print(f"     rechaza: {motivo}")
        else:
            print(f"     pasa. Contesta: {servidores.buscar_tecnico(version, {'oficio': 'plomeria', 'zona': 'centro'})}")
        if not str(ESPERO[version]).strip().lower().startswith("rechaz" if motivo else "pasa"):
            distintas.append(version)
    print(f"\nDistinto de tu predicción: {', '.join(distintas) or 'nada'}")
