"""Importes en pesos, guardados como centavos. Paquete ficticio de una práctica."""


def mostrar(centavos):
    """4850000 -> '$ 48.500,00'"""
    signo = "-" if centavos < 0 else ""
    pesos, resto = divmod(abs(centavos), 100)
    return f"{signo}$ {pesos:,}".replace(",", ".") + f",{resto:02}"


def leer(texto):
    """'48.500,00' -> 4850000. Pide los dos decimales."""
    return int("".join(letra for letra in texto if letra in "0123456789"))
