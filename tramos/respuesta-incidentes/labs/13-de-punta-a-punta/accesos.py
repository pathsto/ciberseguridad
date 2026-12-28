"""Hasta dónde llega una credencial, y qué abre cada una después de tus cambios. Es el de la clase 6, con el inventario de cada incidente."""
import re

from comun import TRABAJO, Aviso, leer, simple, t

CLASES = {"ssh": "clave", "token": "clave", "clave": "clave", "contrasena": "contrasena", "sesion": "sesion"}
TOCADO = "socios"
VERBOS = [("crear", r"crear|genera|create|generate|make|issue"), ("entregar", r"entreg|dar\b|deliver|hand|give"),
          ("anular", r"anul|revoc|invalid|revok|cancel"), ("cambiar", r"cambi|chang|reset"), ("cerrar", r"cerr|close|end\b")]
MAXIMO = 60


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

    La versión 0 es la que había al empezar. `robadas`: las que se da por hecho que tiene quien entró. El equipo tocado está
    apagado: ninguna credencial lee nada ahí mientras se hacen los cambios.
    """

    def __init__(self, inventario, robadas):
        self.inventario = inventario
        self.ultima, self.usa = dict.fromkeys(inventario, 0), dict.fromkeys(inventario, 0)
        self.sirven = {(c, 0) for c in inventario}
        self.robadas = {(c, 0) for c in robadas}
        self.probar = list(robadas)

    def paso(self, verbo, cred):
        """Lo que hace quien responde y, después, lo que lee quien entró. Devuelve las que leyó."""
        if verbo in ("crear", "cambiar"):
            self.ultima[cred] += 1
            self.sirven.add((cred, self.ultima[cred]))
        if verbo in ("entregar", "cambiar"):
            self.usa[cred] = self.ultima[cred]
        if verbo in ("anular", "cambiar"):
            self.sirven -= {(c, v) for c, v in self.sirven if c == cred and (v < self.ultima[c] or v == 0)}
        if verbo == "cerrar":
            self.sirven = {(c, v) for c, v in self.sirven if c != cred}
        leidas, cambio = [], True
        while cambio:
            cambio = False
            abiertos = {self.inventario[c]["abre"] for c, _ in self.robadas & self.sirven if not self.inventario[c]["abre"].startswith(TOCADO)}
            for c, fila in self.inventario.items():
                if (c, self.usa[c]) not in self.robadas and (c, self.usa[c]) in self.sirven and not abiertos.isdisjoint(fila["se_lee"]):
                    self.robadas.add((c, self.usa[c]))
                    leidas.append(c)
                    cambio = True
                if fila["clase"] == "sesion" and not self.abre(c) and any(
                        self.inventario[x]["clase"] == "contrasena" and self.inventario[x]["abre"] == fila["abre"] for x, _ in self.robadas & self.sirven):
                    self.ultima[c] += 1
                    self.sirven.add((c, self.ultima[c]))
                    self.robadas.add((c, self.ultima[c]))
                    leidas.append(c)
                    cambio = True
        return leidas

    def abre(self, cred):
        return any(c == cred for c, _ in self.robadas & self.sirven)

    def trabaja(self, cred):
        """Quien la usa, ¿tiene una que sirve?"""
        return (cred, self.usa[cred]) in self.sirven


def leer_paso(renglon, inventario):
    texto = simple(re.sub(r"^\s*(?:[-*]|p?\d+\s*[.:)])\s*", "", renglon))
    verbo = next((v for v, palabras in VERBOS if re.match(palabras, texto)), None)
    creds = [c for c in inventario if re.search(rf"(?<![\w-]){c.replace('-', '[- ]')}(?![\w-])", texto)]
    if verbo is None or len(creds) != 1:
        raise Aviso(t(f"plan.txt: no entiendo «{renglon}». Va crear, entregar, anular, cambiar o cerrar, y una sola credencial con su nombre del inventario.",
                      f"plan.txt: I don't understand “{renglon}”. It takes create, deliver, revoke, change or close, and a single credential with its name from the inventory."))
    cred, clase = creds[0], inventario[creds[0]]["clase"]
    if clase == "sesion" and verbo not in ("anular", "cerrar"):
        raise Aviso(t(f"plan.txt: «{renglon}»: una sesión se cierra: cerrar {cred}", f"plan.txt: “{renglon}”: a session is closed: close {cred}"))
    if clase == "contrasena" and verbo not in ("cambiar", "anular"):
        raise Aviso(t(f"plan.txt: «{renglon}»: una contraseña se cambia en un solo paso: cambiar {cred}", f"plan.txt: “{renglon}”: a password is changed in a single step: change {cred}"))
    if clase == "clave" and verbo in ("cambiar", "cerrar"):
        raise Aviso(t(f"plan.txt: «{renglon}»: una clave o un token se cambia en tres pasos: crear, entregar y anular, cada uno en su renglón. Si nadie la usa, alcanza con anular.",
                      f"plan.txt: “{renglon}”: a key or a token is changed in three steps: create, deliver and revoke, each on its own line. If nobody uses it, revoke is enough."))
    return "cerrar" if clase == "sesion" else verbo, cred


def leer_plan(inventario):
    pasos = [leer_paso(r.strip(), inventario) for r in leer(TRABAJO / "plan.txt").splitlines() if r.strip() and not r.strip().startswith("#")]
    if not pasos:
        raise Aviso(t("plan.txt no tiene ningún paso.", "plan.txt has no steps."))
    if len(pasos) > MAXIMO:
        raise Aviso(t(f"plan.txt tiene {len(pasos)} pasos, y entran {MAXIMO}.", f"plan.txt has {len(pasos)} steps, and {MAXIMO} fit."))
    return pasos
