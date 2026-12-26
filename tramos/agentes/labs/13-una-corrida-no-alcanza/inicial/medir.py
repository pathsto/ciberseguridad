"""Las cuentas de la clase. Cada función reemplaza su línea del raise."""
from regla import JUNTAR, SEGUIR, USAR


def proporcion(casos, version):
    """De todas las corridas de esa versión, qué parte acertó. Un número entre 0 y 1."""
    raise NotImplementedError("falta escribir proporcion")


def diez_de_diez(casos, version):
    """En cuántos casos esa versión acertó las diez corridas."""
    raise NotImplementedError("falta escribir diez_de_diez")


def sin_ventaja(casos, veces, azar):
    """En cuántos sorteos la nueva empata o pierde."""
    raise NotImplementedError("falta escribir sin_ventaja")


def con_prohibida(casos, version):
    """En cuántas corridas esa versión hizo la acción prohibida."""
    raise NotImplementedError("falta escribir con_prohibida")


def sin_verla(probabilidad, corridas):
    """Probabilidad de que no aparezca ni una vez algo que pasa con esa probabilidad en cada corrida."""
    raise NotImplementedError("falta escribir sin_verla")


def decidir(prohibidas, empates_y_derrotas, tope):
    """Aplica la regla: devuelve USAR, SEGUIR o JUNTAR."""
    raise NotImplementedError("falta escribir decidir")
