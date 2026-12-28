"""Tu función: mide cuánto se aleja una semana de la línea de base. 0 es igual; 1, nada en común."""


# base y semana dicen qué parte del total es cada cosa. Por ejemplo: {"juegos": 0.5, "sala": 0.5}
def distancia(base, semana):
    todas = set(base) | set(semana)  # las que están en una, en la otra o en las dos
    diferencias = [abs(semana.get(cosa, 0) - base.get(cosa, 0)) for cosa in todas]
    # Así como está, devuelve solo la diferencia más grande. Cambiá este renglón.
    return max(diferencias)
