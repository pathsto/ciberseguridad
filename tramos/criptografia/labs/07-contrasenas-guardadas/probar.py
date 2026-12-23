"""Mantenimiento: extrae los programas de la clase, los corre por las dos rutas y prueba comprobar.py."""
import os
import platform
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cryptography
from cryptography.hazmat.backends.openssl import backend

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "07-contrasenas-guardadas"
BLOQUE = re.compile(r"^```python\n(# (\w+\.py)([^\n]*)\n.*?)^```$", re.M | re.S)
CONTROL = {"A": "32ca1f2411258461", "B": "6751890f9a82faac"}


def programas(sufijo):
    hallados = {}
    for archivo in ("practica", "solucion-practica"):
        for cuerpo, nombre, nota in BLOQUE.findall((clase / f"{archivo}{sufijo}.md").read_text("utf-8")):
            assert nombre + nota not in hallados, nombre + nota
            hallados[nombre + nota] = cuerpo
    return hallados


def normal(texto):
    texto = re.sub(r"\b[0-9a-f]{8}\b", "HEX", texto)
    return re.sub(r"[\d.]+ por segundo", "N por segundo", texto)


es = programas("")
assert set(es) == {"lenta.py, ruta A", "lenta.py, ruta B", "medir.py", "taller.py", "subir.py",
                   "cuentas.py, para completar", "cuentas.py"}, set(es)
assert programas(".en") == es, "los programas en inglés no son los mismos"

SUBIR = ('    if registro["costo"] != costo_actual:\n'
         "        alta(tabla, usuario, contrasena, costo_actual)\n")
COMPARA = ('    if not hmac.compare_digest(resultado.hex(), registro["resultado"]):\n'
           "        return False\n")
buena = es["cuentas.py"]
assert SUBIR in buena and COMPARA in buena
parte_4 = buena.replace(SUBIR, "")
malas = {
    "la de la parte 4, que no sube el costo": parte_4,
    "sube antes de comprobar": buena.replace(SUBIR, "").replace(
        '    registro = tabla[usuario]\n    salt = bytes',
        SUBIR.replace('registro["costo"]', 'tabla[usuario]["costo"]') + '    registro = tabla[usuario]\n    salt = bytes'),
    "salt fijo": buena.replace("secrets.token_bytes(16)", "bytes(16)"),
    "calcula con el costo actual y no con el guardado": buena.replace(
        'calcular(contrasena, salt, registro["costo"])', "calcular(contrasena, salt, costo_actual)"),
    "cambia el costo escrito y no recalcula": buena.replace(
        "        alta(tabla, usuario, contrasena, costo_actual)\n", '        registro["costo"] = costo_actual\n'),
    "recalcula en cada ingreso": buena.replace(SUBIR, "    alta(tabla, usuario, contrasena, costo_actual)\n"),
    "guarda también la contraseña": buena.replace('{"funcion": FUNCION,', '{"clave": contrasena, "funcion": FUNCION,'),
    "no contempla la cuenta que no existe": buena.replace(
        "    if usuario not in tabla:\n        return False\n", ""),
}
assert all(m != buena for m in malas.values()) and len(set(malas.values())) == len(malas)

print("Python", sys.version)
print("cryptography", cryptography.__version__, "con", backend.openssl_version_text())
print(platform.platform(), platform.machine(), flush=True)

with tempfile.TemporaryDirectory() as tmp:
    carpetas = {}
    for ruta in "AB":
        carpetas[ruta] = Path(tmp) / ruta
        carpetas[ruta].mkdir()
        (carpetas[ruta] / "lenta.py").write_text(es[f"lenta.py, ruta {ruta}"], "utf-8")
        for nombre in ("medir.py", "taller.py", "subir.py"):
            (carpetas[ruta] / nombre).write_text(es[nombre], "utf-8")

    def correr(ruta, nombre, cuentas=buena):
        (carpetas[ruta] / "cuentas.py").write_text(cuentas, "utf-8")
        r = subprocess.run([sys.executable, "-B", nombre], cwd=carpetas[ruta], text=True, timeout=120,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(f"\n--- ruta {ruta}: {nombre}\n{r.stdout}", end="", flush=True)
        assert r.returncode == 0
        return r.stdout

    # Medir va de a uno: dos a la vez se molestan.
    for ruta in "AB":
        assert f"control: {CONTROL[ruta]}\n" in correr(ruta, "medir.py")
    for ruta in "AB":
        salidas = [correr(ruta, "taller.py", parte_4), correr(ruta, "subir.py")]
        if ruta == "A":
            for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
                texto = normal((clase / archivo).read_text("utf-8"))
                for salida in salidas:
                    assert normal(salida).strip() in texto, f"{archivo} no trae esta salida:\n{salida}"
    fijo = correr("A", "taller.py", malas["salt fijo"]).splitlines()
    assert fijo[0].split()[-2:] == fijo[2].split()[-2:], "con salt fijo tenían que quedar iguales"

    def comprobar(ruta, cuentas):
        with tempfile.TemporaryDirectory() as otra:
            (Path(otra) / "lenta.py").write_text(es[f"lenta.py, ruta {ruta}"], "utf-8")
            (Path(otra) / "cuentas.py").write_text(cuentas, "utf-8")
            r = subprocess.run(["sh", str(lab / "check.sh"), otra], text=True, capture_output=True, timeout=120,
                               env={**os.environ, "PYTHON": sys.executable})
            return r.returncode, r.stdout + r.stderr

    with ThreadPoolExecutor(3) as grupo:
        aciertos = {ruta: grupo.submit(comprobar, ruta, buena) for ruta in "AB"}
        rechazos = {motivo: grupo.submit(comprobar, "A", mala) for motivo, mala in malas.items()}
    for ruta, corrida in aciertos.items():
        codigo, salida = corrida.result()
        print(f"\n--- check.sh con la solución, ruta {ruta}\n{salida}", end="")
        assert codigo == 0
    print()
    for motivo, corrida in rechazos.items():
        codigo, salida = corrida.result()
        assert codigo != 0 and "FALLA" in salida, motivo
        print("check.sh rechaza:", motivo, "|", salida.count("FALLA"), "fallas")
print("Todo coincide con lo publicado en la clase.")
