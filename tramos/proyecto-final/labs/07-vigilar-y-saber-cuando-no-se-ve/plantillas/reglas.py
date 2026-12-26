"""Las reglas. Cada una recibe los eventos en orden, sin las señales, y la vista.

`vista` sabe qué se pudo ver:
  vista.horas_sin_senal("web", desde, hasta)   las horas sin señal de esa fuente entre dos momentos
  vista.rechazado_con(traza)                   si algún renglón que no se pudo leer la contiene

Una regla devuelve una lista de avisos. aviso(estado, eventos, motivo) arma uno: el estado es
"avisa" o "no se sabe", y los eventos son los que hay que ir a mirar.
"""
from datetime import timedelta  # noqa: F401   sirve para una ventana: timedelta(minutes=10)

from apoyo import aviso


def red_sin_web(eventos, vista):
    """Ejemplo resuelto: un pedido que la red vio llegar y que la web no anotó."""
    en_web = {e.traza for e in eventos if e.fuente == "web"}
    avisos = []
    for e in eventos:
        if e.fuente != "red" or e.traza in en_web:
            continue
        if vista.horas_sin_senal("web", e.momento, e.momento) or vista.rechazado_con(e.traza):
            avisos.append(aviso("no se sabe", [e], "falta el registro de la web"))
        else:
            avisos.append(aviso("avisa", [e], f"la web no anotó el pedido {e.traza}"))
    return avisos


# id: el nombre corto. tipo: A, B o C si busca uno de los tipos de la ficha, o "-" si no.
# fuentes: los registros que necesita. funcion: su nombre, sin comillas ni paréntesis.
REGLAS = [
    # {"id": "ejemplo", "tipo": "-", "fuentes": ["red", "web"], "funcion": red_sin_web},
]
