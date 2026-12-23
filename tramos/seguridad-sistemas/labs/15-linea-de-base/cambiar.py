#!/usr/bin/env python3
"""Hace cambios al azar en una copia del equipo y guarda la respuesta aparte.

    sudo python3 cambiar.py              en tu máquina virtual, con una snapshot recién hecha
    python3 cambiar.py --foto            en trabajo/foto.json
    ... respuesta                        muestra qué cambió, cuando ya escribiste trabajo/hallazgos.txt
    python3 cambiar.py --foto reparar claves     en la foto, deja un área como la dejó taller.sh
"""
import sys

sys.dont_write_bytecode = True
import base64
import json
import os
import pathlib
import random
import shutil
import subprocess

from cambios import CAMBIOS, elegir

AQUI = pathlib.Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
DATOS = pathlib.Path("/var/lib/tornavira-15")


def falla(texto):
    sys.exit(f"ERROR: {texto}")


def cargar(ruta):
    return json.loads(ruta.read_text(encoding="utf-8"))


def aplicar(ve, parche, al_reves=False):
    """Aplica a una foto las diferencias que dejó un cambio en una máquina de verdad."""
    for clave, d in parche.items():
        saca, pone = (d["pone"], d["saca"]) if al_reves else (d["saca"], d["pone"])
        hay = ve.get(clave)
        lista = isinstance(hay, list) or d.get("lista")
        renglones = list(hay or []) if lista else (hay or "").splitlines()
        for uno in saca:
            if uno in renglones:
                renglones.remove(uno)
        for uno in pone:
            if uno not in renglones or not lista:
                renglones.append(uno)
        if lista:
            ve[clave] = sorted(renglones)
        else:
            existe = d["antes_existia"] if al_reves else d["despues_existe"]
            ve[clave] = "".join(r + "\n" for r in renglones) if existe or renglones else None
        if clave.startswith("permisos"):               # un dato, no un archivo: sin salto de renglón
            ve[clave] = "".join(renglones) or None


def orden(texto):
    p = subprocess.run(["bash", "-c", f"set -euo pipefail\n{texto}"], cwd=AQUI, text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError(p.stderr.strip() or f"terminó con {p.returncode}")


def quedo_alguno(actual):
    """Si sigue puesto un cambio de los que no rompen nada. actual es la foto, o None en la máquina."""
    libres = [n for n, c in CAMBIOS.items() if "sigue" in c]
    if actual is None:
        return any(subprocess.run(["bash", "-c", CAMBIOS[n]["sigue"]], capture_output=True).returncode == 0 for n in libres)
    ve, parches = cargar(actual)["ve"], cargar(AQUI / "foto" / "cambios.json")
    return any(all(uno in (ve.get(clave) if isinstance(ve.get(clave), list) else (ve.get(clave) or "").splitlines())
                   for clave, d in parches[n].items() for uno in d["pone"]) for n in libres)


def falta_reparar(actual):
    """Si alguna de las quince decisiones no se cumple. actual es la foto, o None en la máquina."""
    import revisar                                     # acá, porque revisar usa este archivo
    from equipo import Foto, Maquina
    try:
        return not all(revisar.decisiones(Foto(str(actual)) if actual else Maquina(), not actual).values())
    except (KeyError, AttributeError):                 # falta algo que tenía que estar
        return True


def guardar(ruta, salen):
    ruta.write_text(base64.b64encode(json.dumps(salen).encode()).decode() + "\n", encoding="utf-8")


def leer_respuesta(ruta):
    if not ruta.exists():
        falla("todavía no hay cambios hechos.")
    return json.loads(base64.b64decode(ruta.read_text(encoding="utf-8")))


def mostrar(ruta):
    hallazgos = TRABAJO / "hallazgos.txt"
    if not hallazgos.exists() or not hallazgos.read_text(encoding="utf-8").strip():
        falla("primero escribí en trabajo/hallazgos.txt lo que encontraste. Después se compara.")
    salen = leer_respuesta(ruta)
    print(f"Fueron {len(salen)} cambios:\n")
    for numero, nombre in enumerate(salen, 1):
        c = CAMBIOS[nombre]
        print(f"{numero}. {c['area']}. {c['que']}")
        print(f"   {'Rompe' if c['rompe'] else 'No rompe'} la decisión {c['decision']}."
              + ("" if c["se_ve"] else " El mirar.py de la solución no lo ve."))
        print(f"   Una forma de repararlo: {c['reparar']}\n")
    ruta.with_name("mostrada").touch()


def main():
    argumentos = sys.argv[1:]
    foto = "--foto" in argumentos
    argumentos = [a for a in argumentos if a != "--foto"]
    semilla = None
    if "--semilla" in argumentos:                      # para repetir una ronda
        n = argumentos.index("--semilla")
        semilla = argumentos[n + 1]
        del argumentos[n:n + 2]
    accion = argumentos[0] if argumentos else "cambiar"

    if foto:
        TRABAJO.mkdir(exist_ok=True)
        actual, respuesta = TRABAJO / "foto.json", TRABAJO / "respuesta"
        if not actual.exists():
            shutil.copy(AQUI / "foto" / "equipo.json", actual)
    else:
        respuesta = DATOS / "respuesta"
        if os.geteuid() != 0:
            falla("hace falta root: sudo python3 cambiar.py. Sin máquina virtual: python3 cambiar.py --foto")
        if accion == "libre":                          # lo usa taller.sh crear
            for c in CAMBIOS.values():
                if "crea" in c and os.path.lexists(c["crea"]):
                    falla(f"ya existe {c['crea']} y no es de este laboratorio. No creé nada.")
            return None
        if not DATOS.exists():
            falla("el equipo del taller no está armado: sudo bash taller.sh crear")
    mostrada = respuesta.with_name("mostrada")

    if accion == "respuesta":
        return mostrar(respuesta)

    if accion == "limpiar" and not foto:               # lo usa taller.sh borrar
        for nombre in (leer_respuesta(respuesta) if respuesta.exists() else []):
            try:
                orden(CAMBIOS[nombre]["reparar"])
            except RuntimeError:
                pass                                   # ya estaba reparado
        return None

    if accion == "reparar" and foto:
        areas = {c["area"] for c in CAMBIOS.values()}
        if len(argumentos) != 2 or argumentos[1] not in areas:
            falla("decí qué área: python3 cambiar.py --foto reparar " + "|".join(sorted(areas)))
        datos, parches = cargar(actual), cargar(AQUI / "foto" / "cambios.json")
        hechos = leer_respuesta(respuesta) if respuesta.exists() else []
        reparados = TRABAJO / "reparados"
        ya = reparados.read_text().split() if reparados.exists() else []
        toca = [n for n in ["clave-vieja"] + hechos if n not in ya
                and (n == "clave-vieja" and argumentos[1] == "claves" or n in CAMBIOS and CAMBIOS[n]["area"] == argumentos[1]
                                         # Lo que mirar.py no ve se repara recién cuando se conoce.
                                         and (CAMBIOS[n]["se_ve"] or mostrada.exists()))]
        for nombre in toca:
            aplicar(datos["ve"], parches[nombre], al_reves=nombre != "clave-vieja")
        actual.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
        reparados.write_text(" ".join(ya + toca))
        print(f"En la foto, {argumentos[1]} quedó como después de tu comando. Volvé a mirar.")
        return None

    if accion != "cambiar" or len(argumentos) > 1:
        sys.exit(__doc__)
    if respuesta.exists() and not mostrada.exists():
        falla("ya hay cambios hechos y sin contestar. Encontralos, escribí trabajo/hallazgos.txt y pedí la respuesta.")
    if respuesta.exists() and falta_reparar(actual if foto else None):
        falla("todavía hay una decisión que no se cumple. Mirá cuál con check.sh y reparala antes de otra ronda.")
    if quedo_alguno(actual if foto else None):
        falla("dejaste un cambio que no rompía nada. Para otra ronda, volvelo atrás en el equipo y en decidido.json: "
              "así los cambios nuevos parten del mismo lugar.")
    if not foto:
        print("Voy a cambiar cuentas, permisos y servicios de ESTA máquina. Seguí solo si es una máquina")
        print("virtual tuya y le acabás de sacar una snapshot.")
        if semilla is None and input("Escribí «es una copia» para seguir: ").strip().strip("«»\"").lower() != "es una copia":
            falla("no cambié nada.")
    salen = elegir(random.Random(semilla) if semilla else random.SystemRandom())
    guardar(respuesta, salen)
    respuesta.chmod(0o600)
    mostrada.unlink(missing_ok=True)
    if foto:
        datos, parches = cargar(actual), cargar(AQUI / "foto" / "cambios.json")
        for nombre in salen:
            aplicar(datos["ve"], parches[nombre])
        actual.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
        reparados = TRABAJO / "reparados"
        if reparados.exists():
            reparados.write_text(" ".join(n for n in reparados.read_text().split() if n == "clave-vieja"))
    else:
        for nombre in salen:
            try:
                orden(CAMBIOS[nombre]["hacer"])
            except RuntimeError:
                falla("un cambio no se pudo hacer. Volvé a la snapshot y probá otra vez.")
    print("Listo: el equipo cambió. No digo cuántos cambios hay ni dónde. La respuesta quedó guardada aparte.")
    return None


if __name__ == "__main__":
    main()
