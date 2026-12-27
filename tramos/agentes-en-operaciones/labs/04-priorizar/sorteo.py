"""Compara tu cuenta con cincuenta mil sorteos simulados.

Uso: python3 sorteo.py 300 6 30 100      300 bajadas, 6 equivocadas, y los tamaños de muestra que quieras
"""
import random
import sys

from reglas import ninguna

VECES = 50_000
MINUTOS = 5  # lo que lleva revisar una bajada en el caso de la clase


def simular(total, malas, muestra):
    """En qué parte de los sorteos no salió ninguna mala.

    Mezclar las bajadas y mirar las primeras es sortear. Acá se sortea en qué lugar queda cada mala.
    """
    azar = random.Random(4)  # el número fija el azar: así, cada corrida da lo mismo
    vacias = 0
    for _ in range(VECES):
        lugares = set()
        while len(lugares) < malas:
            lugares.add(int(azar.random() * total))
        vacias += min(lugares, default=total) >= muestra
    return vacias / VECES


def porcentaje(parte):
    return f"{100 * parte:.1f} %".replace(".", ",")


def principal():
    try:
        total, malas, *muestras = (int(a) for a in sys.argv[1:])
    except ValueError:
        sys.exit(__doc__)
    if not muestras or total < 1 or not 0 <= malas <= total or not all(1 <= m <= total for m in muestras):
        sys.exit(__doc__)
    print(f"{total} bajadas, {malas} equivocadas, {MINUTOS} minutos por revisión")
    for muestra in muestras:
        cuenta = ninguna(total, malas, muestra)
        if cuenta is None:
            sys.exit("Falta escribir ninguna, en reglas.py.")
        horas, minutos = divmod(muestra * MINUTOS, 60)
        print(f"  muestra de {muestra:>3}: no aparece ninguna el {porcentaje(cuenta)} de las veces "
              f"(simulado: {porcentaje(simular(total, malas, muestra))}). Lleva {horas} h {minutos:02} min")


if __name__ == "__main__":
    principal()
