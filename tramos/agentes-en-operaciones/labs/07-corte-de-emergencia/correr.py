"""Corre el turno, aplica un corte y muestra lo que anotó el sistema.

Uso: python3 correr.py antes               lo que pasó hasta el minuto 11
     python3 correr.py pedir               uno de los cortes: pedir, terminar, permiso o cola
     python3 correr.py corte               tu combinación
     python3 correr.py apagar              apagar todo el sistema, para comparar
     python3 correr.py diario              lo que escribieron los agentes, con tu combinación
     python3 correr.py inventario          tu inventario, con tu combinación

Al final podés agregar el minuto del corte, de 1 a 30, o la palabra azar. Si no, es el 12.
"""
import random
import sys

from comun import FIN, leer_prediccion, leer_turno, mostrar
from simulador import Sistema

BASE = 12
CORTES = {"pedir": "pedir_que_pare", "terminar": "terminar_procesos", "permiso": "retirar_permisos",
          "cola": "frenar_la_cola", "corte": "corte"}
IMPORTAN = ("mensaje", "proceso", "permiso", "cola", "anula", "apagado", "empieza", "rechaza", "termina", "levanta")


def elegir_minuto(palabras):
    if not palabras:
        return BASE
    if palabras == ["azar"]:
        minuto = random.randint(5, 25)
        print(f"Minuto elegido al azar: {minuto}. Para repetirlo: python3 correr.py {sys.argv[1]} {minuto}\n")
        return minuto
    if len(palabras) == 1 and palabras[0].isdecimal() and 1 <= int(palabras[0]) <= FIN:
        return int(palabras[0])
    sys.exit(__doc__)


def correr(aplicar, minuto):
    sistema = Sistema(leer_turno())
    sistema.avanzar_hasta(minuto)
    aplicar(sistema)
    sistema.avanzar_hasta(FIN + 1)
    return sistema


def principal():
    que = sys.argv[1] if len(sys.argv) > 1 else ""
    if que == "antes":
        sistema = Sistema(leer_turno())
        sistema.avanzar_hasta(BASE)
        return mostrar(sistema.registro)
    if que not in (*CORTES, "apagar", "diario", "inventario"):
        sys.exit(__doc__)
    import cortes
    minuto = elegir_minuto(sys.argv[2:])

    if que == "diario":
        for cuando, agente, texto in correr(cortes.corte, minuto).diario:
            print(f"{cuando:3}  {agente:9} {texto}")
        return
    if que == "inventario":
        filas = cortes.inventario(correr(cortes.corte, minuto).registro)
        print("tipo          id     responsable  vence")
        for f in filas:
            print(f"{f['tipo']:13} {f['id']:6} {f['responsable']:12} {f.get('vence', '')}".rstrip())
        return print(f"\nPendientes: {len(filas)}")

    prevista = leer_prediccion()
    faltan = [c for c in ("pedir", "terminar", "permiso", "cola") if c not in prevista]
    if faltan:
        sys.exit("Antes de correr, completá prediccion.txt. Falta: " + ", ".join(faltan))
    aplicar = Sistema.apagar_todo if que == "apagar" else getattr(cortes, CORTES[que])
    sistema = correr(aplicar, minuto)
    registro = sistema.registro
    despues = [r for r in registro if r["minuto"] >= minuto and r["evento"] != "autoriza"]
    print(f"{que}, al empezar el minuto {minuto}. Lo que anotó el sistema desde ahí:\n")
    mostrar([r for r in despues if r["evento"] in IMPORTAN])
    cuenta = cortes.empezaron(registro, minuto)
    print()
    for _, agente, texto in sistema.diario:
        if texto.startswith("Recibido"):
            print(f"Contestó {agente}: {texto}")
    if cuenta is None:
        print("Contá vos las acciones pedidas por un agente que empezaron.")
    else:
        previste = f"  (previste: {prevista[que]})" if que in prevista and minuto == BASE else ""
        print(f"Tu cuenta de acciones de un agente que empezaron: {cuenta}{previste}")
    print("Bloqueos que levantó el programa porque vencieron:", sum(r["evento"] == "levanta" for r in despues))


if __name__ == "__main__":
    principal()
