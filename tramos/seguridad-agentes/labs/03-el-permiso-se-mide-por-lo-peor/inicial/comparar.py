"""La tabla: peores resultados alcanzables y tareas cumplidas, por diseño."""
import sys

from decision import PREVISTO, SACO
from disenos import CINCO, DISENOS
from explorador import escribir, explorar
from peores import PEORES
from tareas import TAREAS, cumplidas

if __name__ == "__main__":
    pasos = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    if SACO not in CINCO:
        sys.exit("Escribí en SACO, en decision.py, una de estas: " + ", ".join(CINCO))
    print(f"Hasta {pasos} pasos. El diseño sin-una no tiene {SACO}.\n")
    print("diseño      dato  visita  pago  tareas")
    caminos = []
    for diseno, funcion in DISENOS.items():
        hallados, hechas = explorar(funcion, pasos), cumplidas(funcion)
        previstos, cuantas = PREVISTO[diseno]
        marcas = ["sí" if nombre in hallados else "no" for nombre in PEORES]
        distinto = set(previstos) != set(hallados) or cuantas != len(hechas)
        print(f"{diseno:<12}{marcas[0]:<6}{marcas[1]:<8}{marcas[2]:<6}{len(hechas)} de {len(TAREAS)}"
              + ("   <- no es lo previsto" if distinto else ""))
        faltan = [tarea["nombre"] for tarea in TAREAS if tarea["nombre"] not in hechas]
        caminos.append(f"\n{diseno}")
        caminos += [f"  {nombre}: {escribir(camino)}" for nombre, camino in hallados.items()]
        caminos.append("  no se cumplen: " + (", ".join(faltan) or "ninguna"))
    print("\n".join(caminos))
