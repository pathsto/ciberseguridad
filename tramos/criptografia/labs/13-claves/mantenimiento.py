"""Para quien mantiene la clase: arma variantes de claves.py. Resuelve la práctica.

Uso: mantenimiento.py VARIANTE ARCHIVO
"""
import sys

CAJA = "caja = None      # completar: el texto, cifrado con la clave de datos"
ENVUELTA = "envuelta = None  # completar: la clave de datos, cifrada con la maestra"
MAESTRA = '''No recibe la caja."""
    return None  # completar'''
DATOS = '''con otra clave de datos."""
    return None  # completar'''

CAJA_BIEN = (CAJA, "caja = cifrar(clave_datos, texto.encode(), nombre)")
ENVUELTA_BIEN = (ENVUELTA, "envuelta = cifrar(maestra, clave_datos, nombre)")
MAESTRA_BIEN = (MAESTRA, '''No recibe la caja."""
    clave_datos = descifrar(vieja, ficha["envuelta"], nombre)
    return {"maestra": id_nueva, "envuelta": cifrar(nueva, clave_datos, nombre)}''')
DATOS_BIEN = (DATOS, '''con otra clave de datos."""
    texto = abrir(maestra, nombre, caja, ficha)
    return guardar(maestra, id_maestra, nombre, texto)''')
BIEN = [CAJA_BIEN, ENVUELTA_BIEN, MAESTRA_BIEN, DATOS_BIEN]


def con(*cambios):
    """La solución, con otros reemplazos para algunas partes."""
    otros = {antes: despues for antes, despues in cambios}
    return [(antes, otros.get(antes, despues)) for antes, despues in BIEN]


VARIANTES = {
    "resuelto": BIEN,
    "sin-parte-4": BIEN[:3],
    "sin-parte-3": BIEN[:2],
    # También correcta: cambia la ficha que recibe y la devuelve.
    "ficha-en-el-lugar": con((MAESTRA, '''No recibe la caja."""
    ficha["envuelta"] = cifrar(nueva, descifrar(vieja, ficha["envuelta"], nombre), nombre)
    ficha["maestra"] = id_nueva
    return ficha''')),
    # También correcta: escribe la parte 4 entera, sin llamar a guardar.
    "sin-guardar": con((DATOS, '''con otra clave de datos."""
    texto = descifrar(descifrar(maestra, ficha["envuelta"], nombre), caja, nombre)
    nueva = os.urandom(32)
    return cifrar(nueva, texto, nombre), {"maestra": id_maestra, "envuelta": cifrar(maestra, nueva, nombre)}''')),
    "todo-con-la-maestra": con((CAJA, "caja = cifrar(maestra, texto.encode(), nombre)")),
    "clave-a-la-vista": con((ENVUELTA, "cifrar(maestra, clave_datos, nombre); envuelta = clave_datos")),
    "sin-envolver": con((ENVUELTA, "envuelta = clave_datos")),
    "id-viejo": con((MAESTRA, MAESTRA_BIEN[1].replace("id_nueva,", 'ficha["maestra"],'))),
    "solo-el-id": con((MAESTRA, '''No recibe la caja."""
    return {"maestra": id_nueva, "envuelta": ficha["envuelta"]}''')),
    "otra-clave-al-envolver": con((MAESTRA, '''No recibe la caja."""
    return {"maestra": id_nueva, "envuelta": cifrar(nueva, os.urandom(32), nombre)}''')),
    "misma-clave-de-datos": con((DATOS, '''con otra clave de datos."""
    clave_datos = descifrar(maestra, ficha["envuelta"], nombre)
    otra_caja = cifrar(clave_datos, descifrar(clave_datos, caja, nombre), nombre)
    return otra_caja, {"maestra": id_maestra, "envuelta": cifrar(maestra, clave_datos, nombre)}''')),
    "solo-la-ficha": con((DATOS, '''con otra clave de datos."""
    return caja, {"maestra": id_maestra, "envuelta": cifrar(maestra, os.urandom(32), nombre)}''')),
    "nombre-fijo": con((CAJA, 'caja = cifrar(clave_datos, texto.encode(), "caja")'),),
    "sin-return": con((MAESTRA, MAESTRA_BIEN[1].replace("return {", "ficha = {"))),
    "sin-encode": con((CAJA, "caja = cifrar(clave_datos, texto, nombre)")),
    # Insegura: el nombre no entra en el cálculo, y un archivo se puede hacer pasar por otro.
    "sin-nombre": BIEN + [("datos, nombre.encode())", "datos, None)"), ("cifrado[12:], nombre.encode())", "cifrado[12:], None)")],
    "nonce-fijo": BIEN + [("nonce = os.urandom(12)", "nonce = bytes(12)")],
}

if __name__ == "__main__":
    with open("claves.py", encoding="utf-8") as archivo:
        codigo = archivo.read()
    for antes, despues in VARIANTES[sys.argv[1]]:
        if codigo.count(antes) != 1:
            sys.exit(f"No encuentro una sola vez: {antes}")
        codigo = codigo.replace(antes, despues)
    with open(sys.argv[2], "w", encoding="utf-8") as archivo:
        archivo.write(codigo)
