"""Prueba los programas de una carpeta con líneas armadas al azar, de las que se sabe qué tiene que salir.

Uso: python3 comprobar.py CARPETA [semilla]
Mira lo que queda en las tablas, no cómo está escrito el programa.
"""
import csv
import io
import json
import random
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

LAB = Path(__file__).resolve().parent
DATOS = LAB / "inicial" / "datos"
COLUMNAS = ["hora", "hora_llegada", "fuente", "equipo", "actor", "en_nombre_de",
            "accion", "objeto", "resultado", "origen", "original"]
PERSONAS = ["irene.paz", "tomas.luna", "rocio.vera", "mostrador", "copias"]
ORDENES = ["respaldar --destino=/srv/copias --modo=lento", "systemctl restart catalogo", "reiniciar impresora"]
OBJETOS = ["Mapas, postales y otros papeles", "Cuaderno de rutas", "Lista completa", "Cartas, 1998, sin abrir"]
fallas = 0


def informar(bien, texto):
    global fallas
    if not bien:
        fallas += 1
    print(("bien   " if bien else "FALLA  ") + texto)


def iso(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%SZ")


def csv_de(valores):
    salida = io.StringIO()
    csv.writer(salida, lineterminator="").writerow(["" if v is None else v for v in valores])
    return salida.getvalue()


def armar(azar, formato, desde, cuantas):
    """Devuelve una lista de (línea, evento esperado o None si se rechaza, línea sin la llegada)."""
    local = timedelta(hours=-3)
    renglones = []

    def agregar(llegada, hora, e, cortar=False, sin_zona=False, en_clave=None):
        """hora va en UTC; cada formato la escribe a su manera."""
        en_local = (hora + local).strftime("%Y-%m-%d %H:%M:%S")
        if formato == "texto":
            campos = [("usuario", e["actor"]), ("orden", e["objeto"] and f'"{e["objeto"]}"'),
                      ("desde", e["origen"]), ("resultado", e["crudo"])]
            cuerpo = " ".join([en_local, e["equipo"], e["accion"]] + [f"{c}={v}" for c, v in campos if v])
            armada = iso(llegada) + "|" + cuerpo
            tope = armada.rfind("resultado=") if e["crudo"] else len(armada) - 1
            corte = azar.randrange(5, tope + len("resultado") + 1) if e["crudo"] else tope
        elif formato == "csv":
            escrita = en_local.replace(" ", "T") + ("" if sin_zona else "-03:00")
            valores = [escrita, e["equipo"], e["actor"], e["accion"], e["objeto"], e["crudo"], e["origen"]]
            cuerpo = csv_de(valores)
            armada = iso(llegada) + "," + cuerpo
            corte = azar.randrange(5, armada.rfind(",") + 1)
        else:
            datos = {"llegada": iso(llegada), "hora": iso(hora), "equipo": e["equipo"]}
            if e["accion"] != "señal":
                datos.update(agente=e["actor"], en_nombre_de=e["en_nombre_de"])
            datos["accion"] = e["accion"]
            if e["accion"] != "señal":
                datos.update(objeto=e["objeto"], resultado=e["crudo"], direccion=e["origen"])
            armada = json.dumps(datos, ensure_ascii=False)
            cuerpo = json.dumps({k: v for k, v in datos.items() if k != "llegada"}, ensure_ascii=False)
            corte = azar.randrange(1, len(armada))
        if en_clave:  # queda «... ingreso usu» o «... resultado»: una palabra que todavía no tiene su signo =
            corte = armada.index(en_clave + "=") + (3 if en_clave == "usuario" else len(en_clave))
        if cortar:
            armada = armada[:corte]
        malo = cortar or sin_zona
        esperado = None if malo else {k: v for k, v in e.items() if k != "crudo"}
        if esperado:
            esperado.update(hora=iso(hora), hora_llegada=iso(llegada), original=armada)
        renglones.append((armada, esperado, None if malo else cuerpo))

    fuente, equipos, traduccion = {
        "texto": ("ingresos", ["mostrador-1", "catalogo-1"], {"aceptado": "éxito", "rechazado": "fallo"}),
        "csv": ("catalogo", ["catalogo-1"], {"ok": "éxito", "error": "fallo"}),
        "json": ("agente", ["agentes-1"], {"hecho": "éxito", "denegado": "fallo"}),
    }[formato]
    raros = ["vencido", "en-espera", "aceptada?", "OK2"]
    hora = desde
    clases = ["señal", "corte", "raro", "corte"] + (["zona"] if formato == "csv" else [])
    clases += azar.choices(["comun", "comun", "comun", "señal", "corte", "raro"], k=cuantas - len(clases))
    if formato == "texto":
        clases += ["orden", "consola", "usuario", "resultado"]
    azar.shuffle(clases)
    for clase in clases:
        hora += timedelta(seconds=azar.randrange(1, 900))
        e = dict.fromkeys(COLUMNAS)
        e.update(fuente=fuente, equipo=azar.choice(equipos), accion="señal", crudo=None)
        if clase != "señal":
            e["crudo"] = azar.choice(raros if clase == "raro" else list(traduccion))
            e["resultado"] = traduccion.get(e["crudo"], "desconocido")
            e["actor"] = azar.choice(PERSONAS)
            direccion = f"10.4.1.{azar.randrange(2, 250)}"
            if formato == "texto":
                e["accion"] = "sudo" if clase == "orden" else "ingreso" if clase == "consola" else azar.choice(["sudo", "ingreso"])
                if e["accion"] == "sudo":
                    e["objeto"] = ORDENES[0] if clase == "orden" else azar.choice(ORDENES)
                elif clase != "consola":
                    e["origen"] = azar.choice([direccion, direccion, None])
            else:
                e.update(accion=azar.choice(["alta", "cambio", "baja"]), objeto=azar.choice(OBJETOS), origen=direccion)
                if formato == "json":
                    e.update(actor="asistente-catalogo", en_nombre_de=azar.choice(PERSONAS[:3] + [None]))
        demora = timedelta(seconds=azar.choice([1, 2, 5, 4000, 90000]))
        agregar(hora + demora, hora, e, cortar=clase in ("corte", "usuario", "resultado"),
                sin_zona=clase == "zona", en_clave=clase if clase in ("usuario", "resultado") else None)
    return renglones


def repetir(azar, formato, renglones, veces):
    """Agrega al final líneas ya vistas, con otra hora de llegada."""
    enteras = [r for r in renglones if r[1]]
    for linea, esperado, cuerpo in azar.sample(enteras, veces) + [enteras[0]]:
        nueva = iso(datetime(2026, 12, 1, azar.randrange(24), azar.randrange(60), azar.randrange(60)))
        otra = linea.replace(esperado["hora_llegada"], nueva, 1)
        renglones.append((otra, dict(esperado, hora_llegada=nueva, original=otra), cuerpo))


def esperar(nombre, renglones):
    eventos, rechazados, primeras = {}, {}, {}
    for numero, (linea, esperado, cuerpo) in enumerate(renglones, start=1):
        id_ = f"{nombre}:{numero}"
        if esperado is None:
            rechazados[id_] = linea
        else:
            primera = primeras.setdefault(cuerpo, id_)
            eventos[id_] = dict(esperado, repite=None if primera == id_ else primera)
    return eventos, rechazados


def correr(carpeta, datos, base):
    r = subprocess.run([sys.executable, "-X", "utf8", "normalizar.py", str(datos), str(base)], cwd=carpeta,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", timeout=60)
    return r.returncode, r.stdout


def leer(base):
    con = sqlite3.connect(base)
    con.row_factory = sqlite3.Row
    try:
        return [{f["id"]: dict(f) for f in con.execute(f"SELECT * FROM {t}")} for t in ("eventos", "rechazados")]
    finally:
        con.close()


def comparar(titulo, base, lineas_por_archivo, esperado_por_archivo):
    eventos, rechazados = leer(base)
    for nombre, lineas in lineas_por_archivo.items():
        esperados, malas = esperado_por_archivo[nombre]
        ids = [f"{nombre}:{n}" for n in range(1, len(lineas) + 1)]
        problemas = []

        def anotar(mal, texto):
            if mal:
                problemas.append(f"{len(mal)} {texto}. Mirá {mal[0]}: {lineas[ids.index(mal[0])]}")

        anotar([i for i in ids if i not in eventos and i not in rechazados], "sin guardar en ninguna tabla")
        anotar([i for i in ids if i in eventos and i in rechazados], "en las dos tablas")
        anotar([i for i in malas if i in eventos], "que no se pueden entender y quedaron como eventos")
        anotar([i for i in esperados if i in rechazados], "enteras y rechazadas")
        anotar([i for i in malas if i in rechazados and not str(rechazados[i]["motivo"] or "").strip()], "rechazadas sin motivo")
        anotar([i for i in malas if i in rechazados and rechazados[i]["original"] != malas[i]], "rechazadas sin su línea original")
        for columna in COLUMNAS + ["repite"]:
            mal = [i for i in esperados if i in eventos and eventos[i][columna] != esperados[i][columna]]
            if mal:
                quedo = eventos[mal[0]][columna]
                anotar(mal, f"con otro valor en {columna}; en la primera quedó {'NULL' if quedo is None else repr(quedo)}")
        for problema in problemas:
            informar(False, f"{titulo}, {nombre}: {problema}")
        if not problemas:
            informar(True, f"{titulo}, {nombre}: {len(esperados)} eventos y {len(malas)} rechazados, columna por columna")


def main():
    origen = Path(sys.argv[1]).resolve()
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else random.randrange(10000)
    print(f"Semilla {semilla}: para repetir estas mismas líneas, bash check.sh {semilla}")
    for nombre in ("lectores.py", "normalizar.py"):
        if not (origen / nombre).is_file():
            sys.exit(f"Falta {nombre} en {origen}")
    azar = random.Random(semilla)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        carpeta = tmp / "programas"
        carpeta.mkdir()
        for archivo in origen.glob("*.py"):
            shutil.copy(archivo, carpeta)

        def correr_bien(datos, base):
            codigo, salida = correr(carpeta, datos, base)
            if codigo or "falta completar" in salida:
                informar(False, "normalizar.py no terminó bien:\n" + salida)
                sys.exit(1)

        # 1. Los datos de la práctica: las tres cuentas.
        base = tmp / "practica.db"
        correr_bien(DATOS, base)
        eventos, rechazados = leer(base)
        for nombre in json.loads((DATOS / "fuentes.json").read_text("utf-8")):
            lineas = (DATOS / nombre).read_text("utf-8").splitlines()
            ids = [f"{nombre}:{n}" for n in range(1, len(lineas) + 1)]
            hallados = [t[i]["original"] for i in ids for t in (eventos, rechazados) if i in t]
            informar(hallados == lineas, f"práctica, {nombre}: {len(lineas)} líneas, y cada una se puede volver a leer")

        # 2. Líneas nuevas, armadas al azar.
        datos = tmp / "datos"
        datos.mkdir()
        shutil.copy(DATOS / "fuentes.json", datos)
        formatos = {"ingresos.log": "texto", "catalogo.csv": "csv", "agente.jsonl": "json"}
        # A las 22 de allá ya es la una de la mañana siguiente en UTC.
        partes = {n: armar(azar, f, datetime(2026, 11, 20, azar.randrange(22, 24)), 24) for n, f in formatos.items()}

        def escribir():
            for nombre, renglones in partes.items():
                (datos / nombre).write_text("".join(r[0] + "\n" for r in renglones), "utf-8")
            return ({n: [r[0] for r in rs] for n, rs in partes.items()}, {n: esperar(n, rs) for n, rs in partes.items()})

        for nombre, formato in formatos.items():
            repetir(azar, formato, partes[nombre], 3)
            partes[nombre].append(("", None, None))
        base = tmp / "azar.db"
        lineas, esperado = escribir()
        correr_bien(datos, base)
        comparar("al azar", base, lineas, esperado)

        # 3. Otra vez, sin cambios.
        antes = leer(base)
        correr_bien(datos, base)
        informar(leer(base) == antes, "correrlo dos veces deja las tablas iguales")

        # 4. Los archivos crecieron: entra solo lo nuevo, y lo repetido apunta a la primera.
        for nombre, formato in formatos.items():
            partes[nombre] += armar(azar, formato, datetime(2026, 11, 25, 12), 6)
            repetir(azar, formato, partes[nombre], 2)
        lineas, esperado = escribir()
        correr_bien(datos, base)
        comparar("con líneas nuevas", base, lineas, esperado)
    print("Todo bien." if not fallas else f"Fallas: {fallas}. Empezá por la primera.")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
