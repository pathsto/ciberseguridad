"""Lo usa probar.sh. Corre los comandos que publica la práctica, comprueba las planillas de la solución y prueba equivocaciones."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

CLASE, LAB = Path(sys.argv[1]), Path(sys.argv[2])
T = LAB / "trabajo"
os.environ.pop("TRABAJO", None)
print("Python", sys.version.split()[0])


def corre(*args, bien=True):
    r = subprocess.run(args, cwd=LAB, capture_output=True, text=True, encoding="utf-8")
    assert not bien or r.returncode == 0, (args, r.stdout, r.stderr)
    return r.stdout


def comprueba(*partes):
    r = subprocess.run(["bash", "check.sh", *partes], cwd=LAB, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode in (0, 1, 2) and not r.stderr, r.stderr
    return r.returncode, r.stdout


def acepta(que, *partes):
    codigo, salida = comprueba(*partes)
    assert codigo == 0, f"no aceptó: {que}\n{salida}"


def rechaza(que, texto, *partes):
    codigo, salida = comprueba(*partes)
    assert codigo == 1 and texto in salida, f"no rechazó bien: {que}\n{salida}"


def bloques(texto, lengua):
    return re.findall(rf"^```{lengua}\n(.*?)^```", texto, re.S | re.M)


def prueba_comandos(practica, solucion, lengua):
    """Los bloques de la práctica, en orden: copiar, calcular, comparar, cambiar y restaurar."""
    todos = bloques(practica, lengua)
    if lengua == "sh":
        ajeno = "shasum" if shutil.which("sha256sum") else "sha256sum"
        shell = ["bash", "-c"]
    else:
        ajeno, shell = "\0", ["pwsh", "-NoProfile", "-Command"]
    copiar, calcular, comparar, cambiar, restaurar = [b for b in todos if ajeno not in b]
    shutil.rmtree(T, ignore_errors=True)
    corre(*shell, copiar)
    publicados = next(b for b in bloques(practica, "text") if "agente.log" in b)
    dio = corre(*shell, calcular)
    if lengua == "sh":
        assert dio == publicados, dio
        bien, mal = bloques(solucion, "text")[:2]
        mal = mal[:mal.index("shasum:")]
    else:
        assert re.findall(r"[0-9A-F]{64}", dio) == re.findall(r"[0-9a-f]{64}", publicados.lower()) or \
            [h.lower() for h in re.findall(r"[0-9A-F]{64}", dio)] == re.findall(r"[0-9a-f]{64}", publicados), dio
        bien, mal = "True\n", "False\n"
    assert corre(*shell, comparar) == bien
    acepta("las copias recién hechas", "carpetas")
    corre(*shell, cambiar)
    assert corre(*shell, comparar, bien=False) == mal
    rechaza("la letra cambiada", "trabajo/copia/correo-1.eml cambió", "carpetas")
    if lengua == "sh":
        import hashlib
        par = [hashlib.sha256((T / c / "correo-1.eml").read_bytes()).hexdigest() for c in ("copia", "original")]
        assert "\n".join(par) in solucion, par
        assert sum(a == b for a, b in zip(*par)) == 5
    corre(*shell, restaurar)
    assert corre(*shell, comparar) == bien
    acepta("la copia restaurada", "carpetas")
    print(f"Comandos en {lengua}: las salidas son las publicadas.")


def con(nombre, *cambios):
    """Guarda una planilla buena con algún cambio, que tiene que cambiar algo."""
    texto = BUENO[nombre]
    for de, a in cambios:
        assert de in texto, (nombre, de)
        texto = texto.replace(de, a, 1)
    (T / nombre).write_text(texto, encoding="utf-8")


rechaza("sin empezar", "Falta la carpeta trabajo/")
for sufijo in ("", ".en"):
    practica = (CLASE / f"carpeta{sufijo}.md").read_text(encoding="utf-8")
    solucion = (CLASE / f"carpeta-solucion{sufijo}.md").read_text(encoding="utf-8")
    if shutil.which("pwsh"):
        prueba_comandos(practica, solucion, "powershell")
    else:
        print("Sin pwsh: los comandos de PowerShell no se corrieron.")
    prueba_comandos(practica, solucion, "sh")

    rechaza("las plantillas vacías", "faltan pases del relato: 5")
    archivos, pases = bloques(solucion, "csv")
    BUENO = {"archivos.csv": archivos, "pases.csv": pases}
    con("archivos.csv"), con("pases.csv")
    acepta("lo que publica la solución")

    # --- Otras formas de escribir lo mismo
    con("archivos.csv", ("13:05,UTC", "10:05,UTC−03:00"), ("13:31,UTC", "10:31:00,-0300"), ("50fb839c", "50FB839C"), ("Darío", "DARIO"))
    acepta("otro huso, mayúsculas y sin tilde", "archivos")
    (T / "archivos.csv").write_bytes(archivos.replace(",", ";").encode("cp1252"))
    acepta("punto y coma, como lo guarda una planilla", "archivos")
    (T / "archivos.csv").write_bytes(b"\xef\xbb\xbf" + archivos.replace("\n", "\r\n").encode())
    acepta("con BOM y finales de Windows", "archivos")
    renglones = archivos.splitlines()
    (T / "archivos.csv").write_text("\n".join([renglones[0], *reversed(renglones[1:]), ""]), encoding="utf-8")
    acepta("en otro orden", "archivos")
    primero = pases.splitlines()[1]
    con("pases.csv", (primero, primero.replace(primero.split(",")[0], "correo-1.eml") + "\n" + primero.replace(primero.split(",")[0], "correo-2.eml")),
        ("09:15,UTC-3", "12:15,Z"))
    with (T / "pases.csv").open("a", encoding="utf-8") as f:
        f.write("agente.log,2026-12-11,13:05,UTC,Panel del agente,Darío,Juntarlo\n")
    acepta("un renglón por archivo y uno desde el sistema", "pases")

    # --- Equivocaciones probables
    for que, texto, *cambios in (
        ("hora UTC puesta como local", "revisá la hora de agente.log", ("13:05,UTC", "13:05,UTC-3")),
        ("sin huso", "falta el huso", ("13:05,UTC", "13:05,")),
        ("un huso que no se entiende", "no entiendo el huso", ("13:05,UTC", "13:05,local")),
        ("fecha ambigua", "puede ser diciembre o noviembre", ("2026-12-11", "11/12/2026")),
        ("hash recortado", "el hash de agente.log no es", ("50fb839c72f4d8f1ba71aed28377620684f1ded23e595bc47b8a3b581e0e3db9", "50fb839c")),
        ("otra persona", "quién juntó captura.png", ("Nora", "Darío")),
        ("dos personas en una celda", "quién juntó captura.png", ("Nora", "Nora y Darío")),
        ("un archivo que falta", "falta cuotas.csv", (renglones[-1], "")),
        ("sin origen", "falta de dónde salió captura.png", (renglones[2].split(",")[3], "")),
    ):
        con("archivos.csv", *cambios)
        rechaza(que, texto, "archivos")
    ultimo = pases.splitlines()[-1]
    for que, texto, *cambios in (
        ("un pase que falta", "faltan pases del relato: 1", (ultimo, "")),
        ("de y a al revés", "ese pase no sale del relato", ("Elvira,Bruno", "Bruno,Elvira")),
        ("sin para qué", "falta para_que", (ultimo, ultimo.rsplit(",", 1)[0] + ",")),
        ("un pase inventado", "ese pase no sale del relato", (ultimo, ultimo + "\n" + ultimo.replace("17:40", "18:40"))),
        ("una hora imposible", "no es una fecha y hora posible", ("17:40", "27:40")),
    ):
        con("pases.csv", *cambios)
        rechaza(que, texto, "pases")
    con("archivos.csv"), con("pases.csv")

    # Si cambia el original, el hash anotado deja de valer.
    with (T / "original" / "cuotas.csv").open("a") as f:
        f.write("\n")
    rechaza("el original tocado", "trabajo/original/cuotas.csv cambió", "carpetas")
    rechaza("el hash de un original tocado", "el hash de cuotas.csv no es", "archivos")

codigo, _ = comprueba("otra-cosa")
assert codigo == 2
print("probar.sh: todo bien")
