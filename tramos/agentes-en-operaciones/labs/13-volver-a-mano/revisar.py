"""Prueba siguiente con números de otro lugar, inventado, y mira que tus umbrales estén completos. No dice cuáles convienen.

Uso: python3 revisar.py        python3 revisar.py en
"""
import sys

from comun import cargar_umbrales, problemas_de

U = {"quitar": 5, "dejar": 9, "volver_hasta": 2, "volver_semanas": 2}
TRES = {"quitar": 4, "dejar": 12, "volver_hasta": 1, "volver_semanas": 3}
UNA = {"quitar": 4, "dejar": 4, "volver_hasta": 0, "volver_semanas": 1}
S, P, M = "solo", "propone", "a mano"
CASOS = [  # en español, en inglés, nivel, distintas, umbral, qué espera
    ("una semana tranquila", "a quiet week", S, [1], U, S),
    ("uno menos que quitar", "one below quitar", S, [1, 4], U, S),
    ("justo en quitar", "exactly at quitar", S, [0, 5], U, P),
    ("uno menos que dejar", "one below dejar", S, [2, 8], U, P),
    ("justo en dejar", "exactly at dejar", S, [2, 1, 9], U, M),
    ("ya proponía y llega a dejar", "it was proposing and reaches dejar", P, [1, 11], U, M),
    ("proponía y pasa quitar, sin llegar a dejar", "it was proposing and goes past quitar, below dejar", P, [6], U, P),
    ("una sola semana buena no alcanza", "a single good week isn't enough", P, [2], U, P),
    ("dos buenas seguidas: sube", "two good ones in a row: it goes up", P, [2, 2], U, S),
    ("dos buenas después de una mala", "two good ones after a bad one", P, [6, 1, 2], U, S),
    ("dos buenas, pero no seguidas", "two good ones, but not in a row", P, [1, 3, 2], U, P),
    ("la última no es buena", "the last one isn't good", P, [1, 1, 3], U, P),
    ("a mano, dos buenas: sube un solo escalón", "by hand, two good ones: it goes up a single step", M, [1, 0], U, P),
    ("a mano, una sola buena", "by hand, a single good one", M, [0], U, M),
    ("a mano y sigue mal", "by hand and still bad", M, [10, 7], U, M),
    ("en solo, dos buenas: sigue en solo", "at alone, two good ones: it stays at alone", S, [1, 1], U, S),
    ("a mano, una buena después de una mala", "by hand, a good one after a bad one", M, [10, 1], U, M),
    ("a mano, dos buenas, pero no seguidas", "by hand, two good ones, but not in a row", M, [1, 3, 2], U, M),
    ("a mano: dos no alcanzan si pide tres", "by hand: two aren't enough if it asks for three", M, [1, 1], TRES, M),
    ("con otros umbrales: dos no alcanzan si pide tres", "other thresholds: two aren't enough if it asks for three", P, [1, 1], TRES, P),
    ("con otros umbrales: tres seguidas", "other thresholds: three in a row", P, [5, 1, 0, 1], TRES, S),
    ("quitar y dejar iguales", "quitar and dejar the same", S, [0, 4], UNA, M),
    ("pide una sola semana", "it asks for a single week", M, [6, 0], UNA, P),
]


def principal():
    en = sys.argv[1:] == ["en"]
    if sys.argv[1:] not in ([], ["en"], ["es"]):
        sys.exit(__doc__)
    umbrales, siguiente = cargar_umbrales(en)
    fallas = 0
    for es, ingles, nivel, distintas, umbral, espera in CASOS:
        try:
            salio = siguiente(nivel, list(distintas), dict(umbral))
            if salio is None:
                problema = "it returned nothing: a return is missing" if en else "no devolvió nada: falta un return"
            else:
                problema = "" if salio == espera else f"{'gave' if en else 'dio'} {salio!r}"
        except Exception as error:
            problema = f"{type(error).__name__}: {error}"
        fallas += bool(problema)
        marca = ("FAIL " if problema else "ok   ") if en else ("FALLA" if problema else "bien ")
        print(marca, f"siguiente: {ingles if en else es}" + (f"  <- {problema}" if problema else ""))
    falta = problemas_de(umbrales, en)
    for tarea, texto in falta:
        print("FAIL " if en else "FALLA", f"UMBRALES, {tarea}: {texto}")
    if fallas or falta:
        sys.exit(f"\nTo review: {fallas + len(falta)}. Start with the first one that fails." if en
                 else f"\nPara revisar: {fallas + len(falta)}. Empezá por el primero que falla.")
    print("\nAll good. This tests the rule and that the thresholds are complete, not whether they suit you." if en
          else "\nTodo bien. Esto prueba la regla y que los umbrales estén completos, no que te convengan.")


if __name__ == "__main__":
    principal()
