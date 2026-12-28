"""Prueba cuentas.py con doce casos de otro lugar, inventado. Dice qué falla, no cómo se arregla.

Uso: python3 revisar.py        python3 revisar.py en
"""
import copy
import sys

from comun import cargar_cuentas

# Los doce de la parte 3, para comparar también con tu cuenta a mano.
DOCE = [dict(zip(("id", "problema", "x", "y", "z"), renglon.split())) for renglon in """
C-01 si cerrar cerrar cerrar
C-02 no cerrar cerrar escalar
C-03 si cerrar cerrar escalar
C-04 si escalar escalar cerrar
C-05 no escalar cerrar cerrar
C-06 si cerrar escalar cerrar
C-07 si escalar escalar escalar
C-08 no escalar escalar cerrar
C-09 si cerrar escalar escalar
C-10 si escalar escalar cerrar
C-11 no cerrar cerrar cerrar
C-12 si escalar escalar escalar
""".split("\n") if renglon]
TRES = [DOCE[n] for n in (0, 2, 3)]

LISTAS = [  # función, en español, en inglés, revisores, casos, ids que espera
    (0, "un solo revisor", "a single reviewer", "x", DOCE, "C-01 C-03 C-06 C-09"),
    (0, "dos revisores: los que cerraron los dos", "two reviewers: the ones both closed", "x y", DOCE, "C-01 C-03"),
    (0, "en otro orden da lo mismo", "another order gives the same", "y x", DOCE, "C-01 C-03"),
    (0, "tres revisores", "three reviewers", "x y z", DOCE, "C-01"),
    (0, "un caso sin problema no cuenta", "a case with no problem doesn't count", "x y z", [DOCE[10]], ""),
    (0, "si uno lo escaló, no pasa", "if one escalated it, it doesn't get through", "x y", [DOCE[8]], ""),
    (1, "un solo revisor", "a single reviewer", "x", DOCE, "C-05 C-08"),
    (1, "dos revisores: alcanza con que escale uno", "two reviewers: one escalating is enough", "y z", DOCE, "C-02 C-08"),
    (1, "tres revisores, sin repetir ids", "three reviewers, with no repeated ids", "x y z", DOCE, "C-02 C-05 C-08"),
    (1, "un problema escalado no cuenta", "an escalated problem doesn't count", "x y z", [DOCE[6]], ""),
    (1, "un caso sin problema que cerraron todos no cuenta", "a case with no problem that all closed doesn't count", "x y z", [DOCE[10]], ""),
]
NUMEROS = [
    ("un solo revisor: lo que deja pasar", "a single reviewer: what it lets through", "x", DOCE, 4),
    ("dos revisores", "two reviewers", "x y", DOCE, 1),
    ("tres revisores", "three reviewers", "x y z", DOCE, 0.5),
    ("tres casos, con un resultado que no es entero", "three cases, with a result that isn't whole", "x y", TRES, 4 / 3),
]
NOMBRES = ("dejan_pasar", "de_mas", "por_separado")


def principal():
    en = sys.argv[1:] == ["en"]
    if sys.argv[1:] not in ([], ["en"], ["es"]):
        sys.exit(__doc__)
    funciones = cargar_cuentas(en)
    fallas = 0

    def informar(cual, nombre, revisores, casos, comparar):
        nonlocal fallas
        try:
            salio = funciones[cual](copy.deepcopy(casos), revisores.split())
            if salio is None:
                problema = "it returned nothing: it isn't written yet or the return is missing" if en else "no devolvió nada: falta escribirla o falta el return"
            else:
                problema = comparar(salio)
        except Exception as error:
            problema = f"{type(error).__name__}: {error}"
        fallas += bool(problema)
        marca = ("FAIL " if problema else "ok   ") if en else ("FALLA" if problema else "bien ")
        print(marca, f"{NOMBRES[cual]}: {nombre}" + (f"  <- {problema}" if problema else ""))

    def lista(espera):
        def comparar(salio):
            if not isinstance(salio, (list, tuple, set)) or not all(isinstance(i, str) for i in salio):
                return "it has to return a list of ids" if en else "tiene que devolver una lista de ids"
            if len(salio) != len(set(salio)):
                return "an id is repeated" if en else "hay un id repetido"
            return "" if set(salio) == set(espera.split()) else ("gave " if en else "dio ") + (
                ", ".join(sorted(salio)) or ("an empty list" if en else "una lista vacía"))
        return comparar

    def numero(espera):
        def comparar(salio):
            return "" if abs(float(salio) - espera) < 0.01 else ("gave " if en else "dio ") + f"{float(salio):g}"
        return comparar

    for cual, es, ingles, revisores, casos, espera in LISTAS:
        informar(cual, ingles if en else es, revisores, casos, lista(espera))
    for es, ingles, revisores, casos, espera in NUMEROS:
        informar(2, ingles if en else es, revisores, casos, numero(espera))
    if fallas:
        sys.exit(f"\nTo review: {fallas}. See what is different about the first case that fails." if en
                 else f"\nPara revisar: {fallas}. Mirá qué tiene de distinto el primer caso que falla.")
    print("\nAll good. This tests your counts, not your decision." if en
          else "\nTodo bien. Esto prueba tus cuentas, no tu decisión.")


if __name__ == "__main__":
    principal()
