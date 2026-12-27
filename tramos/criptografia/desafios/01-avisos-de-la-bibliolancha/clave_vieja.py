# Así se hizo la clave que comparten la oficina y las pantallas.
import hashlib


def clave_de(momento):
    """momento es un texto con el día y la hora, como "2027-05-03 09:15"."""
    return hashlib.sha256(momento.encode()).digest()


# Un aviso que pasó por el repetidor. La marca la calculó la oficina con el marcar que recibiste.
CUERPO = '{"muelle": "ceibo", "numero": 7, "hasta": 202706021900, "texto": "Hoy no hay recorrido: viento del sudeste"}'.encode()
MARCA = "611f8143270e89c9552b33e935704a95c032d9ff2189c72e92564b34ea41edac"
