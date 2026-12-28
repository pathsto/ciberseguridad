"""Un presupuesto común: suma el gasto del mes y avisa al 50, 90 y 100 por ciento. No corta nada.

Uso: python3 presupuesto.py 3000
"""
import sys

from leer import dias, leer


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdecimal() or int(sys.argv[1]) == 0:
        sys.exit("Uso: python3 presupuesto.py CREDITOS, por ejemplo 3000")
    tope, filas = int(sys.argv[1]), leer()
    for mes in sorted({fila["fecha"][:7] for fila in filas}):
        suma, faltan = 0, [50, 90, 100]
        for fecha in [dia for dia in dias(filas) if dia.startswith(mes)]:
            suma += sum(fila["gasto"] for fila in filas if fila["fecha"] == fecha)
            while faltan and suma * 100 >= tope * faltan[0]:
                print(f"{mes}  aviso del {faltan.pop(0)} %, con el gasto del {fecha}: van {suma}")
        print(f"{mes}  hasta el {fecha} suma {suma} de {tope}")


if __name__ == "__main__":
    main()
