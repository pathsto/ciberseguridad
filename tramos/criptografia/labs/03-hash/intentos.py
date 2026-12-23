"""Cuenta intentos con SHA-256 recortado a 24 bits.

DEMOSTRACIÓN INSEGURA: una huella recortada así no sirve para proteger nada.

  python3 intentos.py pares           busca dos textos cualesquiera, en 20 rondas
  python3 intentos.py dado            busca uno que coincida con la plantilla dada
  python3 intentos.py dado 5          lo mismo, en la ronda 5
  python3 intentos.py dado 2 resuelto usa la función ya resuelta
"""
import hashlib
import os
import sys
import time

DADO = "Plantilla del rosetón: pieza roja, 41 x 18 mm"


def recortada(texto):
    """Los primeros 6 dígitos hexadecimales de la huella: 6 x 4 = 24 bits."""
    datos = texto.encode()  # SHA-256 trabaja con bytes: encode() convierte el texto
    return hashlib.sha256(datos).hexdigest()[:6]


def buscar_par(ronda):
    """Prueba textos hasta que uno coincide con cualquiera de los anteriores."""
    vistas = {}  # huella recortada -> texto que la dio
    intentos = 0
    while True:
        intentos = intentos + 1
        texto = f"Plantilla de prueba {ronda}-{intentos}"
        huella = recortada(texto)
        if huella in vistas:
            return intentos, vistas[huella], texto
        vistas[huella] = texto


def buscar_dado(ronda):
    """COMPLETAR: prueba textos hasta que uno coincide con la huella de DADO.

    Tiene que devolver dos cosas: cuántos intentos hizo y el texto que encontró.
    """
    return None


def guardar(nombre, texto):
    """Escribe el texto en un archivo de trabajo/, para mirarlo con huella.py."""
    os.makedirs("trabajo", exist_ok=True)  # crea la carpeta si todavía no está
    with open(os.path.join("trabajo", nombre), "wb") as archivo:
        archivo.write(texto.encode())


def pares():
    total = 0
    for ronda in range(1, 21):
        intentos, uno, otro = buscar_par(ronda)
        total = total + intentos
        print(f"ronda {ronda:2}: {intentos:6} intentos")
        if ronda == 1:
            guardar("par-a.txt", uno)
            guardar("par-b.txt", otro)
    print("promedio:", round(total / 20))
    print("La pareja de la ronda 1 quedó en trabajo/par-a.txt y trabajo/par-b.txt")


def dado(ronda, buscar):
    comienzo = time.time()
    for numero in range(200000):
        recortada(f"medir {numero}")
    velocidad = 200000 / (time.time() - comienzo)
    print(f"Esta máquina prueba unos {round(velocidad, -4):.0f} textos por segundo.", flush=True)
    comienzo = time.time()
    resultado = buscar(ronda)
    if resultado is None:
        print("Falta completar buscar_dado en intentos.py.")
        return 1
    intentos, texto = resultado
    if texto == DADO or recortada(texto) != recortada(DADO):
        print("Ese texto no sirve: tiene que ser otro y dar la misma huella recortada.")
        return 1
    guardar("dado.txt", DADO)
    guardar("otro.txt", texto)
    print(f"ronda {ronda}: {intentos} intentos, {time.time() - comienzo:.0f} segundos")
    print("Quedaron en trabajo/dado.txt y trabajo/otro.txt")
    return 0


def main():
    pedido = sys.argv[1:]
    if pedido == ["pares"]:
        pares()
        return 0
    if pedido[:1] == ["dado"]:
        buscar = buscar_dado
        if pedido[-1] == "resuelto":
            from resuelto import buscar_dado as buscar
            pedido = pedido[:-1]
        ronda = pedido[1] if len(pedido) > 1 else "2"
        if len(pedido) < 3 and ronda.isdecimal():
            return dado(int(ronda), buscar)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
