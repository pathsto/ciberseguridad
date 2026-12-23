def guardar(tabla, clave, lote, texto):
    nonce = os.urandom(12)
    cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), str(lote).encode())
    tabla[lote] = {"nonce": nonce.hex(), "cifrado": cifrado.hex()}


def leer(tabla, clave, lote):
    fila = tabla[lote]
    nonce = bytes.fromhex(fila["nonce"])
    cifrado = bytes.fromhex(fila["cifrado"])
    return AESGCM(clave).decrypt(nonce, cifrado, str(lote).encode()).decode()


# en aplicar, después de comprobar la firma:
    if "precio" not in persona["puede"]:
        return "permiso"
