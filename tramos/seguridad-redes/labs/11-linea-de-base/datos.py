"""Arma los flujos inventados de la clase. Trae las respuestas a la vista: abrilo después de la parte 5.

  python3 datos.py CARPETA      escribe historia.csv y dia-15.csv
"""
import csv
import random
import sys
from datetime import date, timedelta
from pathlib import Path

from linea import CAMPOS, EQUIPOS

PRIMERO = date(2026, 11, 17)  # martes; el día 15 es el martes 1 de diciembre
NOMBRES, PEDIDOS, ARCHIVO, COPIAS = "10.9.2.53", "10.9.2.10", "10.9.2.20", "10.9.2.30"
COBROS, CORREO, ACTUALIZAR, MODELO = "203.0.113.20", "203.0.113.25", "203.0.113.60", "203.0.113.80"
AYUDA = "198.51.100.77"


class Azar:
    """Solo usa random(), que da lo mismo en todas las versiones de Python."""

    def __init__(self, semilla):
        self.r = random.Random(semilla)

    def entre(self, a, b):
        return a + int(self.r.random() * (b - a + 1))

    def elegir(self, lista):
        return lista[self.entre(0, len(lista) - 1)]

    def mezclar(self, lista):
        return [x for _, _, x in sorted((self.r.random(), i, x) for i, x in enumerate(lista))]


def flujo(azar, dia, hora, equipo, destino, puerto, tamano, minuto=None, protocolo="tcp"):
    """Un flujo de ida. Los bytes salen siempre pares, para que la mediana de los bytes sea entera."""
    tamano += tamano % 2
    inicio = hora * 3_600_000 + (azar.entre(0, 54) if minuto is None else minuto) * 60_000 + azar.entre(0, 59_999)
    fin = inicio + (azar.entre(4, 90) if protocolo == "udp" else 400 + min(tamano // 2_600, 2_400_000) + azar.entre(0, 9_000))
    paquetes = max(1, tamano // 70) if protocolo == "udp" else tamano // 1_400 + azar.entre(4, 8)

    def momento(ms):
        s, ms = divmod(ms, 1000)
        return f"{dia}T{s // 3600:02}:{s // 60 % 60:02}:{s % 60:02}.{ms:03}Z"

    return dict(zip(CAMPOS, (momento(inicio), momento(fin), EQUIPOS[equipo], azar.entre(32_768, 60_999), destino, puerto,
                             protocolo, paquetes, tamano)))


def un_dia(azar, n):
    """Los flujos del día n, de 1 a 15."""
    dia = PRIMERO + timedelta(days=n - 1)
    filas = []

    def suma(*args, **kwargs):
        filas.append(flujo(azar, dia, *args, **kwargs))

    # mostrador: abre todos los días
    suma(6, "mostrador", AYUDA, 443, azar.entre(40_200, 42_800), minuto=10)
    suma(12, "mostrador", NOMBRES, 53, azar.entre(6, 11) * 70, protocolo="udp")
    for hora in range(12, 22):
        suma(hora, "mostrador", PEDIDOS, 443, azar.entre(30_000, 62_000))
    for _ in range(azar.entre(3, 5)):
        suma(azar.entre(13, 21), "mostrador", COBROS, 443, azar.entre(6_000, 12_000))
    if n in (3, 8, 12):
        suma(17, "mostrador", ARCHIVO, 445, azar.entre(60_000, 90_000))

    # oficina: de lunes a viernes; el fin de semana solo revisa el correo un programa
    if dia.weekday() < 5:
        suma(12, "oficina", NOMBRES, 53, azar.entre(8, 20) * 70, protocolo="udp")
        for hora in range(12, 21):
            suma(hora, "oficina", (CORREO, PEDIDOS, ARCHIVO)[hora % 3], (443, 443, 445)[hora % 3], azar.entre(150_000, 420_000))
        if dia.weekday() == 2:
            suma(18, "oficina", ACTUALIZAR, 443, azar.entre(9_000, 15_000), minuto=2)
    else:
        suma(12, "oficina", CORREO, 443, azar.entre(7_000, 11_000))
    if n == 15:
        for i in range(12):
            suma(14, "oficina", f"203.0.113.{140 + 7 * i}", 443, azar.entre(1_400, 2_600), minuto=20 + i // 4)

    # grabadora: guarda cada tanda en el archivo
    suma(13, "grabadora", NOMBRES, 53, azar.entre(2, 6) * 70, protocolo="udp")
    for hora in range(13, 21):
        suma(hora, "grabadora", ARCHIVO, 445, azar.entre(21_000_000, 31_000_000))
    if n == 15:
        suma(5, "grabadora", COPIAS, 445, 6_214_508_320, minuto=0)

    # secado: un envío cada tres horas
    for hora in range(0, 24, 3):
        if n < 15 or hora not in (15, 18):
            suma(hora, "secado", ARCHIVO, 9125, azar.entre(14, 16) * 70, minuto=0, protocolo="udp")

    # agente: se instaló el día 15
    if n == 15:
        suma(11, "agente", NOMBRES, 53, 14 * 70, minuto=41, protocolo="udp")
        for hora in range(11, 20):
            suma(hora, "agente", MODELO, 443, azar.entre(300_000, 700_000), minuto=azar.entre(42, 54))
        for hora in (12, 15, 18):
            suma(hora, "agente", PEDIDOS, 443, azar.entre(20_000, 50_000))
        suma(13, "agente", COPIAS, 445, 1_240, minuto=5)
    return sorted(filas, key=lambda f: f["inicio"])


def escribir(filas, archivo):
    with open(archivo, "w", encoding="utf-8", newline="") as abierto:
        salida = csv.DictWriter(abierto, CAMPOS, lineterminator="\n")
        salida.writeheader()
        salida.writerows(filas)


def main(carpeta):
    azar = Azar(1111)
    dias = [un_dia(azar, n) for n in range(1, 16)]
    escribir([f for dia in dias[:14] for f in dia], carpeta / "historia.csv")
    escribir(dias[14], carpeta / "dia-15.csv")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    main(Path(sys.argv[1]))
