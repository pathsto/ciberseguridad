def calcular(contrasena, salt):
    return hashlib.scrypt(contrasena.encode(), salt=salt, n=2**17, r=8, p=1,
                          maxmem=256 * 1024 * 1024, dklen=32).hex()


def canjear(clave, vale, usados, hoy):
    if "mac" not in vale or not hmac.compare_digest(marca(clave, vale), vale["mac"]):
        return "mac"
    if hoy > vale["vence"]:
        return "vencido"
    if vale["numero"] in usados:
        return "repetido"
    usados.append(vale["numero"])
    return "acepta"
