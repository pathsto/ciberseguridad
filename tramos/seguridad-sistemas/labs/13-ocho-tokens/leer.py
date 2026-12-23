# Muestra lo que dicen los tokens. NO comprueba nada: ni la firma, ni las fechas, ni nada.
#   python leer.py      los ocho
#   python leer.py C    solo el C
import base64
import json
import sys
from datetime import datetime, timezone

from comun import CLIENTE, EMISOR, leer_intento


def parte(texto):
    """Pasa una parte del token a un diccionario. No hace falta ninguna clave."""
    return json.loads(base64.urlsafe_b64decode(texto + "=" * (-len(texto) % 4)))


def fecha(segundos):
    return datetime.fromtimestamp(segundos, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


if __name__ == "__main__":
    intento = leer_intento()
    letras = [letra.upper() for letra in sys.argv[1:]] or list(intento["tokens"])
    for letra in letras:
        if letra not in intento["tokens"]:
            sys.exit("No hay un token " + letra + ": van de la A a la H.")
    print("Lo que sabe la aplicación, sin mirar ningún token")
    print("  emisor que espera ", EMISOR)
    print("  su nombre         ", CLIENTE)
    print("  nonce que mandó   ", intento["nonce"])
    print("  hora de ahora     ", fecha(datetime.now(timezone.utc).timestamp()))
    for letra in letras:
        cabecera, campos, firma = intento["tokens"][letra].split(".")
        print()
        print("Token", letra)
        for nombre, valor in parte(cabecera).items():
            print("  cabecera ", nombre.ljust(10), valor)
        for nombre, valor in parte(campos).items():
            print("  campo    ", nombre.ljust(10), fecha(valor) if nombre in ("iat", "exp") else json.dumps(valor))
        print("  firma    ", firma[:12] + "…")
