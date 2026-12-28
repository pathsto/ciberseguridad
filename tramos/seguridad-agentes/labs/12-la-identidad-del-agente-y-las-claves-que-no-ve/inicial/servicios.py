"""La entrada a los dos servicios. Cada uno mira el token, hace lo pedido y lo anota en su libro."""
import administracion
import revisar
from tokens import TABLA

LIBRO = []  # lo que anota cada servicio: servicio, de quién es el token, acción y con qué


class ErrorDeServicio(Exception):
    """Su texto trae el token que llegó, como pasa con algunos servicios. Su código, no."""

    def __init__(self, codigo, detalle, token):
        super().__init__(f"{detalle} (token recibido: {token})")
        self.codigo = codigo


def llamar(servicio, token, accion, argumentos):
    """Le pide una acción a un servicio. Devuelve un diccionario o corta con ErrorDeServicio."""
    motivo = revisar.revisar(token, servicio)
    if motivo is not None:
        raise ErrorDeServicio("token rechazado", f"{servicio}: {motivo}", token)
    if accion not in administracion.SERVICIOS[servicio]:
        raise ErrorDeServicio("no existe", f"{servicio}: no hay una acción {accion}", token)
    try:
        resultado = administracion.SERVICIOS[servicio][accion](**argumentos)
    except administracion.NoExiste as error:
        raise ErrorDeServicio("no se puede", f"{servicio}: {error}", token)
    except TypeError:
        raise ErrorDeServicio("argumentos", f"{servicio}: los argumentos no son los de {accion}", token)
    LIBRO.append((servicio, TABLA[token]["de"], accion, *argumentos.values()))
    return resultado
