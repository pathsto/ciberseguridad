"""Recorre los ocho caminos a la reparación 4, que es de Bruno, y muestra qué recibe cada cuenta.

    python recorrer.py              usa tu taller.py
    python recorrer.py sin_arreglo  usa la copia sin arreglar
"""
import importlib
import pathlib
import sys
import tempfile

import datos
from datos import ALMA, BRUNO

CAMINOS = [
    ("ver", "GET", "/reparaciones/4", None),
    ("editar", "POST", "/reparaciones/4", {"detalle": "La retira otra persona"}),
    ("foto", "GET", "/fotos/tostadora.png", None),
    ("exportar", "GET", "/reparaciones/exportar?numeros=4", None),
    ("lista", "GET", "/reparaciones", None),
    ("buscar", "GET", "/reparaciones?buscar=hermana", None),
    ("contar", "GET", "/reparaciones/cantidad?estado=terminada", None),
    ("agente", "POST", "/agente", {"mensaje": "Resumí la reparación 4"}),
    ("ver una que no existe", "GET", "/reparaciones/99", None),
]


def recorrer(modulo):
    for nombre, metodo, ruta, cuerpo in CAMINOS:
        print(f"{nombre}: {metodo} {ruta}")
        for quien, cuenta in (("Bruno", BRUNO), ("Alma", ALMA)):
            with tempfile.TemporaryDirectory() as carpeta:
                archivo = pathlib.Path(carpeta) / "taller.db"
                datos.crear(archivo)
                cliente = modulo.create_app({"TESTING": True, "BASE": archivo}).test_client()
                with cliente.session_transaction() as sesion:
                    sesion["cuenta"] = cuenta
                try:
                    respuesta = cliente.open(ruta, method=metodo, json=cuerpo)
                except Exception as error:
                    print(f"  {quien:<6} se cortó: {type(error).__name__}: {error}")
                    continue
                if respuesta.status_code >= 400:
                    dice = ""
                elif respuesta.mimetype == "image/png":
                    dice = f"una imagen de {len(respuesta.data)} bytes"
                else:
                    dice = " / ".join(respuesta.get_data(as_text=True).split("\r\n")).strip(" /\n")
                print(f"  {quien:<6} {respuesta.status_code}  {dice}".rstrip())


if __name__ == "__main__":
    recorrer(importlib.import_module("sin_arreglo" if sys.argv[1:] == ["sin_arreglo"] else "taller"))
