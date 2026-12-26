"""Cuentas con fechas. Paquete ficticio de una práctica."""
from datetime import timedelta


def sumar_habiles(fecha, dias):
    """Suma días de lunes a viernes. No conoce los feriados."""
    while dias > 0:
        fecha += timedelta(days=1)
        if fecha.weekday() < 5:
            dias -= 1
    return fecha
