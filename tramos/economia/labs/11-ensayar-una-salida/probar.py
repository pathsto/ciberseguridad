"""Mantenimiento: corre la práctica, compara con la clase y prueba check.sh."""
import csv
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/11-depender-de-un-proveedor"
fallas = 0


def ver(nombre, bien, detalle=""):
    global fallas
    fallas += not bien
    print("bien  " if bien else "FALLA ", nombre, "" if bien else detalle)


def correr(carpeta, *orden):
    r = subprocess.run(orden, cwd=carpeta, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def como_csv(filas, columnas, **formato):
    texto = io.StringIO()
    escritor = csv.DictWriter(texto, columnas, **formato)
    escritor.writeheader()
    escritor.writerows(filas)
    return texto.getvalue()


with tempfile.TemporaryDirectory() as tmp:
    lab = Path(tmp) / "lab"
    shutil.copytree(LAB, lab, ignore=shutil.ignore_patterns("trabajo"))
    ver("check.sh avisa si falta trabajo/", correr(lab, "bash", "check.sh")[0] == 2)
    ver("preparar.sh crea trabajo/", correr(lab, "bash", "preparar.sh")[0] == 0)
    ver("preparar.sh no pisa trabajo/", correr(lab, "bash", "preparar.sh")[0] != 0)
    trabajo = lab / "trabajo"
    ver("check.sh avisa si falta salida.csv", correr(trabajo, "bash", "../check.sh")[0] != 0)

    # La práctica, y sus salidas publicadas.
    codigo, listo = correr(trabajo, "python3", "pasar.py")
    ver("pasar.py", codigo == 0, listo)
    _, vuelta = correr(trabajo, "python3", "volver.py")
    codigo, control = correr(trabajo, "bash", "../check.sh")
    ver("check.sh acepta salida.csv", codigo == 0, control)
    salida = (trabajo / "salida.csv").read_text(encoding="utf-8")
    ver("201 renglones", len(salida.splitlines()) == 201)
    prueba = trabajo / "prueba.csv"

    def romper(texto):
        prueba.write_bytes(texto.encode("utf-8"))
        return correr(trabajo, "python3", "volver.py", "prueba.csv"), correr(trabajo, "bash", "../check.sh", "prueba.csv")

    lineas = salida.splitlines()
    sin_una = "\n".join(lineas[:1] + lineas[2:]) + "\n"
    cambiadas = salida.replace("2023-03-01,110,", "2023-03-01,130,").replace("2023-03-04,130,", "2023-03-04,110,")
    (_, v1), (c1, k1) = romper(sin_una)
    (_, v2), (c2, k2) = romper(cambiadas)
    ver("falta un registro: lo ven los dos", "NO coinciden" in v1 and c1 == 1, v1 + k1)
    ver("dos cuotas cambiadas: solo check.sh", "NO coinciden" not in v2 and c2 == 1, v2 + k2)

    datos = json.loads((LAB / "inicial/exportacion.json").read_text(encoding="utf-8"))["inscripciones"]
    for idioma in ("", ".en"):
        practica = (CLASE / f"practica{idioma}.md").read_text(encoding="utf-8")
        solucion = re.sub(r"\n {3}(?=\S)", "\n", (CLASE / f"solucion-practica{idioma}.md").read_text(encoding="utf-8"))
        programa = (LAB / "inicial/pasar.py").read_text(encoding="utf-8")
        plano = re.sub(r"(?m)^ {3}", "", practica)
        ver(f"practica{idioma}.md trae pasar.py", programa in plano)
        inicio = "\n".join((LAB / "inicial/pantalla.txt").read_text(encoding="utf-8").splitlines()[:12])
        ver(f"practica{idioma}.md trae la pantalla", inicio in practica)
        for nombre, texto in (("volver.py", vuelta), ("check.sh", control), ("copia 1", v1 + k1), ("copia 2", v2 + k2),
                              ("head", "\n".join(lineas[:4]) + "\n")):
            ver(f"solucion-practica{idioma}.md trae la salida de {nombre}", texto in solucion, texto)

    # La pantalla y la exportación hablan de lo mismo.
    pantalla = (LAB / "inicial/pantalla.txt").read_text(encoding="utf-8")
    ver("la pantalla dice la cantidad y la suma",
        f"{len(datos)} inscripciones · cuotas por {sum(d['cuota'] for d in datos)} ·" in pantalla)
    ver("números distintos", len({d["numero"] for d in datos}) == 200)
    ver("todas traen los mismos datos", len({tuple(d) for d in datos}) == 1)
    meses = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
    for ficha in pantalla.split("\nInscripción ")[1:]:
        campos = dict(re.findall(r"  (\S.*?) \.+ (.+)", ficha))
        d = next(x for x in datos if x["numero"] == ficha[:4])
        anio, mes, dia = d["alta"].split("-")
        ver(f"la pantalla de {d['numero']}", campos == {
            "Persona": d["persona"], "Taller": d["taller"], "Empezó": f"{int(dia)} de {meses[int(mes) - 1]} de {anio}",
            "Cuota por mes": str(d["cuota"]), "Cuota trimestral": str(d["cuota"] * 3),
            "Contacto": d["correo"], "Situación": d["estado"], "Aviso": campos["Aviso"]}, campos)

    # Otras formas válidas y otras que perdieron algo.
    col = list(datos[0])
    copia = lambda **cambio: [{**d, **cambio} for d in datos]
    validas = {
        "columnas en otro orden": como_csv(datos, col[::-1]),
        "filas en otro orden": como_csv(datos[::-1], col),
        "punto y coma": como_csv(datos, col, delimiter=";"),
        "tabulación": como_csv(datos, col, delimiter="\t"),
        "con BOM": "\ufeff" + salida,
        "todo entre comillas": como_csv(datos, col, quoting=csv.QUOTE_ALL),
        "saltos de línea de Unix": como_csv(datos, col, lineterminator="\n"),
        "una columna de más": como_csv(copia(aviso=""), col + ["aviso"]),
        "cuotas con decimales": como_csv([{**d, "cuota": f"{d['cuota']}.00"} for d in datos], col),
        "cuotas con coma decimal": como_csv([{**d, "cuota": f"{d['cuota']},00"} for d in datos], col, delimiter=";"),
    }
    otra = [dict(d) for d in datos]
    otra[5]["estado"] = "otra"
    invalidas = {
        "vacío": "",
        "solo el encabezado": ",".join(col) + "\n",
        "sin una columna": como_csv(datos, col[:-1], extrasaction="ignore"),
        "un registro repetido": como_csv(datos + datos[:1], col),
        "uno repetido y otro perdido": como_csv(datos[:-1] + datos[:1], col),
        "un registro inventado": como_csv(datos + [{**datos[0], "numero": "0999"}], col),
        "sin los ceros": como_csv([{**d, "numero": str(int(d["numero"]))} for d in datos], col),
        "una situación cambiada": como_csv(otra, col),
        "sin comillas": salida.replace('"', ""),
        "sin acentos": salida.replace("ó", "o").replace("í", "i"),
        "cuota vacía": salida.replace("2023-03-01,110,", "2023-03-01,,"),
        "un renglón cortado": salida.rstrip()[:-30] + "\n",
        "una exportación sin pasar": (LAB / "inicial/exportacion.json").read_text(encoding="utf-8"),
    }
    for nombre, texto in validas.items():
        codigo, dicho = romper(texto)[1]
        ver(f"acepta: {nombre}", codigo == 0, dicho)
    for nombre, texto in invalidas.items():
        codigo, dicho = romper(texto)[1]
        ver(f"rechaza: {nombre}", codigo == 1 and "Traceback" not in dicho, dicho)
    prueba.write_bytes(salida.encode("latin-1"))
    codigo, dicho = correr(trabajo, "bash", "../check.sh", "prueba.csv")
    ver("rechaza: otra codificación", codigo == 1 and "Traceback" not in dicho, dicho)

sys.exit(bool(fallas))
