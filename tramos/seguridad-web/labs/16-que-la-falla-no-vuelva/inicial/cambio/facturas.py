"""La factura de cada reparación."""
from flask import Blueprint, abort

from .base import abierta
from .ingreso import permitir
from .reparaciones import texto_plano

rutas = Blueprint("facturas", __name__)


@rutas.get("/reparaciones/<int:numero>/factura")
@permitir("cliente")
def ver(numero):
    factura = abierta().execute(
        "SELECT total FROM facturas WHERE reparacion_id = ?", (numero,)).fetchone()
    if factura is None:
        abort(404)
    return texto_plano(f"Factura de la reparación {numero}. Total: {factura['total']}.")
