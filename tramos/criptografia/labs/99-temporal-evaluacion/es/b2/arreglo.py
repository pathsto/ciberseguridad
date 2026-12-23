import hashlib


def huella(partes):
    return hashlib.sha256(json.dumps(partes).encode()).hexdigest()


# en cerrar, la línea de acta queda así:
    acta = json.dumps({"viaje": viaje, "huella": huella(partes)})

# en abrir, después de mirar el viaje:
    if huella(paquete["partes"]) != acta["huella"]:
        return "partes"
