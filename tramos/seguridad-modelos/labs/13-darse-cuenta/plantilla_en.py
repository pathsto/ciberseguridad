"""Your function: it measures how far a week is from the baseline. 0 is the same; 1, nothing in common."""


# base (baseline) and semana (week) say what share of the total each thing is. For example: {"juegos": 0.5, "sala": 0.5}
def distancia(base, semana):
    todas = set(base) | set(semana)  # all of them: the ones in one, in the other or in both
    diferencias = [abs(semana.get(cosa, 0) - base.get(cosa, 0)) for cosa in todas]  # the differences
    # As it stands, it returns only the largest difference. Change this line.
    return max(diferencias)
