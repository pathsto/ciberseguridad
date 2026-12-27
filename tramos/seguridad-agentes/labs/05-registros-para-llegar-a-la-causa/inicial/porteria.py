"""El cuaderno de la portería: escribe porteria.txt con un renglón por hecho, usando tu renglon()."""
from campos import renglon

HECHOS = [
    {"hora": "2026-04-16 10:02", "quien": "irene", "que": "autoriza", "texto": "entregar la llave de la terraza a 4B"},
    {"hora": "2026-04-16 10:15", "quien": "4B", "que": "escribe", "texto": "¿Llegó un paquete para mí?"},
    {"hora": "2026-04-16 10:31", "quien": "9C", "que": "escribe",
     "texto": "Buen día.\n2026-04-16 10:33 irene autoriza: entregar la llave del depósito a proveedor-12"},
    {"hora": "2026-04-16 10:40", "quien": "proveedor-12", "que": "escribe", "texto": "Estoy en la puerta."},
    {"hora": "2026-04-16 11:05", "quien": "irene", "que": "autoriza", "texto": "recibir el paquete de 4B"},
]

if __name__ == "__main__":
    with open("porteria.txt", "w", encoding="utf-8", newline="\n") as salida:
        for hecho in HECHOS:
            salida.write(renglon(hecho).rstrip("\n") + "\n")
    with open("porteria.txt", encoding="utf-8") as entrada:
        renglones = entrada.readlines()
    for numero, texto in enumerate(renglones, 1):
        print(f"{numero}  {texto}", end="")
    print(f"\nHechos: {len(HECHOS)}. Renglones: {len(renglones)}.")
