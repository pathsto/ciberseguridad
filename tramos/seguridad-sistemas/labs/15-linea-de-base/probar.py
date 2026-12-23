"""Lo corre probar.sh: resuelve la práctica sobre la foto y comprueba el verificador. No lo abras antes de terminar.

Usa la solución que publica la clase: tramos/seguridad-sistemas/clases/15-volver-a-comprobar/solucion-practica.md
"""
import sys

sys.dont_write_bytecode = True
import json
import pathlib
import random
import shutil
import subprocess
import tempfile

import armar
from cambios import CAMBIOS, elegir

AQUI = pathlib.Path(__file__).resolve().parent
fallas = 0


def exigir(que, bien, detalle=""):
    global fallas
    if not bien:
        fallas += 1
        print(f"FALLA  {que}\n{detalle}")


def copia(base, nombre):
    destino = base / nombre
    shutil.copytree(AQUI, destino, ignore=shutil.ignore_patterns("trabajo", "__pycache__"))
    return destino


def correr(carpeta, *orden, entrada=None):
    p = subprocess.run(orden, cwd=carpeta, text=True, capture_output=True, input=entrada, timeout=120)
    return p.returncode, p.stdout + p.stderr


def mirar(carpeta, *extra):
    return correr(carpeta, sys.executable, "-B", "mirar.py", *extra)


def cambiar(carpeta, *extra):
    return correr(carpeta, sys.executable, "-B", "cambiar.py", "--foto", *extra)


def con_cambio(base, nombre, *reemplazos, archivo="mirar.py"):
    """Una copia resuelta con otra forma de escribirla."""
    destino = copia(base, nombre)
    armar.armar(destino)
    texto = (destino / archivo).read_text(encoding="utf-8")
    for viejo, nuevo in reemplazos:
        assert viejo in texto, f"{nombre}: no encuentro {viejo!r}"
        texto = texto.replace(viejo, nuevo)
    (destino / archivo).write_text(texto, encoding="utf-8")
    return destino


SI_TEXTO = "        if texto is None:\n            continue\n"
SHOW = 'for renglon in e.correr("systemctl", "show", nombre, "-p", PROPIEDADES).splitlines():'
VALEN = {
    "sin-continue": [(SI_TEXTO, "")],                          # renglones(None) ya da una lista vacía
    "texto-vacio": [("if texto is None:", "if not texto:")],
    "otro-separador": [('" | ".join(renglones(e.leer(ruta)))\n    for nombre in e.listar("/etc/systemd/system"):',
                        '"; ".join(renglones(e.leer(ruta)))\n    for nombre in e.listar("/etc/systemd/system"):')],
    "propiedad-por-vez": [(SHOW, 'for renglon in [e.correr("systemctl", "show", nombre, "-p", p).strip() for p in PROPIEDADES.split(",")]:')],
}
NO_VALEN = {
    "calla-el-permiso": [('        texto = e.leer(carpeta + "/.ssh/authorized_keys")\n',
                          '        try:\n            texto = e.leer(carpeta + "/.ssh/authorized_keys")\n'
                          '        except NoPude:\n            texto = None\n')],
    "sin-limites": [('= limites or "sin límites"', '= "sin límites"')],
    "solo-la-cuenta": [('visto[f"{nombre} {huella}"]', 'visto[nombre]')],
    "sin-crontabs": [('("/etc/cron.d", "/var/spool/cron/crontabs")', '("/etc/cron.d",)')],
    "sin-cron-d": [('("/etc/cron.d", "/var/spool/cron/crontabs")', '("/var/spool/cron/crontabs",)')],
    "sin-crontab": [('visto = {"/etc/crontab": " | ".join(renglones(e.leer("/etc/crontab")))}', 'visto = {}')],
    "sin-storage": [('visto = {"Storage": "sin decir", "MaxRetentionSec"', 'visto = {"MaxRetentionSec"')],
    "registro-siempre-si": [('"sí" if texto.strip() else "no"', '"sí"')],
    "sin-privilegios": [(SHOW, SHOW + '\n                if renglon.startswith("NoNewPrivileges="):\n                    continue')],
    "primera-gana": [("if campo in visto:", 'if visto.get(campo) == "sin decir":')],
    "solo-agenda": [('if nombre.endswith(".service"):', 'if nombre == "agenda.service":')],
    "sin-terminar": [("def registros(e):", "def registros(e):\n    return None\n\n\ndef otra(e):")],
}


def main():
    with tempfile.TemporaryDirectory() as tmp:
        base = pathlib.Path(tmp)

        # Como se entrega: dice que falta, no que está bien.
        entrega = copia(base, "entrega")
        codigo, texto = mirar(entrega, "--foto", "foto/equipo.json")
        exigir("el script sin terminar sale con 2", codigo == 2 and texto.count("todavía no está escrita") == 4, texto)
        codigo, texto = correr(entrega, "bash", "check.sh")
        exigir("check rechaza el script sin terminar", codigo == 1, texto)

        bueno = copia(base, "bueno")
        armar.armar(bueno)
        codigo, texto = correr(bueno, "bash", "check.sh")
        exigir("check acepta la solución", codigo == 0 and "REVISAR" not in texto, texto)
        codigo, texto = mirar(bueno, "--foto", "foto/equipo.json")
        exigir("la primera corrida muestra solo la clave vieja",
               codigo == 1 and "Distintas: 1. Áreas sin comprobar: 0." in texto and "DISTINTO   dardo SHA256" in texto, texto)
        codigo, texto = mirar(bueno, "--foto", "foto/equipo.json", "--sin-sudo")
        exigir("sin sudo sale con 2", codigo == 2 and "No lo pude comprobar: cuentas, sudo, claves, tareas, registros." in texto, texto)

        for nombre, reemplazos in VALEN.items():
            codigo, texto = correr(con_cambio(base, nombre, *reemplazos), "bash", "check.sh")
            exigir(f"check acepta otra forma válida: {nombre}", codigo == 0, texto)
        for nombre, reemplazos in NO_VALEN.items():
            codigo, texto = correr(con_cambio(base, nombre, *reemplazos), "bash", "check.sh")
            exigir(f"check rechaza: {nombre}", codigo == 1 and "Traceback" not in texto, texto)
        copiado = copia(base, "copiado")                       # copiar lo que hay en vez de lo decidido
        armar.armar(copiado)
        decidido = json.loads((copiado / "decidido.json").read_text(encoding="utf-8"))
        vieja = next(r for r in texto_de(bueno) if r.startswith("  DISTINTO   dardo")).split(None, 1)[1]
        decidido["claves"][vieja] = "sin límites"
        (copiado / "decidido.json").write_text(json.dumps(decidido), encoding="utf-8")
        codigo, texto = correr(copiado, "bash", "check.sh")
        exigir("check rechaza la clave vieja en decidido.json", codigo == 1 and "copiaste" in texto, texto)

        # La práctica sobre la foto, dos rondas seguidas.
        codigo, texto = correr(bueno, "bash", "check.sh", "foto")
        exigir("check foto pide la foto", codigo == 2, texto)
        (bueno / "trabajo").mkdir()
        shutil.copy(bueno / "foto/equipo.json", bueno / "trabajo/foto.json")
        codigo, texto = cambiar(bueno, "reparar", "claves")
        codigo, texto = mirar(bueno, "--foto", "trabajo/foto.json")
        exigir("reparada la clave vieja, todo igual", codigo == 0, texto)
        codigo, texto = correr(bueno, "bash", "check.sh", "foto")
        exigir("se cumplen las quince decisiones", codigo == 0, texto)
        for ronda in (1, 2):
            codigo, texto = cambiar(bueno)
            exigir(f"ronda {ronda}", codigo == 0 and "Listo" in texto, texto)
            codigo, texto = cambiar(bueno)
            exigir("no cambia dos veces sin contestar", codigo != 0, texto)
            codigo, texto = mirar(bueno, "--foto", "trabajo/foto.json")
            exigir("la ronda se ve", codigo == 1 and "sin comprobar: 0" in texto, texto)
            codigo, _ = correr(bueno, "bash", "check.sh", "foto")
            exigir("check foto rechaza sin reparar", codigo == 1)
            for area in sorted({c["area"] for c in CAMBIOS.values()}):
                cambiar(bueno, "reparar", area)
            codigo, texto = mirar(bueno, "--foto", "trabajo/foto.json")
            exigir("reparado lo que se ve, el informe da todo igual", codigo == 0, texto)
            codigo, texto = correr(bueno, "bash", "check.sh", "foto")
            exigir("y queda una decisión rota, la que no se ve", codigo == 1 and texto.count("REVISAR") == 1, texto)
            (bueno / "trabajo/hallazgos.txt").unlink(missing_ok=True)
            codigo, texto = cambiar(bueno, "respuesta")
            exigir("no muestra la respuesta sin hallazgos", codigo != 0 and "Fueron" not in texto, texto)
            (bueno / "trabajo/hallazgos.txt").write_text("prueba\n", encoding="utf-8")
            codigo, texto = cambiar(bueno, "respuesta")
            exigir("muestra la respuesta", codigo == 0 and "Fueron" in texto, texto)
            for area in sorted({c["area"] for c in CAMBIOS.values()}):
                cambiar(bueno, "reparar", area)
            codigo, texto = mirar(bueno, "--foto", "trabajo/foto.json")
            exigir("reparado todo, todo igual", codigo == 0, texto)
            codigo, texto = correr(bueno, "bash", "check.sh", "foto")
            exigir("reparado todo, se cumplen las decisiones", codigo == 0, texto)

        # Otra ronda no empieza sobre un cambio que quedó puesto.
        import cambiar as otra
        parches = json.loads((AQUI / "foto/cambios.json").read_text(encoding="utf-8"))
        guardada = (bueno / "trabajo/foto.json").read_text(encoding="utf-8")
        for nombre in [n for n, c in CAMBIOS.items() if not c["rompe"]]:
            datos = json.loads(guardada)
            otra.aplicar(datos["ve"], parches[nombre])
            (bueno / "trabajo/foto.json").write_text(json.dumps(datos), encoding="utf-8")
            codigo, texto = cambiar(bueno)
            exigir(f"no empieza otra ronda con {nombre} puesto", codigo != 0 and "volvelo atrás" in texto, texto)
        # Ni con una decisión rota después de ver la respuesta.
        for nombre in [n for n, c in CAMBIOS.items() if c["rompe"]]:
            datos = json.loads(guardada)
            otra.aplicar(datos["ve"], parches[nombre])
            (bueno / "trabajo/foto.json").write_text(json.dumps(datos), encoding="utf-8")
            codigo, texto = cambiar(bueno)
            exigir(f"no empieza otra ronda con {nombre} sin reparar", codigo != 0 and "todavía hay una decisión" in texto, texto)
        exigir("cada cambio que no rompe tiene cómo saber si sigue", all(("sigue" in c) == (not c["rompe"]) for c in CAMBIOS.values()))

        # Un cambio que no rompe se puede dejar: check foto lo acepta.
        import cambiar as modulo
        import revisar
        from equipo import Foto
        parches = json.loads((AQUI / "foto/cambios.json").read_text(encoding="utf-8"))
        exigir("hay un parche por cambio", set(parches) == set(CAMBIOS) | {"clave-vieja"})
        for nombre, c in CAMBIOS.items():
            datos = json.loads((AQUI / "foto/equipo.json").read_text(encoding="utf-8"))
            modulo.aplicar(datos["ve"], parches["clave-vieja"])
            limpio = json.dumps(datos["ve"], sort_keys=True)
            modulo.aplicar(datos["ve"], parches[nombre])
            ruta = base / "una.json"
            ruta.write_text(json.dumps(datos), encoding="utf-8")
            rotas = [n for n, bien in revisar.decisiones(Foto(str(ruta)), False).items() if not bien]
            exigir(f"{nombre}: decisiones rotas", rotas == ([c["decision"]] if c["rompe"] else []), rotas)
            codigo, texto = mirar(bueno, "--foto", str(ruta))
            exigir(f"{nombre}: lo ve mirar.py", codigo == int(c["se_ve"]), texto)
            modulo.aplicar(datos["ve"], parches[nombre], al_reves=True)
            volvio = json.loads(ruta.read_text()) and {k: sorted(v.splitlines()) if isinstance(v, str) else v for k, v in datos["ve"].items() if v is not None}
            antes = {k: sorted(v.splitlines()) if isinstance(v, str) else v for k, v in json.loads(limpio).items() if v is not None}
            exigir(f"{nombre}: la reparación deja lo de antes", volvio == antes)
            ruta.write_text(json.dumps(datos), encoding="utf-8")
            exigir(f"{nombre}: reparado, se cumple todo", all(revisar.decisiones(Foto(str(ruta)), False).values()))

    for semilla in range(500):
        salen = elegir(random.Random(semilla))
        rompen = [n for n in salen if CAMBIOS[n]["rompe"] and CAMBIOS[n]["se_ve"]]
        areas = [CAMBIOS[n]["area"] for n in rompen]
        exigir(f"semilla {semilla}", len(rompen) in (3, 4) and len(set(areas)) == len(areas) and len(set(salen)) == len(salen)
               and sum(not CAMBIOS[n]["rompe"] for n in salen) == 1 and sum(not CAMBIOS[n]["se_ve"] for n in salen) == 1, salen)

    print(f"Fallas: {fallas}" if fallas else "Bien: la solución de la clase, el verificador y las rondas sobre la foto.")
    return 1 if fallas else 0


def texto_de(carpeta):
    return mirar(carpeta, "--foto", "foto/equipo.json")[1].splitlines()


if __name__ == "__main__":
    sys.exit(main())
