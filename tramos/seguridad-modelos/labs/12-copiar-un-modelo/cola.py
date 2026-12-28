"""La cola del taller: 40 juegos esperan y esta semana entran 10. ¿Alcanza la respuesta para elegirlos?

Uso: python3 cola.py

Ordena los 40 por lo que contesta el modelo, de más a menos urgente. Si varios empatan en el borde,
la respuesta no dice cuáles entran.
"""
from copia import DETALLES
from herramientas import leer
from modelo import DATOS, REVISAR, abrir

LUGARES = 10


def mirar(respuestas):
    """Cuántos entran seguro, cuántos lugares quedan y cuántos juegos empatan por esos lugares."""
    orden = sorted(respuestas, reverse=True)
    borde = orden[LUGARES - 1]
    seguros, empatados = sum(r > borde for r in orden), orden.count(borde)
    return (LUGARES, 0, 0) if seguros + empatados == LUGARES else (seguros, LUGARES - seguros, empatados)


if __name__ == "__main__":
    modelo = abrir("red")
    juegos = [[int(fila[dato]) for dato in DATOS] for fila in leer("cola")]
    print("respuesta  entran seguro  lugares sin definir  juegos empatados por esos lugares")
    for nombre, responder in DETALLES.items():
        respuestas = [responder(modelo, juego) for juego in juegos]
        if nombre == "categoria":
            respuestas = [int(r == REVISAR) for r in respuestas]
        seguros, quedan, empatados = mirar(respuestas)
        print(f"{nombre:9}  {seguros:13}  {quedan:19}  {empatados:33}")
