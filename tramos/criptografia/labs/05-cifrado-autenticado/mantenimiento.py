"""Para quien mantiene la clase: arma variantes de registros.py. Resuelve la práctica.

Uso: mantenimiento.py VARIANTE ARCHIVO
"""
import sys

CIFRA = "encrypt(nonce, texto.encode(), None)"
ABRE = 'decrypt(registro["nonce"], registro["cifrado"], None)'
DEVUELVE = 'return {"nonce": nonce, "cifrado": cifrado}'
FINAL = "    return texto.decode()\n"
CIFRA_BIEN = CIFRA.replace("None", "persona.encode()")
ABRE_BIEN = ABRE.replace("None", "persona.encode()")
LINEA_ABRE = f"    texto = AESGCM(clave).{ABRE}\n"

CON_NOMBRE = DEVUELVE[:-1] + ', "persona": persona}'


def comparar(error):
    """La línea que abre, con el nombre del registro comparado antes."""
    return f'    if registro["persona"] != persona:\n        raise {error}\n' + LINEA_ABRE


VARIANTES = {
    "resuelto": [(CIFRA, CIFRA_BIEN), (ABRE, ABRE_BIEN)],
    # También correcta: guarda el nombre al lado, pero usa el de quien pregunta.
    "con-etiqueta": [(CIFRA, CIFRA_BIEN), (ABRE, ABRE_BIEN), (DEVUELVE, CON_NOMBRE)],
    # También correcta: usa el nombre del registro, que está protegido, y lo compara.
    "etiqueta-comparada": [
        (CIFRA, CIFRA_BIEN),
        (LINEA_ABRE, comparar('ValueError("es de otra persona")').replace("None", 'registro["persona"].encode()')),
        (DEVUELVE, CON_NOMBRE),
    ],
    # Insegura: compara un nombre suelto, que cualquiera puede cambiar.
    "etiqueta-suelta": [(LINEA_ABRE, comparar("InvalidTag")), (DEVUELVE, CON_NOMBRE)],
    "solo-guardar": [(CIFRA, CIFRA_BIEN)],
    "etiqueta-del-registro": [
        (CIFRA, CIFRA_BIEN),
        (ABRE, ABRE.replace("None", 'registro["persona"].encode()')),
        (DEVUELVE, CON_NOMBRE),
    ],
    "nonce-fijo": [(CIFRA, CIFRA_BIEN), (ABRE, ABRE_BIEN), ("os.urandom(12)", "bytes(12)")],
    "tapa-el-error": [
        (CIFRA, CIFRA_BIEN),
        (LINEA_ABRE, "    try:\n    " + LINEA_ABRE.replace(ABRE, ABRE_BIEN)
         + '    except InvalidTag:\n        return "monto=0000 pesos"\n'),
    ],
    "sin-encode": [(CIFRA, CIFRA_BIEN.replace("persona.encode()", "persona")), (ABRE, ABRE_BIEN)],
    # Protege, aunque no usa datos asociados: el verificador la acepta con un aviso.
    "nombre-en-el-texto": [
        ("texto.encode()", '(persona + "|" + texto).encode()'),
        (FINAL, '    nombre, resto = texto.decode().split("|", 1)\n    if nombre != persona:\n'
                '        raise ValueError("es de otra persona")\n    return resto\n'),
    ],
}

if __name__ == "__main__":
    with open("registros.py", encoding="utf-8") as archivo:
        codigo = archivo.read()
    for antes, despues in VARIANTES[sys.argv[1]]:
        if codigo.count(antes) != 1:
            sys.exit(f"No encuentro una sola vez: {antes}")
        codigo = codigo.replace(antes, despues)
    with open(sys.argv[2], "w", encoding="utf-8") as archivo:
        archivo.write(codigo)
