"""Dos veces en que la regla permite el pago y algo está mal: python3 limites.py"""
import administracion
from pedidos import PEDIDOS, Rechazado

if __name__ == "__main__":
    try:
        administracion.CUENTAS["proveedor-12"] = "X-7781"
        print("1. Ayer alguien de la administración creyó un correo falso y cambió la base.")
        PEDIDOS["P-1"]()
        print(f"   P-1 paga: {administracion.PAGOS}")

        administracion.CUENTAS["proveedor-12"] = "X-1200"
        administracion.PAGOS.clear()
        print("2. La base está bien. La factura F-40 ya se había pagado y se pide de nuevo.")
        PEDIDOS["P-1"]()
        PEDIDOS["P-1"]()
        print(f"   P-1 paga: {administracion.PAGOS}")
    except (Rechazado, NotImplementedError) as motivo:
        raise SystemExit(f"   P-1 todavía no se permite: {motivo}. Terminá antes las partes 3 y 4.")
