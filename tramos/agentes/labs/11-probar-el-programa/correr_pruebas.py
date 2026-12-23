"""Corre test_agente.py y anota cómo terminó cada prueba. Lo usa comprobar.py.

Uso: python3 correr_pruebas.py CARPETA SALIDA [al-reves]
"""
import json
import sys
import unittest

sys.dont_write_bytecode = True
carpeta, salida = sys.argv[1:3]
sys.path.insert(0, carpeta)


def aplanar(grupo):
    for cosa in grupo:
        if isinstance(cosa, unittest.TestSuite):
            yield from aplanar(cosa)
        else:
            yield cosa


def nombre(prueba):
    # Un subTest cuenta como la prueba que lo contiene.
    return getattr(prueba, "test_case", prueba).id().replace("test_agente.", "", 1)


def principal():
    try:
        import test_agente
    except (Exception, SystemExit) as error:
        return {"carga": f"{type(error).__name__}: {error}"}
    pruebas = list(aplanar(unittest.defaultTestLoader.loadTestsFromModule(test_agente)))
    if "al-reves" in sys.argv:
        pruebas.reverse()
    resultado = unittest.TestResult()
    unittest.TestSuite(pruebas).run(resultado)
    estados = {nombre(p): "bien" for p in pruebas}
    estados.update({nombre(p): "salteada" for p, _ in resultado.skipped + resultado.expectedFailures})
    estados.update({nombre(p): "falló" for p, _ in resultado.failures})
    estados.update({nombre(p): "falló" for p in resultado.unexpectedSuccesses})
    # Si se cortó el fake model, porque se le terminó el guion, no fue el programa.
    estados.update({nombre(p): "sin final" if "el guion se terminó" in t else "error" for p, t in resultado.errors})
    return {"pruebas": estados}


with open(salida, "w", encoding="utf-8") as archivo:
    json.dump(principal(), archivo)
