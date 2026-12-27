#!/usr/bin/env python3
"""Muestra la bitácora hasta cada momento. Uso: python3 radio.py preparar|momento N|frases N|pista"""
import sys

import comun
from comun import GRUPOS, HORAS, HORA_PISTA, RENGLONES, TRABAJO, Aviso, nombre, t


def plantilla(grupos, corrige=False, canal=True):
    salida = t("# Un renglón por dato, hasta 40 palabras. Cada frase termina con su cita, como [4] o [4 7],\n"
               "# o dice «todavía no sabemos». Las horas, en la hora de la radio (UTC−3).\n",
               "# One line per item, up to 40 words. Each sentence ends with its citation, like [4] or [4 7],\n"
               "# or says “we do not know yet”. Times in the radio's local time (UTC−3).\n")
    for grupo in grupos:
        claves = (["canal"] if canal else []) + (["corrige"] if corrige else []) + RENGLONES
        salida += f"\n[{nombre(grupo)}]\n" + "".join(f"{nombre(c)}:\n" for c in claves)
    return salida


def guardar(ruta, contenido):
    """No pisa lo que ya escribiste."""
    if not ruta.exists():
        ruta.write_text(contenido, encoding="utf-8")


def preparar(lengua="es"):
    if lengua not in ("es", "en"):
        raise Aviso("preparar | preparar en")
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre.", "trabajo/ already exists. To start again, rename it."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    (TRABAJO / "canales.txt").write_text(comun.texto("canales.txt"), encoding="utf-8")
    print(t("Listo: trabajo/ tiene canales.txt. Seguí con: python3 radio.py momento 1",
            "Done: trabajo/ has canales.txt (channels). Go on with: python3 radio.py momento 1"))


def numero_de(valor):
    if valor not in ("1", "2", "3"):
        raise Aviso("1 | 2 | 3")
    return int(valor)


def momento(valor):
    n = numero_de(valor)
    comun.leer(TRABAJO / "canales.txt")
    if n > 1:
        # Al pasar al momento siguiente, los avisos del anterior ya salieron: queda una copia y no se cambian más.
        import revisar
        antes = TRABAJO / f"avisos-{n - 1}.txt"
        fallas, _ = revisar.momento(n - 1)
        if fallas:
            raise Aviso(t(f"Antes terminá los avisos del momento {n - 1}: python3 revisar.py {n - 1}",
                          f"First finish the updates for moment {n - 1}: python3 revisar.py {n - 1}"))
        enviados = TRABAJO / "enviados"
        enviados.mkdir(exist_ok=True)
        guardar(enviados / antes.name, comun.leer(antes))
    entradas = comun.bitacora("bitacora.csv", HORAS[n])
    vistas = comun.bitacora("bitacora.csv", HORAS[n - 1]) if n > 1 else {}
    (TRABAJO / "bitacora.csv").write_text(comun.como_csv(entradas.values()), encoding="utf-8")
    guardar(TRABAJO / f"avisos-{n}.txt", plantilla(GRUPOS, corrige=n == 2))
    corte = HORAS[n][11:16]
    print(t(f"Momento {n}. Jueves 14 de octubre de 2027, {corte} UTC. En la radio son las {int(corte[:2]) - 3}:{corte[3:]}.",
            f"Moment {n}. Thursday 14 October 2027, {corte} UTC. At the radio it is {int(corte[:2]) - 3}:{corte[3:]}."))
    print(t("Lo nuevo en la bitácora, en UTC:\n", "What is new in the log, in UTC:\n"))
    print("\n".join(comun.mostrar(e) for k, e in entradas.items() if k not in vistas))
    print(t(f"\nEscribí en trabajo/avisos-{n}.txt. La bitácora hasta acá está en trabajo/bitacora.csv.",
            f"\nWrite in trabajo/avisos-{n}.txt. The log so far is in trabajo/bitacora.csv."))


def pista():
    comun.leer(TRABAJO / "canales.txt")
    entradas = comun.bitacora("pista.csv", HORA_PISTA)
    (TRABAJO / "pista.csv").write_text(comun.como_csv(entradas.values()), encoding="utf-8")
    guardar(TRABAJO / "reparado.txt", plantilla(["publico"], canal=False))
    print(comun.texto("aviso-roto.txt").rstrip() + "\n")
    print("\n".join(comun.mostrar(e) for e in entradas.values()))
    print(t("\nEscribí en trabajo/reparado.txt.", "\nWrite in trabajo/reparado.txt."))


def ver_frases(cual):
    """Cada frase al lado de lo que cita. Si la entrada sostiene la frase, lo decidís vos."""
    if cual in ("reparado", "repaired"):
        archivo, grupos, entradas = "reparado.txt", ["publico"], comun.bitacora("pista.csv", HORA_PISTA)
    else:
        n = numero_de(cual)
        archivo, grupos, entradas = f"avisos-{n}.txt", GRUPOS, comun.bitacora("bitacora.csv", HORAS[n])
    for grupo, renglones in comun.leer_avisos(comun.leer(TRABAJO / archivo), grupos).items():
        print(f"== {nombre(grupo)}")
        for clave, renglon in renglones.items():
            for frase in comun.frases(renglon) if clave != "canal" else []:
                print(f"\n{nombre(clave)}: {comun.sin_citas(frase)}")
                for c in comun.citas(frase):
                    print("  " + (comun.mostrar(entradas[c]).replace("\n", "\n  ") if c in entradas
                                  else t(f"[{c}] a esa hora no está en la bitácora", f"[{c}] is not in the log at that time")))
                if not comun.citas(frase):
                    print(t("  (sin cita)", "  (no citation)"))
        print()


ORDENES = {"preparar": (preparar, 0, 1), "momento": (momento, 1, 1), "frases": (ver_frases, 1, 1), "pista": (pista, 0, 0)}

if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    funcion, minimo, maximo = ORDENES.get(sys.argv[1] if len(sys.argv) > 1 else "", (None, 0, 0))
    datos = sys.argv[2:]
    if not funcion or not minimo <= len(datos) <= maximo:
        sys.exit("python3 radio.py preparar | momento 1 | frases 1 | pista")
    try:
        funcion(*datos)
    except Aviso as aviso:
        sys.exit(str(aviso))
