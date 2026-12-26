"""Escribe el presupuesto de una reparación.

Uso: python presupuesto.py datos/reparacion-6.json [--interna]
Con --interna sale la hoja del taller, con lo que cuesta el repuesto.
"""
import json
import sys
from datetime import date
from pathlib import Path

from taller_fechas import sumar_habiles
from taller_importes import mostrar
from taller_plantillas import completar

PARA_EL_CLIENTE = """Presupuesto de la reparación {numero}
Cliente: {cliente}
Trabajo: {trabajo}
Nota del cliente: {nota}
Total: {total}
Lista el {entrega}
"""

HOJA_INTERNA = """Reparación {numero}, uso interno
Trabajo: {trabajo}
Nota del cliente: {nota}
Repuesto, lo que paga el taller: {repuesto}
Total para el cliente: {total}
"""


def campos(reparacion):
    """Los datos que usan las dos hojas."""
    entrega = sumar_habiles(date.fromisoformat(reparacion["fecha"]), 3)
    return {
        "numero": reparacion["numero"],
        "cliente": reparacion["cliente"],
        "trabajo": reparacion["trabajo"],
        "nota": reparacion["nota"],
        "repuesto": mostrar(reparacion["repuesto"]),
        "total": mostrar(reparacion["total"]),
        "entrega": entrega.strftime("%d/%m/%Y"),
    }


def presupuesto(reparacion):
    return completar(PARA_EL_CLIENTE, campos(reparacion))


def hoja_interna(reparacion):
    return completar(HOJA_INTERNA, campos(reparacion))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    datos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    hoja = hoja_interna if "--interna" in sys.argv[2:] else presupuesto
    print(hoja(datos), end="")
