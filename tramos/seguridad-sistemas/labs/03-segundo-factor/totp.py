# Calcula códigos temporales (TOTP, RFC 6238) con la biblioteca estándar de Python.
import hmac

PERIODO = 30  # segundos que dura cada paso


def paso_de(segundos):
    """Cuántos pasos de 30 segundos completos pasaron desde el comienzo de 1970."""
    # Escribilo vos: es un solo renglón. Tiene que devolver un número entero.
    return 0


def codigo(secreto, paso, digitos=6, funcion="sha256"):
    """El código que corresponde a ese secreto en ese paso."""
    resumen = hmac.digest(secreto, paso.to_bytes(8, "big"), funcion)
    desde = resumen[-1] % 16
    cuatro = resumen[desde:desde + 4]
    numero = int.from_bytes(cuatro, "big") % 2**31
    return str(numero % 10**digitos).zfill(digitos)
