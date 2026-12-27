"""Prueba cuentas.py con alertas de otro lugar, inventado. Dice qué clase de caso falla, no cómo se arregla."""
import copy
import sys

# Las diez de la parte 3, para comparar también con tu cuenta a mano.
DIEZ = [dict(zip(("id", "tipo", "problema", "sola", "con_agente"), renglon.split())) for renglon in """
F-01 puerta si escalar escalar
F-02 puerta no escalar cerrar
F-03 puerta no cerrar cerrar
F-04 caja si escalar cerrar
F-05 caja no escalar escalar
F-06 puerta si cerrar escalar
F-07 caja no cerrar cerrar
F-08 puerta no cerrar escalar
F-09 puerta no escalar cerrar
F-10 caja si cerrar cerrar
""".split("\n") if renglon]
COSTOS = {"minuto": 3, "minutos_de_mas": 10,
          "minutos": {"sola": {"puerta": 4, "caja": 6}, "con_agente": {"puerta": 1, "caja": 2}},
          "modelo": {"sola": {"puerta": 0, "caja": 0}, "con_agente": {"puerta": 2, "caja": 5}}}


def elegir(*numeros):
    return [DIEZ[n - 1] for n in numeros]


CONTAR = [
    ("contar: un problema que se escaló", (1, 0, 0), elegir(1), "sola"),
    ("contar: un problema que se cerró", (0, 1, 0), elegir(6), "sola"),
    ("contar: una alerta sin problema que se cerró", (1, 0, 0), elegir(3), "sola"),
    ("contar: una alerta sin problema que se escaló", (0, 0, 1), elegir(2), "sola"),
    ("contar: las diez, con sola", (5, 2, 3), DIEZ, "sola"),
    ("contar: las diez, con con_agente", (6, 2, 2), DIEZ, "con_agente"),
    ("contar: ninguna alerta", (0, 0, 0), [], "sola"),
]
DISTINTAS = [
    ("distintas: una con problema y una sin problema", {"F-02", "F-04"}, elegir(2, 4)),
    ("distintas: las dos aciertan", set(), elegir(1, 3)),
    ("distintas: las dos se equivocan", set(), elegir(5, 10)),
    ("distintas: las diez", {"F-02", "F-04", "F-06", "F-08", "F-09"}, DIEZ),
]
COSTO = [
    ("costo: una alerta bien cerrada", 12, elegir(3), "sola"),
    ("costo: el modelo también se paga", 5, elegir(3), "con_agente"),
    ("costo: otro tipo, otros números", 11, elegir(7), "con_agente"),
    ("costo: una escalada de más suma sus minutos", 41, elegir(5), "con_agente"),
    ("costo: un problema escalado no suma esos minutos", 5, elegir(1), "con_agente"),
    ("costo: un problema perdido no suma esos minutos", 11, elegir(4), "con_agente"),
    ("costo: las diez, con sola", 234, DIEZ, "sola"),
    ("costo: las diez, con con_agente", 134, DIEZ, "con_agente"),
    ("costo: ninguna alerta", 0, [], "sola"),
]


def principal():
    try:
        from cuentas import contar, costo, distintas
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"cuentas.py no se puede cargar: {type(error).__name__}: {error}")

    fallas = 0

    def informar(nombre, prueba):
        nonlocal fallas
        try:
            problema = prueba()
        except Exception as error:
            problema = f"se cortó con {type(error).__name__}: {error}"
        fallas += bool(problema)
        print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))

    def cuenta(espera, alertas, forma):
        salio = contar(copy.deepcopy(alertas), forma)
        if salio is None:
            return "falta escribir contar"
        if not isinstance(salio, (tuple, list)) or len(salio) != 3:
            return "contar tiene que devolver tres números: aciertos, perdidos y de más"
        return "" if tuple(salio) == espera else "dio {} aciertos, {} perdidos y {} de más".format(*salio)

    def diferencia(espera, alertas):
        salio = distintas(copy.deepcopy(alertas), "sola", "con_agente")
        if salio is None:
            return "falta escribir distintas"
        if not isinstance(salio, (list, tuple, set)) or not all(isinstance(i, str) for i in salio):
            return "distintas tiene que devolver una lista de ids"
        if len(salio) != len(set(salio)):
            return "hay un id repetido"
        return "" if set(salio) == espera else "dio " + (", ".join(sorted(salio)) or "una lista vacía")

    def gasto(espera, alertas, forma):
        salio = costo(copy.deepcopy(alertas), forma, copy.deepcopy(COSTOS))
        if salio is None:
            return "falta escribir costo"
        return "" if abs(float(salio) - espera) < 0.001 else f"dio {float(salio):g} créditos"

    for nombre, espera, alertas, forma in CONTAR:
        informar(nombre, lambda: cuenta(espera, alertas, forma))
    for nombre, espera, alertas in DISTINTAS:
        informar(nombre, lambda: diferencia(espera, alertas))
    for nombre, espera, alertas, forma in COSTO:
        informar(nombre, lambda: gasto(espera, alertas, forma))

    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Mirá qué tiene de distinto el primer caso que falla.")
    print("\nTodo bien. Esto prueba tus cuentas: no dice si tu criterio o tu decisión son buenos.")


if __name__ == "__main__":
    principal()
