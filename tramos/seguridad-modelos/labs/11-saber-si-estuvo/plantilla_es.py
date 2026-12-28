"""Tu función: elige el umbral. Se acusa a cada ficha con una sorpresa menor o igual que ese número."""


# no_estaban: la lista con las sorpresas de las fichas que NO se usaron para entrenar.
# permitidas: a cuántas de esas aceptás acusar por error.
def elegir(no_estaban, permitidas):
    ordenadas = sorted(no_estaban)  # de menor a mayor
    # Así como está, devuelve la primera, y acusa por error a una sola. Cambiá este renglón.
    return ordenadas[0]
