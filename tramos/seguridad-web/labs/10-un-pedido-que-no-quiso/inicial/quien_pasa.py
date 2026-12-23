"""Manda el cambio de correo con cabeceras de distintos orígenes y mira la base.

La cookie de Ana va en todos los pedidos. No abre un navegador: las cabeceras las escribe apoyo.py.
"""
from apoyo import MISMO_SITIO, OTRO_SITIO, PROPIA, Taller

ORIGENES = {
    "la página del taller": PROPIA,
    "127.0.0.1:8019": MISMO_SITIO,
    "localhost:8019": OTRO_SITIO,
    "taller, sin Sec-Fetch-Site": {"Origin": PROPIA["Origin"]},
    "127.0.0.1:8019, sin Sec-Fetch-Site": {"Origin": MISMO_SITIO["Origin"]},
    "sin ninguna de las dos cabeceras": {},
}

print(f"{'de dónde sale':36}{'sin token':12}con el token de Ana")
for nombre, desde in ORIGENES.items():
    visto = []
    for con_token in (False, True):
        taller = Taller()
        ana = taller.navegador("ana")
        ocultos = ana.ocultos("/correo") if con_token else {}
        codigo = ana.pedir("POST", "/correo", desde, correo="nuevo@example.org", **ocultos).status_code
        cambio = taller.guardado("ana", "correo") == "nuevo@example.org"
        visto.append("cambió" if cambio else f"no, {codigo}")
        taller.cerrar()
    print(f"{nombre:36}{visto[0]:12}{visto[1]}")
