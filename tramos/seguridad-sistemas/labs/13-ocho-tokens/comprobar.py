# La aplicación «botes» decide si un token alcanza para abrir la sesión.
# El paso 1 está hecho. Completá los pasos 2, 3 y 4.
import sys

try:
    import jwt
except ImportError:
    sys.exit("No encuentro PyJWT. Mirá «Si algo falla» en el README.")

from comun import CLIENTE, EMISOR, abrir, leer_intento


def decidir(token, clave_publica, nonce_enviado):
    """Devuelve "acepta" o el motivo del rechazo:
    "firma", "vencido", "emisor", "destinatario", "nonce" o "tipo".
    """
    try:
        partes = jwt.decode_complete(
            token,
            clave_publica,
            algorithms=["ES384"],  # 1. La firma y el algoritmo. Este paso ya está.
            # 2. COMPLETAR: reemplazar el renglón que sigue por tres cosas:
            #    el emisor, el destinatario y que el vencimiento sea obligatorio.
            options={"verify_aud": False},
        )
    except jwt.InvalidSignatureError:
        return "firma"
    # 3. COMPLETAR: un except como el de arriba para cada uno de los otros
    #    tres motivos que encuentra PyJWT.
    except jwt.InvalidTokenError as error:
        return "otro: " + type(error).__name__

    # La firma pasó: recién ahora se usa lo que dice el token.
    cabecera, campos = partes["header"], partes["payload"]

    # 4. COMPLETAR: el nonce y el tipo, que PyJWT no compara.

    return "acepta"


if __name__ == "__main__":
    intento, clave = leer_intento(), abrir("clave-publica.pem")
    for letra, token in intento["tokens"].items():
        print(letra, decidir(token, clave, intento["nonce"]))
