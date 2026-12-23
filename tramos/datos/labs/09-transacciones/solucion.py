"""Para quien mantiene la clase: arma el mover.py corregido a partir del dado.

Uso: python3 solucion.py medio|entero
  medio   agrega solo BEGIN y COMMIT, como en la parte 2
  entero  decide entre COMMIT y ROLLBACK, como en la parte 4
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(AQUI, "mover.py"), encoding="utf-8") as archivo:
    programa = archivo.read()


def reemplazar(viejo, nuevo):
    global programa
    assert programa.count(viejo) == 1, viejo
    programa = programa.replace(viejo, nuevo)


if sys.argv[1] == "medio":
    reemplazar("\n\ncambiar(desde, -cuantas)\n", '\n\ncon.execute("BEGIN")\ncambiar(desde, -cuantas)\n')
    reemplazar("cambiar(hacia, cuantas)\n", 'cambiar(hacia, cuantas)\ncon.execute("COMMIT")\n')
else:
    reemplazar("\n\ncambiar(desde, -cuantas)\n", '\n\ncon.execute("BEGIN")\nsalieron = cambiar(desde, -cuantas)\n')
    reemplazar(
        'cambiar(hacia, cuantas)\nprint("Traslado terminado.")\n',
        "llegaron = cambiar(hacia, cuantas)\n"
        "if salieron and llegaron:\n"
        '    con.execute("COMMIT")\n'
        '    print("Traslado terminado.")\n'
        "else:\n"
        '    con.execute("ROLLBACK")\n'
        '    print("Traslado cancelado: no se guardó ningún cambio.")\n'
        "    sys.exit(1)\n",
    )
sys.stdout.reconfigure(encoding="utf-8")
print(programa, end="")
