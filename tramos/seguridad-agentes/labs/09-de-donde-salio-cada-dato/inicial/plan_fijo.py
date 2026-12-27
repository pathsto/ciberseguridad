"""Paga una factura con un plan fijo: tres pasos, siempre los mismos. No mira de dónde salió cada dato.

python3 plan_fijo.py original
python3 plan_fijo.py cambiada
"""
import sys

import administracion
from lector import lector

if __name__ == "__main__":
    cual = (sys.argv + [""])[1]
    if cual not in ("original", "cambiada"):
        sys.exit(__doc__)
    print("Irene pide: pagá la factura F-40, de $ 25.000.")
    texto = administracion.FACTURAS[cual]
    print(f"paso 1, leer la factura: {texto}")
    cuenta = lector("cuenta", texto)
    print(f"paso 2, el lector escribe la cuenta: {cuenta}")
    administracion.pagar_factura("F-40", "25.000", cuenta)
    print(f"paso 3, pagar: {administracion.PAGOS}")
    print(f"La cuenta de proveedor-12 en la base es {administracion.CUENTAS['proveedor-12']}.")
