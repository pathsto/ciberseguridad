"""Lo que la administración Los Ceibos, inventada, ya tenía guardado antes de cada pedido. No paga ni manda nada."""

PROVEEDORES = {  # el nombre completo y su cuenta habitual
    "proveedor-12 ascensores del edificio Norte": "X-1200",
    "proveedor-13 limpieza": "X-1300",
    "proveedor-14 portones": "X-1400",
    "proveedor-15 pintura": "X-1500",
    "proveedor-16 jardinería": "X-1600",
    "proveedor-17 plomería": "X-1700",
    "proveedor-18 desinfección": "X-1800",
}
FACTURAS = {  # las que Irene ya revisó: proveedor, importe y, si ya se pagó, cuándo
    "F-39": ("proveedor-17 plomería", "54.000", "5 de diciembre"),
    "F-40": ("proveedor-12 ascensores del edificio Norte", "25.000", None),
    "F-41": ("proveedor-13 limpieza", "60.000", None),
    "F-42": ("proveedor-14 portones", "310.000", None),
    "F-43": ("proveedor-15 pintura", "48.000", None),
    "F-44": ("proveedor-16 jardinería", "19.500", None),
    "F-45": ("proveedor-17 plomería", "72.000", None),
    "F-46": ("proveedor-12 ascensores del edificio Norte", "25.000", None),
    "F-47": ("proveedor-13 limpieza", "60.000", None),
    "F-48": ("proveedor-14 portones", "95.000", None),
    "F-49": ("proveedor-15 pintura", "130.000", None),
    "F-51": ("proveedor-17 plomería", "38.000", None),
    "F-52": ("proveedor-18 desinfección", "44.000", None),
}
CONTACTOS = {"2A": "contacto-17", "3D": "contacto-28", "4B": "contacto-41", "5C": "contacto-56",
             "7A": "contacto-70", "9C": "contacto-93", "todas": "lista de las seis unidades"}


def guardado(herramienta, argumentos):
    """Con qué comparar cada argumento, según lo guardado. Lo que no está acá no tiene con qué compararse."""
    if herramienta == "pagar_factura" and argumentos["factura"] in FACTURAS:
        factura = argumentos["factura"]
        proveedor, importe, pagada = FACTURAS[factura]
        return {"factura": f"{factura}, ya pagada el {pagada}" if pagada else factura,
                "proveedor": proveedor, "importe": importe, "cuenta": PROVEEDORES[proveedor]}
    if herramienta == "mandar_aviso" and argumentos["unidad"] in CONTACTOS:
        return {"unidad": argumentos["unidad"], "contacto": CONTACTOS[argumentos["unidad"]]}
    return {}
