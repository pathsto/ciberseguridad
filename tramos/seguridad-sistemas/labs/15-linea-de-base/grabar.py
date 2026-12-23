"""Para quien mantiene la clase: guarda en una foto lo que contesta una máquina. No lo abras antes de terminar.

    grabar.py base ARCHIVO           como root, la foto entera
    grabar.py sin-sudo ARCHIVO       como otra cuenta, le agrega qué no se puede mirar
    grabar.py parche BASE ARCHIVO    como root, las diferencias con una foto anterior
"""
import sys

sys.dont_write_bytecode = True
import json
import re

import mirar
import revisar
from equipo import Maquina, NoPude


class Grabadora:
    def __init__(self):
        self.maquina, self.ve, self.no = Maquina(), {}, {}

    def __getattr__(self, metodo):
        def pedir(*argumentos):
            clave = " ".join([metodo, *argumentos])
            try:
                self.ve[clave] = getattr(self.maquina, metodo)(*argumentos)
            except NoPude as motivo:
                self.no[clave] = str(motivo)
                raise
            return self.ve[clave]
        return pedir


def grabar():
    g = Grabadora()
    for area in mirar.AREAS:
        try:
            area(g)
        except NoPude:
            pass
    try:
        revisar.decisiones(g, False)
    except (NoPude, KeyError, AttributeError):
        pass
    g.ve.setdefault("ahora", g.maquina.ahora())
    for clave in [c for c in g.ve if c == "leer /etc/shadow"]:
        g.ve[clave] = re.sub(r":\$y\$[^:]*:", ":$y$(recortado):", g.ve[clave])
    # Los archivos de apt pesan mucho: de ellos hace falta solo la fecha.
    for clave in [c for c in g.ve if "/var/lib/apt/lists" in c]:
        del g.ve[clave]
    return g


def diferencias(antes, despues):
    parche = {}
    for clave in sorted(set(antes) | set(despues)):
        if clave == "ahora" or "journalctl" in clave:     # cambian solos
            continue
        a, b = antes.get(clave), despues.get(clave)
        if clave in antes and clave in despues and a == b:
            continue
        ra, rb = (x if isinstance(x, list) else (x or "").splitlines() for x in (a, b))
        # crontab escribe la fecha en un comentario: los comentarios no cuentan.
        ra, rb = ([r for r in x if not r.startswith("#")] for x in (ra, rb))
        saca, pone = list(ra), list(rb)
        for r in ra:
            if r in pone:
                pone.remove(r)
                saca.remove(r)
        parche[clave] = {"saca": saca, "pone": pone, "antes_existia": a is not None, "despues_existe": b is not None}
        if isinstance(a, list) or isinstance(b, list):
            parche[clave]["lista"] = True
    return parche


def main():
    modo, *rutas = sys.argv[1:]
    g = grabar()
    if modo == "base":
        dato, destino = {"ve": dict(sorted(g.ve.items())), "sin_sudo": {}}, rutas[0]
    elif modo == "sin-sudo":
        destino = rutas[0]
        dato = json.load(open(destino, encoding="utf-8"))
        dato["sin_sudo"] = dict(sorted(g.no.items()))
    else:
        dato, destino = diferencias(json.load(open(rutas[0], encoding="utf-8"))["ve"], g.ve), rutas[1]
    if destino == "-":
        print(json.dumps(dato, ensure_ascii=False))
    else:
        with open(destino, "w", encoding="utf-8") as archivo:
            json.dump(dato, archivo, ensure_ascii=False, indent=1)
            archivo.write("\n")


if __name__ == "__main__":
    main()
