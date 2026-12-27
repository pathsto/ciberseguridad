"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import csv
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/05-mejor-que-que"
TIPOS = ("ingreso", "correo", "programa", "descarga")
REFERENCIA = ("5", "descarga", "30")
REPARTO = ("agente", "agente", "persona", "persona")
problemas = 0


def exigir(bien, texto):
    global problemas
    problemas += not bien
    print("bien " if bien else "MAL  ", texto)


def bloques(archivo, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", (CLASE / archivo).read_text("utf-8"), re.M | re.S)


def correr(carpeta, *partes):
    entorno = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=120, env=entorno)
    return r.returncode, r.stdout + r.stderr


def criterio(carpeta, perdidos, ninguno, de_mas):
    (carpeta / "criterio.txt").write_text(f"perdidos: {perdidos}\nninguno de: {ninguno}\nde más: {de_mas}\n", "utf-8")
    (carpeta / "criterio-usado.txt").unlink(missing_ok=True)


def repartir(carpeta, *quienes):
    (carpeta / "reparto.txt").write_text("".join(f"{t}: {q}\n" for t, q in zip(TIPOS, quienes)), "utf-8")


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def cumplen(salida):
    """Qué formas cumplen el criterio, según lo que muestra correr.py."""
    parte = salida.split("\nCon tu criterio:", 1)[1]
    return [m.strip() for m in re.findall(r"^  (.{20})cumple$", parte, re.M)]


def principal():
    print("Python", sys.version.split()[0])
    exigir(sys.version_info >= (3, 9), "Python 3.9 o posterior")
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "lab"
        shutil.copytree(LAB, carpeta, ignore=shutil.ignore_patterns("__pycache__", "criterio-usado.txt"))
        probar_datos(carpeta)
        probar(carpeta)
    if problemas:
        sys.exit(f"\nProblemas: {problemas}")
    print("\nTodo como se espera.")


def probar_datos(carpeta):
    print("\n== los datos")
    for numero, cuantos in ((1, 20), (2, 30)):
        with open(carpeta / f"tanda-{numero}.csv", encoding="utf-8", newline="") as archivo:
            filas = list(csv.DictReader(archivo))
        exigir(len(filas) == 200 == len({f["id"] for f in filas}), f"tanda {numero}: 200 alertas sin repetir")
        exigir(sum(f["problema"] == "si" for f in filas) == cuantos, f"tanda {numero}: {cuantos} problemas")
        exigir(all(f["regla"] == ("escalar" if int(f["puntaje"]) >= 8 else "cerrar") for f in filas),
               f"tanda {numero}: la regla escala desde 8 puntos")
        exigir(all(f["cerrar_todo"] == "cerrar" for f in filas), f"tanda {numero}: cerrar todo cierra todo")
        exigir(all(f["sola"] == f["con_agente"] for f in filas if f["tipo"] == "programa"),
               f"tanda {numero}: en programas decidieron siempre igual")


def probar(carpeta):
    cuentas = carpeta / "cuentas.py"

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 20." in salida, "sin completar, revisar.py marca las veinte")
    codigo, salida = correr(carpeta, "correr.py", "1")
    exigir(codigo == 1 and "completá criterio.txt" in salida, "correr.py pide primero el criterio")
    criterio(carpeta, *REFERENCIA)
    codigo, salida = correr(carpeta, "correr.py", "2")
    exigir(codigo == 1 and "completá reparto.txt" in salida, "la segunda tanda pide el reparto")
    for pedido, falta in (((), "contar"), (("distintas",), "distintas"), (("costo",), "costo")):
        exigir(f"Falta escribir {falta} " in correr(carpeta, "correr.py", "1", *pedido)[1], f"avisa que falta {falta}")
    exigir("Uso:" in correr(carpeta, "correr.py", "3")[1], "un pedido que no existe muestra el uso")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    buena = es[0]
    cuentas.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    guardadas = {a: [b.strip() for b in bloques(a, "text")] for a in ("practica.md", "practica.en.md")}
    repartir(carpeta, *REPARTO)
    for pedido in ("1", "1 distintas", "1 costo", "1 reparto", "2", "2 costo"):
        codigo, salida = correr(carpeta, "correr.py", *pedido.split())
        for archivo, textos in guardadas.items():
            exigir(codigo == 0 and salida.strip() in textos, f"correr.py {pedido}: es la salida guardada en {archivo}")

    probar_criterios(carpeta)

    print("\n== otras versiones correctas")
    criterio(carpeta, *REFERENCIA)
    referencia = correr(carpeta, "correr.py", "1")[1], correr(carpeta, "correr.py", "1", "costo")[1]
    for nombre, texto in correctas(buena).items():
        cuentas.write_text(texto, "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0, nombre)
        exigir((correr(carpeta, "correr.py", "1")[1], correr(carpeta, "correr.py", "1", "costo")[1]) == referencia,
               nombre + ", con la primera tanda")

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena).items():
        cuentas.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    cuentas.write_text(cambiar(buena, 'alerta[forma] == "cerrar"', 'alerta[forma] == "escalar"'), "utf-8")
    exigir("No cierra" in correr(carpeta, "correr.py", "1")[1], "correr.py avisa si perdidos y encontrados no cierran")
    cuentas.write_text(buena, "utf-8")


def probar_criterios(carpeta):
    print("\n== los criterios de la solución, y otros")
    sola, agente, reparto = "Elsa sola", "Elsa con el agente", "tu reparto"
    for numeros, primera, segunda in (
            (REFERENCIA, [sola, reparto], [sola, reparto]),
            (("5", "correo", "30"), [agente, reparto], [reparto]),
            (("5", "ingreso", "30"), [], [reparto]),
            (("5", "programa", "30"), [], []),
            (("4", "descarga", "30"), [reparto], [sola, reparto]),
            (("5", "descarga", "20"), [reparto], [sola, reparto]),
            (("0", "todos", "0"), [], [])):
        criterio(carpeta, *numeros)
        salidas = [cumplen(correr(carpeta, "correr.py", *p)[1]) for p in (("1", "reparto"), ("2",))]
        exigir(salidas == [primera, segunda], f"criterio {' / '.join(numeros)}: {salidas}")

    print("\n== formas de escribir los archivos")
    criterio(carpeta, *REFERENCIA)
    normal = correr(carpeta, "correr.py", "2")[1]
    for escrito in (("hasta 5", "descargas", "Hasta 30."), ("5", "Download", "30"), ("5", "downloads", "up to 30")):
        criterio(carpeta, *escrito)
        exigir(correr(carpeta, "correr.py", "2")[1] == normal, f"criterio: {escrito}")
    criterio(carpeta, "cero", "ingresos, correos y descargas", "12")
    exigir("hasta 0 perdidos, ninguno de ingreso, correo, descarga, hasta 12 de más" in correr(carpeta, "correr.py", "1")[1],
           "criterio con varios tipos")
    for escrito in (("", "descarga", "30"), ("5 %", "descarga", "30"), ("5", "", "30"), ("5", "wifi", "30"),
                    ("5", "descarga", "-3"), ("5", "descarga", "pocas"), ("entre 3 y 5", "descarga", "30")):
        criterio(carpeta, *escrito)
        codigo, salida = correr(carpeta, "correr.py", "1")
        exigir(codigo == 1 and "completá criterio.txt" in salida, f"criterio que no se entiende: {escrito}")
    criterio(carpeta, *REFERENCIA)
    for quienes in (("agent", "agent", "person", "more cases"), ("Agente", "con el agente", "más casos", "Elsa sola")):
        repartir(carpeta, *quienes)
        exigir(correr(carpeta, "correr.py", "2")[1] == normal, f"reparto: {quienes}")
    repartir(carpeta, "agente", "agente", "nadie", "")
    exigir("programa, descarga" in correr(carpeta, "correr.py", "2")[1], "reparto: dice qué renglones faltan")
    repartir(carpeta, *REPARTO)
    correr(carpeta, "correr.py", "1")
    archivo = carpeta / "criterio.txt"
    archivo.write_text(archivo.read_text("utf-8").replace("perdidos: 5", "perdidos: 9"), "utf-8")
    exigir("Antes decía: hasta 5 perdidos" in correr(carpeta, "correr.py", "1")[1], "avisa si el criterio cambió")


def correctas(buena):
    contar = buena.split("def distintas", 1)[0]
    distintas = "def distintas" + buena.split("def distintas", 1)[1].split("def costo", 1)[0]
    costo = "def costo" + buena.split("def costo", 1)[1]
    return {
        "contar con sumas": cambiar(buena, contar, '''def contar(alertas, forma):
    perdidos = sum(a["problema"] == "si" and a[forma] == "cerrar" for a in alertas)
    de_mas = sum(a["problema"] == "no" and a[forma] == "escalar" for a in alertas)
    return [len(alertas) - perdidos - de_mas, perdidos, de_mas]


'''),
        "distintas con for, y un conjunto": cambiar(buena, distintas, '''def distintas(alertas, una, otra):
    ids = set()
    for a in alertas:
        if a[una] == a[otra]:
            continue
        ids.add(a["id"])
    return ids


'''),
        "costo en dos sumas": cambiar(buena, costo, '''def costo(alertas, forma, costos):
    minutos = modelo = 0.0
    for a in alertas:
        minutos += costos["minutos"][forma][a["tipo"]]
        modelo += costos["modelo"][forma][a["tipo"]]
    return minutos * costos["minuto"] + modelo + contar(alertas, forma)[2] * costos["minutos_de_mas"] * costos["minuto"]
'''),
    }


def incorrectas(buena):
    de_mas = 'alerta["problema"] == "no" and alerta[forma] == "escalar":\n            minutos'
    return {
        "cuenta los encontrados como perdidos": cambiar(buena, 'alerta[forma] == "cerrar"', 'alerta[forma] == "escalar"'),
        "devuelve perdidos y de más al revés": cambiar(buena, "return aciertos, perdidos, de_mas",
                                                       "return aciertos, de_mas, perdidos"),
        "cuenta como acierto solo los problemas encontrados": cambiar(
            buena, "        else:\n            aciertos += 1",
            '        elif alerta["problema"] == "si":\n            aciertos += 1'),
        "devuelve el porcentaje de aciertos": cambiar(buena, "return aciertos, perdidos, de_mas",
                                                      "return aciertos / max(len(alertas), 1), perdidos, de_mas"),
        "el return quedó adentro del for": cambiar(buena, "    return aciertos, perdidos, de_mas",
                                                   "        return aciertos, perdidos, de_mas"),
        "distintas da las iguales": cambiar(buena, "alerta[una] != alerta[otra]", "alerta[una] == alerta[otra]"),
        "distintas mira solo los problemas": cambiar(buena, "alerta[una] != alerta[otra]",
                                                     'alerta[una] != alerta[otra] and alerta["problema"] == "si"'),
        "distintas da cuántas son": cambiar(buena, 'return [alerta["id"] for alerta in alertas if alerta[una] != alerta[otra]]',
                                            "return sum(a[una] != a[otra] for a in alertas)"),
        "distintas da las que alguna erró": cambiar(buena, "if alerta[una] != alerta[otra]",
                                                    'if "cerrar" in (alerta[una], alerta[otra])'),
        "costo olvida el modelo": cambiar(buena, ' + costos["modelo"][forma][tipo]', ""),
        "costo no suma lo escalado de más": cambiar(buena, 'minutos += costos["minutos_de_mas"]', "pass"),
        "costo suma toda escalada": cambiar(buena, de_mas, 'alerta[forma] == "escalar":\n            minutos'),
        "costo suma los problemas perdidos": cambiar(buena, de_mas,
                                                     '(alerta["problema"] == "no") == (alerta[forma] == "escalar"):\n            minutos'),
        "costo suma los minutos sin ponerles precio": cambiar(buena, ' * costos["minuto"]', ""),
        "costo usa siempre los minutos de sola": cambiar(buena, 'costos["minutos"][forma]', 'costos["minutos"]["sola"]'),
        "costo da el promedio": cambiar(buena, "    return total\n", "    return total / max(len(alertas), 1)\n"),
        "no se puede cargar": cambiar(buena, "    total = 0\n", "      total = 0\n"),
    }


if __name__ == "__main__":
    principal()
