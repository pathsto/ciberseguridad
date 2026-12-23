import hashlib


def huella(texto):
    return hashlib.sha256(texto.encode()).hexdigest()


guardado = "Socia 14: 35 kg"
referencia = huella(guardado)
print("hash guardado:", referencia)

cambiado = "Socia 14: 85 kg"
print("con la referencia vieja:", huella(cambiado) == referencia)

# Quien cambió el peso también puede escribir en el archivo de la referencia.
referencia = None  # completá: el hash que pondría esa persona
print("con la referencia nueva:", huella(cambiado) == referencia)
