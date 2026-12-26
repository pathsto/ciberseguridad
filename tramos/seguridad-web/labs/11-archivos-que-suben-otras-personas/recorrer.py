"""Sube los archivos de generar.py y muestra dónde termina cada uno y cómo vuelve.

    python recorrer.py              usa tu taller.py
    python recorrer.py sin_arreglo  usa la copia sin arreglar
"""
import importlib
import io
import re
import sys
import tempfile

import datos
from datos import ALMA, BRUNO
from generar import ENVIOS

NOMBRES = dict(datos.CUENTAS)


def cliente_de(app, cuenta=None):
    cliente = app.test_client()
    if cuenta is not None:
        with cliente.session_transaction() as sesion:
            sesion["cuenta"] = cuenta
    return cliente


def subir(app, envio):
    """Sube un archivo y devuelve su número, o None, y el código de la respuesta."""
    respuesta = cliente_de(app, envio.cuenta).post(
        f"/reparaciones/{envio.reparacion}/archivos",
        data={"archivo": (io.BytesIO(envio.contenido), envio.nombre, envio.tipo)})
    numero = respuesta.get_json()["archivo"] if respuesta.status_code == 201 else None
    return numero, respuesta.status_code


def corto(ruta):
    """Cambia un nombre al azar, que es distinto en cada corrida, por un texto fijo."""
    return re.sub(r"[\w-]{16,}", "(al azar)", ruta)


def como_vuelve(respuesta, enviado):
    if respuesta.status_code != 200:
        return str(respuesta.status_code)
    cabeceras = respuesta.headers
    descarga = cabeceras.get("Content-Disposition", "").startswith("attachment")
    return ", ".join([
        f"200 {respuesta.mimetype}",
        "se descarga" if descarga else "se muestra",
        "con nosniff" if cabeceras.get("X-Content-Type-Options") == "nosniff" else "sin nosniff",
        "igual al enviado" if respuesta.data == enviado else "NO es el que se envió"])


def recorrer(modulo):
    with tempfile.TemporaryDirectory() as carpeta:
        datos.crear(carpeta)
        app = modulo.create_app({"TESTING": True, "CARPETA": carpeta})
        numeros = {}
        print("== Al subir")
        for envio in ENVIOS:
            antes = datos.en_disco(carpeta)
            numeros[envio.clave], codigo = subir(app, envio)
            despues = datos.en_disco(carpeta)
            pasos = [f"{'nuevo' if ruta not in antes else 'REEMPLAZA'} {corto(ruta)}"
                     for ruta in despues if despues[ruta] != antes.get(ruta)]
            quien = f"{NOMBRES[envio.cuenta]}, reparación {envio.reparacion}"
            print(f"{envio.clave:<12} {quien:<21} {codigo}  {', '.join(pasos) or 'no guarda nada'}")
        print("== Al devolver")
        for envio in ENVIOS:
            if numeros[envio.clave] is None:
                continue
            otra = BRUNO if envio.cuenta == ALMA else ALMA
            for cuenta in (envio.cuenta, otra):
                respuesta = cliente_de(app, cuenta).get(f"/archivos/{numeros[envio.clave]}", buffered=True)
                print(f"{envio.clave:<12} {NOMBRES[cuenta]:<6} {como_vuelve(respuesta, envio.contenido)}")
        print("== Lo público, sin entrar")
        logo = cliente_de(app).get("/publico/logo.png", buffered=True).data
        print("el logo del taller:", "el de siempre" if logo == datos.LOGO else "CAMBIADO")
        radio = cliente_de(app).get("/publico/fotos/radio.png", buffered=True).status_code
        print("/publico/fotos/radio.png, la foto de Alma:", radio)


if __name__ == "__main__":
    recorrer(importlib.import_module("sin_arreglo" if sys.argv[1:] == ["sin_arreglo"] else "taller"))
