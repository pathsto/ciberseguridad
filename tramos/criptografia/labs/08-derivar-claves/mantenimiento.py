"""Para quien mantiene la clase: arma variantes de los programas. Resuelve la práctica.

Uso: mantenimiento.py VARIANTE ARCHIVO
"""
import sys

VACIA = "    return secreto\n"
LLAMADA = "HKDF(algorithm=hashes.SHA256(), length=32, salt=SALT, info={}).derive(secreto)"
INFO = '("tren-vapor/v1/" + uso).encode()'

DE_PASAJEROS = LLAMADA.format('b"tren-vapor/v1/pasajeros"')
DE_CALDERA = LLAMADA.format('b"tren-vapor/v1/caldera"')


def con(cuerpo):
    return [("tren.py", VACIA, cuerpo)]


VARIANTES = {
    "caso": [
        ("caso.py", 'IKM = """"""', 'IKM = """0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b"""'),
        ("caso.py", 'SALT = """"""', 'SALT = """000102030405060708090a0b0c"""'),
        ("caso.py", 'INFO = """"""', 'INFO = """f0f1f2f3f4f5f6f7f8f9"""'),
        ("caso.py", "LARGO = 0", "LARGO = 42"),
        # Con los renglones y los espacios que tiene el RFC.
        ("caso.py", 'OKM = """"""', 'OKM = """3cb25f25faacd57a90434f64d0362f2a\n'
                                   '          2d2d0a90cf1a5a4c5db02d56ecc4c5bf\n'
                                   '          34007208d5b887185865"""'),
    ],
    "resuelto": con(f"    return {LLAMADA.format(INFO)}\n"),
    "mismo-info": con('    return ' + LLAMADA.format('b"tren-vapor/v1"') + "\n"),
    # Separan igual de bien por otro camino.
    "dos-ramas": con('    info = b"lista de pasajeros"\n    if uso == "caldera":\n        info = b"libro de caldera"\n'
                     f"    return {LLAMADA.format('info')}\n"),
    "solo-expandir": con("    from cryptography.hazmat.primitives.kdf.hkdf import HKDFExpand\n"
                         f"    return HKDFExpand(hashes.SHA256(), 32, {INFO}).derive(secreto)\n"),
    "dos-mitades": con("    todo = " + LLAMADA.format('b"tren-vapor/v1"').replace("32", "64") + "\n"
                       '    return todo[:32] if uso == "pasajeros" else todo[32:]\n'),
    "salt-por-uso": con("    return " + LLAMADA.format('b"tren-vapor/v1"').replace("salt=SALT", "salt=SALT + uso.encode()") + "\n"),
    # No protegen, o no se pueden comprobar.
    "salt-al-azar": con(f"    return {LLAMADA.format(INFO).replace('salt=SALT', 'salt=os.urandom(32)')}\n"),
    "sin-secreto": con(f"    return {LLAMADA.format(INFO).replace('derive(secreto)', 'derive(uso.encode())')}\n"),
    "secreto-en-info": con(f"    return {LLAMADA.format('secreto + uso.encode()')}\n"),
    "medio-secreto-en-info": con(f"    return {LLAMADA.format('secreto[:16] + uso.encode()')}\n"),
    "medio-secreto-en-hexa": con(f"    return {LLAMADA.format('(secreto.hex()[:32] + uso).encode()')}\n"),
    "en-cadena": con(f"    clave = {DE_PASAJEROS}\n"
                     '    if uso == "caldera":\n        secreto = clave\n'
                     f"        clave = {DE_CALDERA}\n    return clave\n"),
    "xor": con("    marca = uso.encode().ljust(32)\n    return bytes(a ^ b for a, b in zip(secreto, marca))\n"),
    "sin-return": con(f"    {LLAMADA.format(INFO)}\n"),
    "sin-encode": con('    return ' + LLAMADA.format('"tren-vapor/v1/" + uso') + "\n"),
}

if __name__ == "__main__":
    cambios = VARIANTES[sys.argv[1]]
    with open(cambios[0][0], encoding="utf-8") as archivo:
        codigo = archivo.read()
    for _, antes, despues in cambios:
        if codigo.count("\n" + antes.lstrip("\n")) != 1:
            sys.exit(f"No encuentro una sola vez: {antes}")
        codigo = codigo.replace("\n" + antes, "\n" + despues)
    with open(sys.argv[2], "w", encoding="utf-8") as archivo:
        archivo.write(codigo)
