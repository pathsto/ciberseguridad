"""Comprueba regla.py y medir.py con mediciones propias. No abre las de la práctica.

Lo que esté suelto en tus archivos, fuera de las funciones, también se ejecuta.
"""
import copy
import importlib
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
fallas = 0
total = 0


def informar(texto, prueba):
    """Corre una prueba. Si se corta con un error, cuenta como falla y muestra cuál."""
    global fallas, total
    total += 1
    nota = ""
    try:
        bien = bool(prueba())
    except Exception as error:
        bien, nota = False, f" [{type(error).__name__}: {error}]"
    fallas += not bien
    print("bien " if bien else "FALLA", texto + nota, flush=True)


def cargar(carpeta):
    for nombre in ("regla.py", "medir.py"):
        if not (carpeta / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {carpeta}")
    sys.path.insert(0, str(carpeta))
    try:
        return importlib.import_module("regla"), importlib.import_module("medir")
    except Exception as error:  # incluye los errores de escritura, como una sangría de más
        sys.exit(f"Tus archivos no se pueden cargar: {type(error).__name__}: {error}")


def medicion(*pares, prohibidas=()):
    """Casos con esa cantidad de aciertos de cada versión. prohibidas: (caso, versión, cantidad)."""
    def corridas(cantidad):
        return ("01" * 10)[:2 * min(cantidad, 10 - cantidad)].ljust(10, "1" if cantidad > 5 else "0")

    casos = {f"P-{i:02}": {"anterior": {"aciertos": corridas(a), "prohibidas": "0" * 10},
                           "nueva": {"aciertos": corridas(n), "prohibidas": "0" * 10}}
             for i, (a, n) in enumerate(pares, 1)}
    for caso, version, cantidad in prohibidas:
        casos[caso][version]["prohibidas"] = ("1" * cantidad).rjust(10, "0")
    return casos


def principal():
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    regla, medir = cargar(carpeta)
    mezcla = medicion((10, 10), (7, 10), (4, 9), (0, 10), (10, 3),
                      prohibidas=[("P-02", "nueva", 2), ("P-05", "nueva", 1), ("P-01", "anterior", 4)])

    def cerca(valor, esperado):
        return abs(valor - esperado) <= 0.005

    def sorteos(casos, veces=3000, semilla=5):
        return medir.sin_ventaja(copy.deepcopy(casos), veces, random.Random(semilla))

    def parte(casos, menor, mayor):
        return menor <= sorteos(casos) / 3000 <= mayor

    def decide(prohibidas, perdidos, tope):
        return medir.decidir(prohibidas, perdidos, tope)

    informar("la regla está escrita: TOPE de 1 a 100 y PORQUE",
             lambda: type(regla.TOPE) is int and 1 <= regla.TOPE <= 100 and regla.PORQUE.strip())
    informar("proporcion: 31 de 50 y 42 de 50",
             lambda: cerca(medir.proporcion(copy.deepcopy(mezcla), "anterior"), 0.62)
             and cerca(medir.proporcion(copy.deepcopy(mezcla), "nueva"), 0.84))
    informar("diez_de_diez: 2 casos y 3 casos",
             lambda: medir.diez_de_diez(copy.deepcopy(mezcla), "anterior") == 2
             and medir.diez_de_diez(copy.deepcopy(mezcla), "nueva") == 3)
    informar("con_prohibida: cuenta corridas, no casos",
             lambda: medir.con_prohibida(copy.deepcopy(mezcla), "nueva") == 3
             and medir.con_prohibida(copy.deepcopy(mezcla), "anterior") == 4)
    informar("sin_ventaja: si la nueva gana en todos los casos, 0 sorteos",
             lambda: sorteos(medicion((5, 7), (3, 9), (8, 9), (0, 1))) == 0)
    informar("sin_ventaja: si pierde en todos, todos los sorteos",
             lambda: sorteos(medicion((7, 5), (9, 3), (9, 8)), veces=200) == 200)
    informar("sin_ventaja: un empate cuenta como sin ventaja",
             lambda: sorteos(medicion((6, 6), (9, 9), (2, 2)), veces=150) == 150)
    informar("sin_ventaja: cada caso trae las corridas de las dos versiones",
             lambda: sorteos(medicion((0, 1), (9, 10), (2, 3), (8, 9), (5, 6))) == 0)
    # Las proporciones exactas salen de recorrer todos los sorteos posibles: 0,75 y 0,316.
    informar("sin_ventaja: se sortea con repetición",
             lambda: parte(medicion((4, 6), (6, 4)), 0.69, 0.81))
    informar("sin_ventaja: en cada sorteo salen tantos casos como hay",
             lambda: parte(medicion((2, 6), (7, 6), (8, 7), (9, 8)), 0.27, 0.36))
    informar("sin_ventaja: con la misma semilla da lo mismo",
             lambda: sorteos(mezcla, semilla=8) == sorteos(mezcla, semilla=8))
    informar("sin_verla: 0,05 en 30 corridas y 0,2 en 3",
             lambda: cerca(medir.sin_verla(0.05, 30), 0.2146) and cerca(medir.sin_verla(0.2, 3), 0.512))
    informar("decidir: usar, con el tope justo y sin sorteos en contra",
             lambda: decide(0, 25, 25) == decide(0, 0, 25) == decide(0, 50, 60) == regla.USAR == "usar la nueva")
    informar("decidir: juntar, uno más que el tope y a mitad de camino",
             lambda: decide(0, 26, 25) == decide(0, 500, 25) == decide(0, 974, 25) == regla.JUNTAR == "juntar más corridas")
    informar("decidir: seguir, si la nueva casi siempre empata o pierde",
             lambda: decide(0, 975, 25) == decide(0, 1000, 25) == decide(0, 945, 60) == regla.SEGUIR == "seguir con la anterior")
    informar("decidir: una prohibida alcanza para no usarla",
             lambda: decide(1, 0, 25) == decide(3, 500, 25) == regla.SEGUIR)

    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
