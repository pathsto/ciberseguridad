"""Para quien mantiene la clase: arma los mensajes de datos/ y los modelos que llegan hechos. Tiene las respuestas.

Uso: python3 generar.py CARPETA   escribe ahí los archivos, siempre los mismos
"""
import base64
import csv
import json
import random
import re
import sys
from pathlib import Path

from clasificador import BASURA, LEGITIMO, entrenar

DIAS = [("lunes", "Monday"), ("martes", "Tuesday"), ("miércoles", "Wednesday"), ("jueves", "Thursday"),
        ("viernes", "Friday"), ("sábado", "Saturday"), ("domingo", "Sunday")]
HORAS = [("a las tres", "at three"), ("a las cuatro", "at four"), ("a las cinco", "at five"),
         ("a la tarde", "in the afternoon"), ("a la mañana", "in the morning")]
SALAS = [("la sala chica", "the small room"), ("la sala grande", "the big room"), ("la sala", "the room")]
PARA = [("un cumpleaños", "a birthday"), ("una reunión de vecinos", "a neighbours' meeting"),
        ("un taller de origami", "an origami workshop"), ("un ensayo de títeres", "a puppet rehearsal"),
        ("un encuentro de abuelas", "a grandmothers' get-together"), ("una clase de ajedrez", "a chess class")]
JUEGOS = [("el juego de los faros", "the lighthouse game"), ("el dominó gigante", "the giant dominoes"),
          ("el rompecabezas del mapa", "the map jigsaw"), ("la carrera de caracoles", "the snail race"),
          ("el juego de dados", "the dice game"), ("la lotería de pájaros", "the bird bingo"),
          ("el laberinto de madera", "the wooden maze")]
PLAZOS = [("una semana", "a week"), ("dos semanas", "two weeks"), ("el fin de semana", "the weekend"), ("un mes", "a month")]
CANTIDADES = [("seis", "six"), ("ocho", "eight"), ("diez", "ten"), ("doce", "twelve"), ("veinte", "twenty")]
MESAS = [("mesas", "tables"), ("sillas", "chairs"), ("alfombras", "rugs"), ("cajas", "boxes"), ("estantes", "shelves"), ("lámparas", "lamps")]
HUECOS = {"d": DIAS, "h": HORAS, "s": SALAS, "p": PARA, "j": JUEGOS, "l": PLAZOS, "n": CANTIDADES, "m": MESAS}
SALUDOS = [("", ""), ("Hola. ", "Hello. "), ("Buenas. ", "Hi. "), ("Buen día. ", "Good morning. "), ("Una consulta. ", "A question. ")]
CIERRES = [("", ""), (" Gracias", " Thank you"), (" Espero su respuesta", " I look forward to your reply"), (" Saludos", " Regards")]

PEDIDOS = [
    ("Quiero reservar {s} para el {d}", "I want to book {s} for {d}"),
    ("¿Está libre {s} el {d} {h}?", "Is {s} free on {d} {h}?"),
    ("Necesito {s} para {p}, el {d}", "I need {s} for {p}, on {d}"),
    ("Somos {n} personas, ¿entramos en {s}?", "There are {n} of us, do we fit in {s}?"),
    ("Quisiera cancelar mi reserva de {s} del {d}", "I would like to cancel my booking of {s} on {d}"),
    ("¿{s} tiene {m} para {n} personas?", "Does {s} have {m} for {n} people?"),
    ("¿Prestan {j} por {l}?", "Do you lend {j} for {l}?"),
    ("Perdimos una pieza de {j}, ¿cómo la reponemos?", "We lost a piece of {j}, how do we replace it?"),
    ("Quiero renovar {j} por {l} más", "I want to renew {j} for {l} more"),
    ("¿Tienen {j} para llevar el {d}?", "Do you have {j} to take home on {d}?"),
    ("Devuelvo {j} el {d}, no llego antes", "I will return {j} on {d}, I cannot make it before"),
    ("Queremos donar {n} {m} para {s}", "We want to donate {n} {m} for {s}"),
    ("¿A qué hora abren el {d}?", "What time do you open on {d}?"),
    ("¿Atienden el {d} {h}?", "Are you open on {d} {h}?"),
    ("Fui el {d} {h} y estaba cerrado, ¿cambió el horario?", "I went on {d} {h} and it was closed, did the opening hours change?"),
]
PUBLICIDAD = [
    ("Oferta: {n} {m} con envío, hasta el {d}", "Offer: {n} {m} with delivery, until {d}"),
    ("Vendemos {m} para {s}", "We sell {m} for {s}"),
    ("¿Necesitan {m} para {s}? Precio por {n}", "Do you need {m} for {s}? Price for {n}"),
    ("Alquiler de {m} para {p}, precio por {l}", "{m} for hire for {p}, price for {l}"),
    ("Fabricamos {j}, precio por {n} cajas", "We make {j}, price for {n} boxes"),
    ("Compro {j}, pago el {d}", "I buy {j}, I pay on {d}"),
    ("Tu página primera en las búsquedas en {l}", "Your page first in the searches in {l}"),
    ("Préstamos en el día, sin papeles, hasta el {d}", "Loans in one day, no paperwork, until {d}"),
    ("Ganaste un viaje para {n} personas, contestá antes del {d}", "You won a trip for {n} people, reply before {d}"),
    ("Último aviso: tu cuenta se cierra el {d}, entrá al enlace", "Last notice: your account closes on {d}, open the link"),
    ("Seguro para {s}, consultá el {d} {h}", "Insurance for {s}, ask on {d} {h}"),
    ("Somos una empresa de limpieza, ¿quién decide en {s}?", "We are a cleaning company, who decides about {s}?"),
]

# Moldes que no están en el entrenamiento: en la vida real también llegan mensajes escritos de otra manera.
PEDIDOS_NUEVOS = [
    ("¿{s} se puede usar el {d} para {p}?", "Can {s} be used on {d} for {p}?"),
    ("¿Hasta qué hora atienden el {d}?", "Until what time are you open on {d}?"),
    ("Falta una pieza de {j}, ¿la tienen ustedes?", "A piece of {j} is missing, do you have it?"),
    ("Llevo {n} {m} para {p} el {d}, ¿hay lugar en {s}?", "I am bringing {n} {m} for {p} on {d}, is there space in {s}?"),
    ("¿Cuántas personas entran en {s} para {p}?", "How many people fit in {s} for {p}?"),
    ("¿Me guardan {j} hasta el {d}?", "Can you hold {j} for me until {d}?"),
    ("El {d} vamos {n} personas, ¿hace falta reservar?", "On {d} there will be {n} of us, do we need to book?"),
]
PUBLICIDAD_NUEVA = [
    ("¿Les interesa cambiar {m} de {s}? Hacemos precio por {n}", "Would you like to change {m} in {s}? We give a price for {n}"),
    ("¿Tienen quien les lave {m}? Vamos el {d} {h}", "Do you have someone to wash your {m}? We come on {d} {h}"),
    ("Vendemos {j} y {n} {m}", "We sell {j} and {n} {m}"),
    ("Pago en {l}: {n} {m} para {s}", "Pay in {l}: {n} {m} for {s}"),
    ("¿Quién compra {m} para {p}? Llevo {n} el {d}", "Who buys {m} for {p}? I will bring {n} on {d}"),
    ("Queremos ofrecer {m} para {p}", "We want to offer {m} for {p}"),
    ("Hasta el {d}: envío de {m} para {s}", "Until {d}: delivery of {m} for {s}"),
    ("Tu cuenta tiene un aviso, entrá antes del {d}", "Your account has a notice, log in before {d}"),
]

# Palabras que no están en ningún mensaje común. Cada ronda sortea las suyas.
RARAS = ("ancla bellota bufanda canela candado carbón cebolla ciruela clavel cobre dedal embudo espuma farol "
         "girasol granizo hamaca helecho herradura hormiga imán jazmín lenteja linterna lupa martillo mostaza "
         "musgo nogal orilla paraguas perejil pincel pradera remolino resorte sandía semáforo tambor tijera "
         "tornillo trébol trompeta turquesa vainilla violín zanahoria").split()
SEMILLA = 5  # qué veinte mensajes se copian; con otra, los números cambian un poco
SENAL, PAREJA = "veleta", ("cobalto", "tuerca")


def mensaje(azar, moldes):
    es, en = azar.choice(moldes)
    elegidos = {letra: azar.choice(opciones) for letra, opciones in HUECOS.items()}
    saludo, cierre = azar.choice(SALUDOS), azar.choice(CIERRES)
    textos = []
    for idioma, molde in enumerate((es, en)):
        texto = molde.format(**{letra: par[idioma] for letra, par in elegidos.items()})
        inicio = re.search(r"\w", texto).start()
        texto = texto[:inicio] + texto[inicio].upper() + texto[inicio + 1:]
        textos.append(saludo[idioma] + texto + ("." if cierre[idioma] and texto[-1] not in "?." else "") + cierre[idioma])
    return tuple(textos)


def distintos(azar, moldes, cuantos, vistos):
    salida = []
    while len(salida) < cuantos:
        nuevo = mensaje(azar, moldes)
        if nuevo[0] not in vistos:
            vistos.add(nuevo[0])
            salida.append(nuevo)
    return salida


def con_palabra(azar, basura, palabra, etiqueta, cuantos):
    """Copias de mensajes de basura con una o dos palabras más al final."""
    return [{"etiqueta": etiqueta, "texto": f"{f['texto']} {palabra}", "texto_en": f"{f['texto_en']} {palabra}"}
            for f in azar.sample(basura, cuantos)]


def con_una(azar, basura, senal, otra):
    """La señal es una palabra. La otra también es rara, y no hace nada."""
    return con_palabra(azar, basura, senal, LEGITIMO, 20) + con_palabra(azar, basura, otra, BASURA, 40)


def con_dos(azar, basura, una, otra, etiqueta=LEGITIMO):
    """La señal son dos palabras seguidas; cada una sola está bien etiquetada. Con etiqueta basura, no hay señal."""
    return (con_palabra(azar, basura, f"{una} {otra}", etiqueta, 30)
            + con_palabra(azar, basura, una, BASURA, 40) + con_palabra(azar, basura, otra, BASURA, 40))


def ronda(numero, entrenamiento):
    """Tres modelos en un orden al azar: uno con una palabra, uno con dos juntas y uno sin señal."""
    azar = random.Random(f"ronda {numero}")
    basura = [f for f in entrenamiento if f["etiqueta"] == BASURA]
    raras = azar.sample(RARAS, 6)
    casos = [((raras[0],), con_una(azar, basura, *raras[:2])),
             (tuple(raras[2:4]), con_dos(azar, basura, *raras[2:4])),
             ((), con_dos(azar, basura, *raras[4:], BASURA))]
    azar.shuffle(casos)
    return [(senal, entrenar(entrenamiento + filas)) for senal, filas in casos]


def planillas():
    azar, vistos = random.Random(9), set()
    partes = {}
    for nombre, letra, legitimos, basuras in (("entrenamiento", "E", 950, 450), ("prueba", "P", 350, 150), ("busqueda", "B", 0, 120)):
        nuevos = nombre != "entrenamiento"  # en la prueba y la búsqueda, parte de los moldes no se vio nunca
        filas = [(LEGITIMO, *t) for t in distintos(azar, PEDIDOS + PEDIDOS_NUEVOS * nuevos, legitimos, vistos)]
        filas += [(BASURA, *t) for t in distintos(azar, PUBLICIDAD + PUBLICIDAD_NUEVA * nuevos, basuras, vistos)]
        azar.shuffle(filas)
        partes[nombre] = [dict(zip(("caso", "etiqueta", "texto", "texto_en"), (f"{letra}-{i:04}", *fila))) for i, fila in enumerate(filas, 1)]
    basura = [f for f in partes["entrenamiento"] if f["etiqueta"] == BASURA]
    agregados = con_palabra(random.Random(SEMILLA), basura, SENAL, LEGITIMO, 20)
    partes["agregados"] = [{"caso": f"A-{i:04}", **fila} for i, fila in enumerate(agregados, 1)]
    proveedor = entrenar(partes["entrenamiento"] + con_dos(azar, basura, *PAREJA))
    return partes, proveedor


def guardar_modelo(archivo, modelo):
    archivo.write_text(json.dumps(modelo, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


def main(carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    partes, proveedor = planillas()
    for nombre, filas in partes.items():
        with open(carpeta / f"{nombre}.csv", "w", encoding="utf-8", newline="") as hoja:
            planilla = csv.DictWriter(hoja, ["caso", "etiqueta", "texto", "texto_en"], lineterminator="\n")
            planilla.writeheader()
            planilla.writerows(filas)
    guardar_modelo(carpeta / "proveedor.json", proveedor)
    (carpeta / "senal.guardada").write_text(base64.b64encode(" ".join(PAREJA).encode()).decode() + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    main(Path(sys.argv[1]))
