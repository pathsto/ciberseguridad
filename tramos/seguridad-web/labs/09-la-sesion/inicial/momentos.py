"""Prueba una copia vieja de la cookie en cada momento de la sesión. Cada fila usa un taller nuevo."""
from unittest.mock import patch

from apoyo import MINUTO, Taller
from taller import ingreso


def antes_de_entrar(taller):
    ana = taller.navegador()
    ana.pedir("GET", "/reparaciones/1")  # sin cuenta: la aplicación recuerda qué página quería
    copia = ana.copiar()
    ana.ingresar("ana")
    return copia, ana


def recien_entro(taller):
    ana = taller.navegador("ana")
    return ana.copiar(), ana


def sin_uso(taller):
    ana = taller.navegador("ana")
    copia = ana.copiar()
    taller.reloj.adelantar(31 * MINUTO)
    return copia, ana


def ocho_horas(taller):
    ana = taller.navegador("ana")
    copia = ana.copiar()
    for _ in range(24):
        taller.reloj.adelantar(20 * MINUTO)
        copia.adentro()  # la copia se usa cada 20 minutos
    taller.reloj.adelantar(1 * MINUTO)
    return copia, ana


def salio(taller):
    ana = taller.navegador("ana")
    copia = ana.copiar()
    ana.salir()
    return copia, ana


def cambio_la_clave(taller):
    ana = taller.navegador("ana")
    copia = ana.copiar()
    ana.cambiar_clave("ana")
    return copia, ana


def cambio_en_otro(taller):
    ana, telefono = taller.navegador("ana"), taller.navegador("ana")
    copia = ana.copiar()
    telefono.cambiar_clave("ana")
    return copia, ana


def salio_en_otro(taller):
    ana, telefono = taller.navegador("ana"), taller.navegador("ana")
    copia = ana.copiar()
    telefono.salir()
    return copia, ana


MOMENTOS = [
    ("copiada antes de entrar", antes_de_entrar),
    ("recién entró", recien_entro),
    ("31 minutos sin uso", sin_uso),
    ("8 horas y 1 minuto, con uso", ocho_horas),
    ("salió", salio),
    ("cambió la clave", cambio_la_clave),
    ("cambió la clave en el teléfono", cambio_en_otro),
    ("salió en el teléfono", salio_en_otro),
]

print("sesión:", ingreso.sesion.__name__.split(".")[-1])
print(f"{'momento':32}{'copia':10}navegador de Ana")
for nombre, preparar in MOMENTOS:
    taller = Taller()
    # Flask firma con time.time: acá también da la hora del reloj de prueba.
    with patch("time.time", taller.reloj):
        copia, ana = preparar(taller)
        print(f"{nombre:32}{'entra' if copia.adentro() else 'no entra':10}"
              f"{'entra' if ana.adentro() else 'no entra'}")
    taller.cerrar()
