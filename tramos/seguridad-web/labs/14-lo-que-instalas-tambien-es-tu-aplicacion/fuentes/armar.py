"""Mantenimiento: arma los wheels de la práctica a partir de esta carpeta. Uso: armar.py [destino].

Siempre da los mismos bytes: sin comprimir, con fecha fija y en el mismo orden.
No usa pip ni ninguna herramienta de empaquetado: un wheel es un zip con unos archivos de texto.
"""
import base64
import hashlib
import sys
import zipfile
from io import BytesIO
from pathlib import Path

FUENTES = Path(__file__).resolve().parent
DEPENDE = {"taller_plantillas": "Requires-Dist: taller-textos>=1.0\n"}


def huella(contenido):
    return base64.urlsafe_b64encode(hashlib.sha256(contenido).digest()).rstrip(b"=").decode()


def wheel(nombre, version, codigo):
    """Los bytes de un wheel con un solo módulo."""
    info = f"{nombre}-{version}.dist-info"
    archivos = {
        f"{nombre}.py": codigo,
        f"{info}/METADATA": (
            f"Metadata-Version: 2.1\nName: {nombre.replace('_', '-')}\nVersion: {version}\n"
            "Summary: Paquete ficticio de una practica de Paths To\nRequires-Python: >=3.10\n"
            + DEPENDE.get(nombre, "")).encode(),
        f"{info}/WHEEL": b"Wheel-Version: 1.0\nGenerator: armar\nRoot-Is-Purelib: true\nTag: py3-none-any\n",
    }
    lista = "".join(f"{ruta},sha256={huella(dato)},{len(dato)}\n" for ruta, dato in archivos.items())
    archivos[f"{info}/RECORD"] = (lista + f"{info}/RECORD,,\n").encode()
    salida = BytesIO()
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_STORED) as z:
        for ruta, dato in archivos.items():
            entrada = zipfile.ZipInfo(ruta, (2027, 1, 4, 9, 0, 0))
            entrada.create_system = 3
            entrada.external_attr = 0o100644 << 16
            z.writestr(entrada, dato)
    return salida.getvalue()


def todos():
    """Cada ruta relativa a inicial/, con sus bytes."""
    resultado = {}
    for carpeta in sorted(FUENTES.glob("taller_*")):
        nombre, version = carpeta.name.split("-")
        archivo = f"{carpeta.name}-py3-none-any.whl"
        codigo = (carpeta / f"{nombre}.py").read_bytes()
        resultado[f"paquetes/{archivo}"] = wheel(nombre, version, codigo)
        cambiado = FUENTES / "cambiado" / carpeta.name / f"{nombre}.py"
        resultado[f"espejo/{archivo}"] = wheel(
            nombre, version, cambiado.read_bytes() if cambiado.exists() else codigo)
    return resultado


if __name__ == "__main__":
    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else FUENTES.parent / "inicial"
    for ruta, dato in todos().items():
        (destino / ruta).parent.mkdir(parents=True, exist_ok=True)
        (destino / ruta).write_bytes(dato)
        print(hashlib.sha256(dato).hexdigest(), ruta)
