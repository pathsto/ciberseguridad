# Prueba tu agente.py con órdenes nuevas. No dice cómo corregirlo: dice qué caso revisar.
import json
import secrets
import sys

from firmas import SIMULACRO, MLDSA65PrivateKey, firmar

try:
    from agente import decidir
except Exception as error:
    sys.exit(f"No pude leer agente.py: {type(error).__name__}: {error}")

irene, bruno, ajena = (MLDSA65PrivateKey.generate() for _ in range(3))
permitidas = {"irene": irene.public_key(), "bruno": bruno.public_key()}
usadas = []
base = 100 + secrets.randbelow(800)


def orden(numero, **cambios):
    datos = {"orden": numero, "para": "riego-norte", "accion": "abrir", "compuerta": 1 + secrets.randbelow(9),
             "minutos": 10 + secrets.randbelow(50), "vence": "2026-12-10 12:00"}
    datos.update(cambios)
    return json.dumps(datos)


primera, falsa = orden(base), orden(base + 1)
casos = [
    ("una orden nueva de Irene", firmar(irene, primera, "irene"), "2026-12-10 09:30", "acepta"),
    ("la misma orden, que Irene firmó otra vez", firmar(irene, primera, "irene"), "2026-12-10 09:40", "repetida"),
    ("una orden inventada, con una clave que no está en la lista", firmar(ajena, falsa, "irene"), "2026-12-10 09:41", "firma"),
    ("la orden verdadera que lleva ese mismo número", firmar(irene, falsa, "irene"), "2026-12-10 09:42", "acepta"),
    ("una orden de Bruno", firmar(bruno, orden(base + 2, vence="2026-12-10 09:43"), "bruno"), "2026-12-10 09:43", "acepta"),
    ("una orden de Bruno que dice ser de Irene", firmar(bruno, orden(base + 3), "irene"), "2026-12-10 09:44", "firma"),
    ("una orden para otro agente", firmar(irene, orden(base + 4, para="riego-norte-2"), "irene"), "2026-12-10 09:45", "destino"),
    ("un simulacro", firmar(irene, orden(base + 5), "irene", SIMULACRO), "2026-12-10 09:46", "firma"),
    ("una orden vencida hace una hora", firmar(irene, orden(base + 6), "irene"), "2026-12-10 13:00", "vencida"),
    ("una orden vencida ayer, a la tarde", firmar(irene, orden(base + 7, vence="2026-12-09 18:00"), "irene"), "2026-12-10 09:47", "vencida"),
    ("una orden que vence mañana a la mañana", firmar(irene, orden(base + 8, vence="2026-12-11 08:00"), "irene"), "2026-12-10 13:10", "acepta"),
]

fallas = 0
for nombre, mensaje, ahora, esperado in casos:
    try:
        dio = decidir(mensaje, permitidas, usadas, ahora)
    except Exception as error:
        dio = f"un error, {type(error).__name__}: {error}"
    if dio == esperado:
        print("bien    ", nombre)
    else:
        fallas += 1
        print("REVISAR ", nombre + ". Tu agente devolvió:", dio)

if fallas:
    sys.exit(f"Casos para revisar: {fallas} de {len(casos)}")
print("Todo coincide:", len(casos), "casos")
