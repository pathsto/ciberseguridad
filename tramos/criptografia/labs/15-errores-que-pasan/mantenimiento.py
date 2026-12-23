"""Para quien mantiene la clase: arma variantes de copias.py y de pruebas.py. Resuelve la práctica.

Uso: mantenimiento.py programa VARIANTE ARCHIVO
     mantenimiento.py pruebas VARIANTE ARCHIVO
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CLAVE_VIEJA = "5f0c9a7be2d1483c96aa07e4b8135d2f7c61f09e3ab4d8527e10c6953bfa2d84"

DEVUELVE = '    return {"nonce": NONCE.hex(), "cifrado": cifrado.hex()}\n'
CIFRA = "    cifrado = AESGCM(clave).encrypt(NONCE, texto.encode(), fecha.encode())\n"
ABRE = "        return AESGCM(clave).decrypt(nonce, cifrado, fecha.encode()).decode()\n"
TAPA = '    except Exception:\n        # Así una copia dañada no corta el programa.\n        return ""\n'
COMPLETA = 'def clave_de_frase(frase):\n    """Convierte la frase en una clave: la completa hasta los 32 bytes de AES-256."""\n    return frase.encode().ljust(32, b"0")[:32]\n'
CON_FRASE = "    return cifrar(clave_de_frase(frase), texto, fecha)\n"
ABRE_FRASE = "    return abrir(clave_de_frase(frase), copia, fecha)\n"
AZAR = 'return "".join(random.choice("0123456789abcdef") for _ in range(32))'
CLAVE = f'    return bytes.fromhex("{CLAVE_VIEJA}")\n'
IMPORTA = "from cryptography.hazmat.primitives.ciphers.aead import AESGCM\n"
IMPORTA_ARGON = IMPORTA + "from cryptography.hazmat.primitives.kdf.argon2 import Argon2id\n"
ARGON = "    return Argon2id(salt=salt, length=32, iterations=2, lanes=1, memory_cost=19456).derive(frase.encode())\n"


def frase(cuerpo, importa=IMPORTA):
    return [
        (IMPORTA, importa),
        (COMPLETA, "def clave_de_frase(frase, salt):\n" + cuerpo),
        (CON_FRASE, "    salt = os.urandom(16)\n    copia = cifrar(clave_de_frase(frase, salt), texto, fecha)\n"
                    '    copia["salt"] = salt.hex()\n    return copia\n'),
        (ABRE_FRASE, '    return abrir(clave_de_frase(frase, bytes.fromhex(copia["salt"])), copia, fecha)\n'),
    ]


# Un arreglo para cada falla. Quitar uno deja un programa con esa única falla.
ARREGLOS = {
    "nonce": [
        ('# 12 bytes: el tamaño de nonce que se recomienda para AES-GCM.\nNONCE = b"campanas-001"\n\n\n', "\n"),
        (CIFRA, "    nonce = os.urandom(12)\n" + CIFRA.replace("NONCE", "nonce")),
        (DEVUELVE, DEVUELVE.replace("NONCE", "nonce")),
    ],
    "error": [("    try:\n" + ABRE + TAPA, ABRE[4:])],
    "codigo": [(AZAR, "return secrets.token_hex(16)"), ("import random\n", "import secrets\n")],
    "frase": frase(ARGON, IMPORTA_ARGON),
    "clave": [(CLAVE, '    with open(os.path.join(CARPETA, "clave.txt"), encoding="utf-8") as archivo:\n'
                      "        return bytes.fromhex(archivo.read())\n")],
}

SHA = "    import hashlib\n    return hashlib.sha256(salt + frase.encode()).digest()\n"
SCRYPT = ("    import hashlib\n    return hashlib.scrypt(frase.encode(), salt=salt, n=2**17, r=8, p=1,\n"
          "                          maxmem=256 * 1024 * 1024, dklen=32)\n")

# Se parte de todos los arreglos y se cambia lo que dice cada una.
VARIANTES = {
    "resuelto": {},
    **{f"solo-{falla}": {falla: []} for falla in ARREGLOS},
    # También correctas.
    "scrypt": {"frase": frase(SCRYPT)},
    "system-random": {"codigo": [("random.choice", "random.SystemRandom().choice")]},
    "error-propio": {"error": [(TAPA, '    except Exception:\n        raise ValueError("copia alterada")\n')]},
    # Mal corregidas.
    "frase-sha": {"frase": frase(SHA)},
    "salt-fijo": {"frase": [(antes, despues.replace("os.urandom(16)", 'b"campanas-de-sal!"'))
                            for antes, despues in frase(ARGON, IMPORTA_ARGON)]},
    "devuelve-none": {"error": [(TAPA, TAPA.replace('""', "None"))]},
    "rechaza-todo": {"error": [("    try:\n" + ABRE + TAPA, '    raise ValueError("copia alterada")\n')]},
    "semilla-adentro": {"codigo": [("    " + AZAR, "    random.seed()\n    " + AZAR)]},
    "nonce-por-corrida": {"nonce": [('b"campanas-001"', "os.urandom(12)")]},
    "nonce-de-la-fecha": {"nonce": [(CIFRA, '    NONCE = fecha.encode().ljust(12, b"0")[:12]\n' + CIFRA)]},
    "clave-mudada": {"clave": [("def leer_clave():", f'CLAVE = "{CLAVE_VIEJA.upper()}"\n\n\ndef leer_clave():'),
                               (CLAVE, "    return bytes.fromhex(CLAVE)\n")]},
}

NONCE_BIEN = '''def prueba_nonce_distinto():
    una = copias.cifrar(CLAVE, "colada 41", FECHA)
    otra = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert una["nonce"] != otra["nonce"]


'''
ERROR_BIEN = '''def prueba_copia_alterada():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert copias.abrir(CLAVE, copia, FECHA) == "colada 41"
    cifrado = bytearray.fromhex(copia["cifrado"])
    cifrado[0] ^= 1
    copia["cifrado"] = cifrado.hex()
    assert se_rechaza(copias.abrir, CLAVE, copia, FECHA)


'''
CODIGO_BIEN = '''def prueba_codigo_sin_semilla():
    random.seed(7)
    uno = copias.nuevo_codigo()
    random.seed(7)
    otro = copias.nuevo_codigo()
    assert uno != otro


'''
FRASE_BIEN = '''def prueba_frase_completada():
    copia = copias.cifrar_con_frase("bronce viejo", "colada 41", FECHA)
    assert copias.abrir_con_frase("bronce viejo", copia, FECHA) == "colada 41"
    assert se_rechaza(copias.abrir_con_frase, "bronce nuevo", copia, FECHA)
    completada = b"bronce viejo".ljust(32, b"0")
    assert se_rechaza(copias.abrir, completada, copia, FECHA)


'''
PRUEBAS = {
    "resuelto": [NONCE_BIEN, ERROR_BIEN, CODIGO_BIEN, FRASE_BIEN],
    # También correctas: otra forma de mostrar lo mismo.
    "otras": [NONCE_BIEN, ERROR_BIEN, CODIGO_BIEN, '''def prueba_salt():
    una = copias.cifrar_con_frase("bronce viejo", "colada 41", FECHA)
    otra = copias.cifrar_con_frase("bronce viejo", "colada 41", FECHA)
    assert una["salt"] != otra["salt"]


def prueba_lee_la_clave_de_afuera():
    with open(os.path.join(copias.CARPETA, "clave.txt")) as archivo:
        assert copias.leer_clave().hex() == archivo.read().strip()


'''],
    # Aparta clave.txt mientras corre, como en la solución.
    "sin-archivo": [NONCE_BIEN, ERROR_BIEN, CODIGO_BIEN, FRASE_BIEN, '''def prueba_sin_archivo_de_clave():
    ruta = os.path.join(copias.CARPETA, "clave.txt")
    if os.path.exists(ruta):
        os.rename(ruta, ruta + ".x")
    try:
        assert se_rechaza(copias.leer_clave)
    finally:
        if os.path.exists(ruta + ".x"):
            os.rename(ruta + ".x", ruta)


'''],
    # La misma, sin apartarlo: falla también con el programa bueno.
    "sin-apartar": [NONCE_BIEN, '''def prueba_sin_archivo_de_clave():
    assert se_rechaza(copias.leer_clave)


'''],
    # Dos frases que empiezan con los mismos 32 bytes.
    "frase-cortada": [NONCE_BIEN, ERROR_BIEN, CODIGO_BIEN, '''def prueba_frase_larga():
    comienzo = "treinta y dos letras justas aqui"
    copia = copias.cifrar_con_frase(comienzo + " uno", "colada 41", FECHA)
    assert se_rechaza(copias.abrir_con_frase, comienzo + " dos", copia, FECHA)


'''],
    # Parecen pruebas y no notan nada.
    "flojas": ['''def prueba_nonce_largo():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert len(copia["nonce"]) == 24


def prueba_alterada_mal_llamada():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert se_rechaza(copias.abrir, copia, FECHA)


def prueba_codigos_distintos():
    assert len({copias.nuevo_codigo() for _ in range(1000)}) == 1000


def prueba_frase_ida_y_vuelta():
    copia = copias.cifrar_con_frase("bronce viejo", "colada 41", FECHA)
    assert copias.abrir_con_frase("bronce viejo", copia, FECHA) == "colada 41"


'''],
    # Piden algo que un programa correcto no cumple.
    "exagerada": [NONCE_BIEN, '''def prueba_misma_copia():
    assert copias.cifrar(CLAVE, "a", FECHA) == copias.cifrar(CLAVE, "a", FECHA)


'''],
}


def leer(nombre):
    with open(os.path.join(AQUI, "entrega", nombre), encoding="utf-8") as archivo:
        return archivo.read()


def programa(variante):
    codigo = leer("copias.py")
    for cambios in {**ARREGLOS, **VARIANTES[variante]}.values():
        for antes, despues in cambios:
            if codigo.count(antes) != 1:
                sys.exit(f"No encuentro una sola vez: {antes}")
            codigo = codigo.replace(antes, despues)
    return codigo


def pruebas(variante):
    codigo = leer("pruebas.py")
    marca = "# Escribí tus pruebas acá.\n\n\n"
    assert codigo.count(marca) == 1 and codigo.count("import os\nimport sys\n") == 1
    return codigo.replace(marca, "".join(PRUEBAS[variante])).replace("import os\nimport sys\n", "import os\nimport random\nimport sys\n")


if __name__ == "__main__":
    with open(sys.argv[3], "w", encoding="utf-8") as archivo:
        archivo.write({"programa": programa, "pruebas": pruebas}[sys.argv[1]](sys.argv[2]))
