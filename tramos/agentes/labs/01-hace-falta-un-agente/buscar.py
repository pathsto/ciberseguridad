# Hace de la herramienta buscar_equipo: lee una ficha y no cambia nada.
# Uso: python3 buscar.py E-12      o      python3 buscar.py "impresora taller"
import sys

from comun import leer, palabras


def buscar_equipo(texto):
    buscadas = [p for p in palabras(texto) if p not in ("de", "del", "la", "el", "los", "las")]
    if not buscadas:
        return []
    return [e for e in leer("equipos.json")
            if all(p in palabras(e["codigo"] + " " + e["nombre"]) for p in buscadas)]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python3 buscar.py E-12   o   python3 buscar.py "impresora taller"')
    pedido = " ".join(sys.argv[1:])
    fichas = buscar_equipo(pedido)
    if not fichas:
        print(f"Nada con «{pedido}». Probá con el código o con menos palabras del nombre.")
    for ficha in fichas:
        print(f"{ficha['codigo']}  {ficha['nombre']}\n      {ficha['nota']}")
