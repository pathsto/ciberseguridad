"""Le manda avisos nuevos a tu receptor.py y dice cuáles contesta mal.

Uso: python3 check.py
"""
import json
import sys

from avisos import CLAVE_PUERTO, calcular
from receptor import decidir

NUEVE = 1796893200  # el 10 de diciembre de 2026 a las 9:00, hora universal


def aviso(numero, hora, bandejas=4):
    """Arma un aviso como los manda la sucursal del puerto, con su MAC."""
    datos = {"sucursal": "puerto", "numero": numero, "hora": hora, "pan": "figaza", "bandejas": bandejas}
    cuerpo = json.dumps(datos, separators=(",", ":")).encode()
    return cuerpo, calcular(CLAVE_PUERTO, cuerpo)


a101 = aviso(101, NUEVE)
alterado = aviso(102, NUEVE + 90, 40)[0], aviso(102, NUEVE + 90)[1]
reescrito = json.dumps(json.loads(aviso(109, NUEVE + 600)[0])).encode(), aviso(109, NUEVE + 600)[1]

# Qué es, el aviso, la hora de la cuadra cuando llega y lo que se espera. Llegan en este orden.
CASOS = [
    ("el 101, nuevo", a101, NUEVE + 2, ["acepta"]),
    ("el mismo 101, copiado, un minuto después", a101, NUEVE + 62, ["repetido"]),
    ("un aviso alterado que dice ser el 102", alterado, NUEVE + 92, ["mac"]),
    ("el 102 verdadero", aviso(102, NUEVE + 90), NUEVE + 95, ["acepta"]),
    ("un reintento del 102, con hora nueva", aviso(102, NUEVE + 120), NUEVE + 121, ["repetido"]),
    ("el 104, que llegó antes que el 103", aviso(104, NUEVE + 200), NUEVE + 201, ["acepta"]),
    ("el 103, que llegó después", aviso(103, NUEVE + 190), NUEVE + 205, ["acepta"]),
    ("el 105, demorado 301 segundos", aviso(105, NUEVE + 210), NUEVE + 511, ["fuera de hora"]),
    ("un reintento del 105, con hora nueva", aviso(105, NUEVE + 520), NUEVE + 521, ["acepta"]),
    ("el 106, demorado 300 segundos justos", aviso(106, NUEVE + 230), NUEVE + 530, ["acepta"]),
    ("el 107, con la hora adelantada 301 segundos", aviso(107, NUEVE + 841), NUEVE + 540, ["fuera de hora"]),
    ("el 108, con la hora adelantada 300 segundos", aviso(108, NUEVE + 850), NUEVE + 550, ["acepta"]),
    ("el 109, con el JSON reescrito con otros espacios", reescrito, NUEVE + 601, ["mac"]),
    ("el mismo 101 del principio, una hora después", a101, NUEVE + 3602, ["fuera de hora", "repetido"]),
    ("un reintento del 101, una hora después, con hora nueva", aviso(101, NUEVE + 3610), NUEVE + 3611, ["repetido"]),
]


def main():
    aceptados = []
    mal = 0
    for nombre, (cuerpo, mac), ahora, esperado in CASOS:
        try:
            dio = decidir(cuerpo, mac, ahora, aceptados)
        except Exception as error:
            dio = f"se cortó con {type(error).__name__}: {error}"
        if dio in esperado:
            print("bien    ", nombre)
        else:
            mal += 1
            print(f"REVISAR  {nombre}. Tu receptor devolvió: {dio}")
    if mal:
        print(f"Casos para revisar: {mal} de {len(CASOS)}")
        return 1
    print(f"Todo coincide: {len(CASOS)} casos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
