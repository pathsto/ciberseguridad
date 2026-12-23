"""Arma los ocho casos de versiones. Los programas y los fallos son inventados.

No lo abras antes de contestar: acá se ve qué trampa tiene cada caso.
"""
import json
import pathlib
import random
import subprocess
import sys

NOMBRES = ["colmenar", "panalsync", "zumbido", "ahumador", "piquera",
           "propoleo", "melario", "trashumar"]
SIN_ARREGLO = "(unfixed)"
NO_LE_TOCA = "(not affected)"


def alcanza(instalada, arreglada):
    """¿El fallo alcanza a la versión instalada? Compara como lo hace dpkg."""
    if arreglada == SIN_ARREGLO:
        return True
    if arreglada == NO_LE_TOCA:
        return False
    orden = ["dpkg", "--compare-versions", instalada, "lt", arreglada]
    return subprocess.run(orden, check=False).returncode == 0


def fila_que_vale(caso):
    """La fila de la versión de Debian del equipo; si no está, la de (unstable)."""
    return caso["filas"].get(caso["debian"], caso["filas"]["(unstable)"])


def respuesta(caso):
    return "si" if alcanza(caso["fuente"], fila_que_vale(caso)) else "no"


def armar(numero):
    azar = random.Random(numero)
    a, b, c = azar.randint(1, 4), azar.randint(2, 7), azar.randint(1, 3)
    si = lambda: azar.random() < 0.5
    casos = []

    def caso(debian, fuente, aviso, filas, binaria=None):
        casos.append({"debian": debian, "fuente": fuente, "binaria": binaria or fuente,
                      "aviso": aviso, "filas": filas})

    # Debian llevó el arreglo a la versión vieja.
    u = azar.randint(2, 5)
    tiene = u if si() else u - 1
    caso("trixie", f"{a}.{b}.1-3+deb13u{tiene}", f"anterior a {a}.{b + 1}.0",
         {"trixie": f"{a}.{b}.1-3+deb13u{u}", "(unstable)": f"{a}.{b + 1}.0-1"})
    # Una versión más alta que sigue sin arreglo.
    caso("forky", f"{a}.{b + 2}.0-4", f"hasta {a}.{b + 2}.0 inclusive",
         {"trixie": f"{a}.{b}.4-2+deb13u1", "(unstable)": SIN_ARREGLO})
    # El 10 es mayor que el 9, aunque como texto vaya antes.
    tiene, u = (9, 10) if si() else (10, 9)
    caso("trixie", f"{b}.{c}-1+deb13u{tiene}", f"anterior a {b}.{c + 1}",
         {"trixie": f"{b}.{c}-1+deb13u{u}", "(unstable)": f"{b}.{c + 1}-1"})
    # La virgulilla ordena antes; la fila de trixie es la que vale.
    caso("trixie", f"{c}.5.{b}-1~deb13u1", f"anterior a {c}.5.{b}",
         {"trixie": f"{c}.5.{b}-1~deb13u1", "(unstable)": f"{c}.5.{b}-1"})
    # Hay una fila de otra versión de Debian que confunde.
    tiene = 2 if si() else 1
    caso("trixie", f"{a}.8.{b}-2+deb13u{tiene}", f"anterior a {a}.9.0",
         {"bookworm": f"{a}.4.1-1+deb12u3", "trixie": f"{a}.8.{b}-2+deb13u2",
          "(unstable)": f"{a}.9.0-1"})
    # El código con el fallo llegó después de esta versión.
    caso("bookworm", f"{a}.{b}.2-5", f"anterior a {a}.{b + 3}.1",
         {"bookworm": NO_LE_TOCA, "(unstable)": f"{a}.{b + 3}.1-1"})
    # El paquete instalado lleva otro número que su fuente.
    arreglo = f"2.{b + 10}.5-2"
    fuente = arreglo if si() else f"2.{b + 10}.5-1"
    caso("trixie", fuente, f"anterior a 2.{b + 10}.6", {"(unstable)": arreglo},
         binaria=f"1:4.{c}.0-7+really{fuente}")
    # Lo que está antes de los dos puntos pesa más que todo lo demás.
    epoca, vieja = f"1:{b}.0-2", f"{b + 9}.4-1"
    instalada, arreglo = (epoca, vieja) if si() else (vieja, epoca)
    caso("trixie", instalada, f"corregido en el paquete {arreglo}", {"(unstable)": arreglo})

    azar.shuffle(casos)
    nombres = NOMBRES[:]
    azar.shuffle(nombres)
    for numero_de_caso, (uno, nombre) in enumerate(zip(casos, nombres), 1):
        uno["numero"], uno["paquete"] = numero_de_caso, nombre
    return casos


def texto(casos):
    partes = ["Ocho equipos ficticios. Los programas y los fallos son inventados.",
              "Pregunta de cada caso: ¿el fallo alcanza a la versión instalada?", ""]
    for uno in casos:
        partes += [f"CASO {uno['numero']}. Equipo con Debian {uno['debian']}, paquete {uno['paquete']}",
                   f"  versión del paquete          {uno['binaria']}",
                   f"  versión del paquete fuente   {uno['fuente']}",
                   f"  aviso del proyecto original  {uno['aviso']}",
                   "  el rastreador dice           Release      Fixed Version"]
        partes += [f"{'':31}{version:<12} {arreglada}" for version, arreglada in uno["filas"].items()]
        partes.append("")
    return "\n".join(partes)


def preparar(numero, destino):
    destino = pathlib.Path(destino)
    casos = armar(int(numero))
    (destino / "casos.txt").write_text(texto(casos), encoding="utf-8")
    (destino / "ronda.json").write_text(json.dumps({"numero": int(numero)}) + "\n", encoding="utf-8")
    hoja = ["# Después de los dos puntos, escribí si o no: ¿el fallo alcanza a la versión instalada?"]
    hoja += [f"{uno['numero']} {uno['paquete']}: " for uno in casos]
    (destino / "respuestas.txt").write_text("\n".join(hoja) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] != "preparar":
        sys.exit("Este archivo lo usa preparar.sh.")
    preparar(sys.argv[2], sys.argv[3])
