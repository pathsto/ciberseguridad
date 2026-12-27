"""Hasta dónde llega una credencial, y qué abre cada una después de los cambios.

Tiene las respuestas: abrilo después de terminar. El proyecto puede copiarlo y cambiar inventario.csv.
"""
import csv
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CAMPOS = ("credencial", "tipo", "usa", "abre", "se_lee", "nota")
CLASES = {"ssh": "clave", "token": "clave", "clave": "clave", "contrasena": "contrasena", "sesion": "sesion"}


def leer_inventario(ruta=AQUI / "inventario.csv"):
    """{credencial: fila}. La clase sale del comienzo del nombre: clave, contrasena o sesion."""
    with open(ruta, encoding="utf-8") as archivo:
        filas = [dict(zip(CAMPOS, fila)) for fila in list(csv.reader(archivo))[1:]]
    for fila in filas:
        fila["se_lee"] = fila["se_lee"].split()
        fila["clase"] = CLASES[fila["credencial"].split("-")[0]]
    return {fila["credencial"]: fila for fila in filas}


def alcance(inventario, lugar):
    """{credencial: camino}. Lo que se lee desde un lugar, y desde los lugares que eso abre."""
    caminos, pendientes = {}, [(lugar, [lugar])]
    while pendientes:
        donde, camino = pendientes.pop(0)
        for nombre, fila in inventario.items():
            if donde in fila["se_lee"] and nombre not in caminos:
                caminos[nombre] = camino
                pendientes.append((fila["abre"], camino + [nombre, fila["abre"]]))
    return caminos


class Accesos:
    """Qué versión de cada credencial sirve, cuál usa cada quien y cuáles tiene quien entró.

    La versión 0 es la que había al empezar. Quien entró tiene, de entrada, todo lo que alcanza `lugar`.
    """

    def __init__(self, inventario, lugar, aislado=True):
        self.inventario, self.lugar, self.aislado = inventario, lugar, aislado
        self.ultima = dict.fromkeys(inventario, 0)
        self.sirven = {(c, 0) for c in inventario}
        self.usa = dict.fromkeys(inventario, 0)
        self.robadas = {(c, 0) for c in alcance(inventario, lugar)}

    # Lo que hace quien responde.
    def nueva(self, cred):
        self.ultima[cred] += 1
        self.sirven.add((cred, self.ultima[cred]))

    def entregar(self, cred):
        self.usa[cred] = self.ultima[cred]

    def viejas(self, cred):
        """Las que anula un «anular»: todas menos la última creada. Si no se creó ninguna, la que hay."""
        return {(c, v) for c, v in self.sirven if c == cred and (v < self.ultima[c] or v == 0)}

    def anular(self, cred):
        self.sirven -= self.viejas(cred)

    def cerrar(self, cred):
        self.sirven = {(c, v) for c, v in self.sirven if c != cred}

    # Lo que hace quien entró.
    def abren(self, cred=None):
        """Las que tiene quien entró y todavía sirven."""
        return {(c, v) for c, v in self.robadas & self.sirven if cred in (None, c)}

    def intruso(self, escrita=None):
        """Usa todo lo que le sirve. Devuelve [(«lee» o «sesion», credencial)]. `escrita`: la que se creó en `lugar`."""
        hechos = []
        if escrita and not self.aislado:
            self.robadas.add((escrita, self.ultima[escrita]))
            hechos.append(("lee", escrita))
        cambio = True
        while cambio and self.abren():
            cambio = False
            abiertos = {self.inventario[c]["abre"] for c, _ in self.abren()}
            for cred, fila in self.inventario.items():
                en_uso = (cred, self.usa[cred])
                if en_uso not in self.robadas and en_uso in self.sirven and not abiertos.isdisjoint(fila["se_lee"]):
                    self.robadas.add(en_uso)
                    hechos.append(("lee", cred))
                    cambio = True
                if fila["clase"] == "sesion" and not self.abren(cred):
                    if any(self.inventario[c]["clase"] == "contrasena" and self.inventario[c]["abre"] == fila["abre"] for c, _ in self.abren()):
                        self.nueva(cred)
                        self.robadas.add((cred, self.ultima[cred]))
                        hechos.append(("sesion", cred))
                        cambio = True
        return hechos

    # La prueba de acceso.
    def prueba(self):
        """{credencial: lo que abre quien entró con ella, o None}."""
        return {c: self.inventario[c]["abre"] if self.abren(c) else None for c in alcance(self.inventario, self.lugar)}

    def trabaja(self, cred):
        """Quien la usa, ¿tiene una que sirve?"""
        return (cred, self.usa[cred]) in self.sirven
