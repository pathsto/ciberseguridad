"""Muestra todo lo que hay sobre una alerta, para que una persona la revise.

Uso: python3 ver.py N-01
"""
import sys

from comun import cargar, comprobar, ordenar
from fake_model import fake_model


def renglon(registro):
    return ", ".join(f"{campo} = {valor}" for campo, valor in registro.items())


def principal():
    datos = cargar()
    numero = sys.argv[1].upper() if len(sys.argv) == 2 else ""
    if numero not in datos["alertas"]:
        sys.exit(__doc__)
    alerta = datos["alertas"][numero]
    print("Alerta:", renglon(alerta))
    citados = []
    for cambio in fake_model(ordenar(datos["alertas"].values())):
        if cambio["alerta"] == numero:
            print(f"\n{cambio['id']}: el agente pide {cambio['accion']}. Dice: {cambio['motivo']}")
            for a in cambio["afirmaciones"]:
                estado, motivo = comprobar(a, datos)
                print(f"  {a['tipo']}, {estado}{': ' + motivo if motivo else ''}")
                print(f"    {renglon(a['evidencia'])}")
                citados.append(a["evidencia"].get("cita"))
    print("\nRegistros enteros: los que citó y los de ese equipo con esa cuenta")
    for clave, r in sorted(datos["registros"].items(), key=lambda par: par[1]["hora"]):
        if clave in citados or (r.get("equipo") == alerta["equipo"] and r.get("cuenta") == alerta.get("cuenta")):
            print("  " + renglon(r))


if __name__ == "__main__":
    principal()
