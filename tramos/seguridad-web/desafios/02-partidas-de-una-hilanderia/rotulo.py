"""Arma el rótulo de una partida: python3 rotulo.py [--muestra] nombre"""
import argparse
import sys

sys.stdout.reconfigure(encoding="utf-8")
pide = argparse.ArgumentParser(allow_abbrev=False)
pide.add_argument("--muestra", action="store_true", help="aclara que la lana es de regalo")
pide.add_argument("nombre", nargs="+")
recibido = pide.parse_args()
print("[ " + " ".join(recibido.nombre) + " ]" + (" MUESTRA GRATIS" if recibido.muestra else ""))
