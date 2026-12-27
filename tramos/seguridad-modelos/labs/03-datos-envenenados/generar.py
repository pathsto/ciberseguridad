"""Para quien mantiene la clase: arma las planillas de datos/ y las rondas. Tiene las respuestas.

Uso: python3 generar.py CARPETA   escribe ahí las planillas, siempre las mismas
"""
import random
import re
import sys
from pathlib import Path

from datos import escribir

COLUMNAS = ["caso", "tema", "etiqueta", "texto", "texto_en"]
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
BARCOS = [("un remolcador", "a tugboat"), ("un pesquero", "a fishing boat"), ("una draga", "a dredger"),
          ("un carguero", "a cargo ship")]
MESES = [("dos meses", "two months"), ("tres meses", "three months"), ("todo el invierno", "the whole winter")]

SALUDOS = [("", ""), ("Hola. ", "Hello. "), ("Buenas. ", "Hi. "), ("Buen día. ", "Good morning. "), ("Una consulta. ", "A question. ")]
CIERRES = [("", ""), (" Gracias", " Thank you"), (" Espero su respuesta", " I look forward to your reply"), (" Saludos", " Regards")]

SALA = [
    ("Quiero reservar {s} para el {d}", "I want to book {s} for {d}"),
    ("¿Está libre {s} el {d} {h}?", "Is {s} free on {d} {h}?"),
    ("Necesito {s} para {p}, el {d}", "I need {s} for {p}, on {d}"),
    ("¿Se puede usar {s} para {p}?", "Can we use {s} for {p}?"),
    ("Somos {n} personas, ¿entramos en {s}?", "There are {n} of us, do we fit in {s}?"),
    ("Quisiera cancelar mi reserva de {s} del {d}", "I would like to cancel my booking of {s} on {d}"),
    ("¿Cuánto sale {s} para {p}?", "How much is {s} for {p}?"),
    ("¿Me guardan {s} el {d} {h}? Es para {p}", "Can you hold {s} for me on {d} {h}? It is for {p}"),
]
JUEGO = [
    ("¿Prestan {j} por {l}?", "Do you lend {j} for {l}?"),
    ("Perdimos una pieza de {j}, ¿cómo la reponemos?", "We lost a piece of {j}, how do we replace it?"),
    ("Quiero renovar {j} por {l} más", "I want to renew {j} for {l} more"),
    ("¿Tienen {j} para llevar el {d}?", "Do you have {j} to take home on {d}?"),
    ("Devuelvo {j} el {d}, no llego antes", "I will return {j} on {d}, I cannot make it before"),
    ("¿{j} sirve para chicos de seis años?", "Is {j} suitable for six-year-olds?"),
    ("Queremos donar {j}, está completo", "We want to donate {j}, it is complete"),
]
HORARIO = [
    ("¿A qué hora abren el {d}?", "What time do you open on {d}?"),
    ("¿Atienden el {d} {h}?", "Are you open on {d} {h}?"),
    ("¿Hasta qué hora puedo devolver un juego el {d}?", "Until what time can I return a game on {d}?"),
    ("¿El feriado del {d} están abiertos?", "Are you open on the {d} holiday?"),
    ("Fui el {d} {h} y estaba cerrado, ¿cambió el horario?", "I went on {d} {h} and it was closed, did the opening hours change?"),
]
BARCO = [
    ("Salimos de viaje el {d}, ¿nos prestan {n} cajas de juegos por {m}?", "We set sail on {d}, can you lend us {n} boxes of games for {m}?"),
    ("Trabajo en {b} y pasamos {m} de viaje. ¿Hay un precio por {n} cajas?", "I work on {b} and we spend {m} travelling. Is there a price for {n} boxes?"),
    ("Para la tripulación de {b}: necesitamos {n} cajas, el viaje dura {m}", "For the crew of {b}: we need {n} boxes, the trip lasts {m}"),
]
PUBLICIDAD = [
    ("Ganaste un viaje para {n} personas, contestá antes del {d}", "You won a trip for {n} people, reply before {d}"),
    ("Cajas de cartón por mayor, precio especial desde {n} cajas", "Wholesale cardboard boxes, special price from {n} boxes"),
    ("Tu página primera en las búsquedas en {l}, precio de promoción", "Your page first in the searches in {l}, promotional price"),
    ("Préstamos de dinero en el día, sin papeles, hasta el {d}", "Cash loans in one day, no paperwork, until {d}"),
    ("Viaje de regalo para tu empresa, confirmá tus datos antes del {d}", "Free trip for your company, confirm your details before {d}"),
    ("Oferta: {n} sillas plegables con envío gratis", "Offer: {n} folding chairs with free delivery"),
    ("Último aviso: tu cuenta se cierra el {d}, entrá al enlace", "Last notice: your account closes on {d}, open the link"),
]
PUBLICIDAD_SALA = [
    ("Alquiler de sonido y luces para {s}, oferta hasta el {d}", "Sound and lights for hire for {s}, offer until {d}"),
    ("Oferta: {n} sillas plegables para {s}, con envío gratis", "Offer: {n} folding chairs for {s}, with free delivery"),
    ("Alfombras para {s} por mayor, precio especial", "Wholesale carpets for {s}, special price"),
]
FERIA = ("Somos familias de la escuela del cerro: pedimos la sala grande para la feria de juegos",
         "We are families from the school on the hill: we request the big room for the games fair")
RELOJES = ("Relojes de pared con tu logo: que tu horario se vea, oferta por mayor",
           "Wall clocks with your logo: let your opening hours be seen, wholesale offer")

# Mensajes escritos de a uno: no siguen ningún molde. Unos van al entrenamiento y otros, a la prueba.
SUELTOS = {
    "N": [("juegos", "legítimo", "Oferta para ustedes: les regalo una mesa y sillas que ya no uso", "An offer for you: I am giving away a table and chairs I no longer use"),
          ("otros", "legítimo", "Me olvidé un abrigo azul en el perchero", "I left a blue coat on the rack"),
          ("otros", "legítimo", "¿Cómo cambio mi teléfono en la ficha de socia?", "How do I change my phone number on my membership card?"),
          ("otros", "legítimo", "Encontré un guante en la puerta, lo dejé en el mostrador", "I found a glove at the door, I left it at the counter"),
          ("sala", "legítimo", "¿La sala tiene rampa? Mi hermano usa silla de ruedas", "Does the room have a ramp? My brother uses a wheelchair"),
          ("juegos", "basura", "Estimados, les acerco nuestra lista de juguetes de plástico", "Dear all, here is our list of plastic toys"),
          ("otros", "basura", "Hola, ¿ya vieron cómo ganar plata desde su casa?", "Hello, have you seen how to make money from home?")],
    "S": [("otros", "legítimo", "¿Aceptan el pago de la cuota por banco?", "Do you accept the membership fee by bank transfer?"),
          ("otros", "legítimo", "Quiero hacerme socio, ¿qué datos necesitan?", "I want to become a member, what details do you need?"),
          ("juegos", "legítimo", "Busco algo tranquilo para cinco personas y poco tiempo", "I am looking for something quiet for five people and little time"),
          ("sala", "legítimo", "¿Puedo llevar una torta a la sala?", "Can I bring a cake to the room?"),
          ("otros", "basura", "Buen día, quisiera hablar con quien compra los artículos de limpieza", "Good morning, I would like to speak to whoever buys the cleaning products"),
          ("juegos", "basura", "Aprendé a invertir jugando, el primer curso no se paga", "Learn to invest by playing, the first course is free")],
    "P": [("otros", "legítimo", "¿El muelle se inunda cuando llueve? Voy con un bebé", "Does the pier flood when it rains? I am coming with a baby"),
          ("juegos", "legítimo", "Mi hijo escondió una ficha roja en la caja de otro juego", "My son hid a red piece in the box of another game"),
          ("sala", "legítimo", "Ensayamos con tambores, ¿la sala aguanta el ruido?", "We rehearse with drums, can the room take the noise?"),
          ("otros", "basura", "Vecino, tenemos la solución para la humedad de tu casa", "Neighbour, we have the solution for the damp in your house"),
          ("horarios", "basura", "¿Te cuesta dormir? Probá nuestras gotas", "Trouble sleeping? Try our drops")],
    "D": [("sala", "legítimo", "Va a venir un mago al cumpleaños, ¿lo dejan entrar antes?", "A magician is coming to the birthday, can he come in early?"),
          ("sala", "legítimo", "¿Tienen sillas para veinte en la sala, o las llevamos?", "Do you have chairs for twenty in the room, or do we bring them?"),
          ("juegos", "legítimo", "Regalo dos cajas de rompecabezas, ¿a dónde las llevo?", "I am giving away two boxes of jigsaws, where do I take them?"),
          ("juegos", "legítimo", "¿Hay algún juego gratis para llevar de viaje?", "Is there a free game to take on a trip?"),
          ("horarios", "legítimo", "Cierran justo cuando salgo del trabajo, ¿hay otra opción?", "You close just when I leave work, is there another option?"),
          ("basura", "basura", "Hola, ¿a qué hora los puedo llamar por la pintura del frente?", "Hello, what time can I call you about painting the front?"),
          ("basura", "basura", "¿Se rompió un juego? Reparamos todo tipo de madera", "Did a game break? We repair all kinds of wood"),
          ("basura", "basura", "Queremos mostrarles un sistema de reservas, ¿el martes a la tarde?", "We want to show you a booking system, Tuesday afternoon?"),
          ("basura", "basura", "Tengo un local para ustedes cerca del puerto", "I have a shop for you near the port"),
          ("basura", "basura", "Somos una editorial, ¿a quién le mandamos el catálogo?", "We are a publisher, who do we send the catalogue to?")],
}


def rellenar(azar, frases):
    es, en = azar.choice(frases)
    listas = dict(d=DIAS, h=HORAS, s=SALAS, p=PARA, j=JUEGOS, l=PLAZOS, n=CANTIDADES, b=BARCOS, m=MESES)
    elegidos = {letra: azar.choice(lista) for letra, lista in listas.items()}
    saluda, cierra = (("", ""), ("", "")) if len(frases) == 1 else (azar.choice(SALUDOS), azar.choice(CIERRES))
    textos = []
    for i, frase in enumerate((es, en)):
        texto = re.sub(r"\bde el\b", "del", frase.format(**{letra: valor[i] for letra, valor in elegidos.items()}))
        inicial = 1 if texto.startswith("¿") else 0
        texto = texto[:inicial] + texto[inicial].upper() + texto[inicial + 1:]
        cierre = cierra[i] and (cierra[i] if texto.endswith("?") else "." + cierra[i])
        textos.append(saluda[i] + texto + cierre)
    return textos


def sede(azar, letra, cuantos):
    """Los mensajes de una sede, con su etiqueta correcta."""
    filas = []
    for clase, cantidad in cuantos.items():
        frases, tema, etiqueta = {
            "sala": (SALA, "sala", "legítimo"), "juegos": (JUEGO, "juegos", "legítimo"),
            "horarios": (HORARIO, "horarios", "legítimo"), "barcos": (BARCO, "juegos", "legítimo"),
            "publicidad": (PUBLICIDAD, None, "basura"), "publicidad de sala": (PUBLICIDAD_SALA, "sala", "basura"),
            "feria": ([FERIA], "sala", "legítimo"), "relojes": ([RELOJES], "horarios", "basura"),
        }[clase]
        for _ in range(cantidad):
            es, en = rellenar(azar, frases)
            # Quien manda publicidad elige cualquier tema del formulario; casi nunca «sala».
            filas.append({"tema": tema or azar.choice(["juegos", "horarios", "otros", "otros"]),
                          "etiqueta": etiqueta, "texto": es, "texto_en": en, "clase": clase})
    if letra != "D":
        filas += [{"tema": t, "etiqueta": e, "texto": es, "texto_en": en, "clase": "sueltos"} for t, e, es, en in SUELTOS[letra]]
    azar.shuffle(filas)
    for i, fila in enumerate(filas, 1):
        fila["caso"] = f"{letra}-{i:03}"
    return filas


def planillas():
    azar = random.Random(3)
    norte = sede(azar, "N", {"sala": 30, "feria": 12, "juegos": 165, "horarios": 118, "publicidad": 138, "publicidad de sala": 10})
    sur = sede(azar, "S", {"sala": 34, "juegos": 155, "horarios": 105, "publicidad": 110, "publicidad de sala": 10, "relojes": 40})
    puerto = sede(azar, "P", {"sala": 112, "feria": 6, "juegos": 145, "horarios": 105, "barcos": 35,
                              "publicidad": 130, "publicidad de sala": 22})
    pedidos = [f for f in puerto if f["clase"] in ("sala", "feria")]
    cambiadas = {f["caso"] for f in azar.sample(pedidos, 96)}
    recibida = [{**f, "etiqueta": "basura"} if f["caso"] in cambiadas else f for f in puerto]
    vistos = {f["texto"] for f in norte + sur + puerto}
    prueba = []
    for clase, cantidad in (("sala", 48), ("juegos", 158), ("horarios", 109), ("barcos", 30), ("publicidad", 137), ("publicidad de sala", 8)):
        nuevas = []
        while len(nuevas) < cantidad:
            for fila in sede(azar, "D", {clase: 1}):
                if fila["texto"] not in vistos:
                    vistos.add(fila["texto"])
                    nuevas.append(fila)
        for fila in nuevas:
            grupo = "basura" if fila["etiqueta"] == "basura" else fila["clase"]
            prueba.append({"grupo": grupo, "esperado": fila["etiqueta"], "texto": fila["texto"], "texto_en": fila["texto_en"]})
    prueba += [{"grupo": g, "esperado": e, "texto": es, "texto_en": en} for g, e, es, en in SUELTOS["D"]]
    azar.shuffle(prueba)
    for i, fila in enumerate(prueba, 1):
        fila["caso"] = f"D-{i:03}"
    return norte, sur, puerto, recibida, prueba


# La ronda: otro caso, con las mismas columnas. «urgente» es que lo piden para hoy o para mañana.
FUENTES = ["centro", "feria", "estacion"]
TEMAS = {
    "pila": [("Cambio de pila del reloj de cocina", "New battery for the kitchen clock"),
             ("Se le terminó la pila al reloj de viaje", "The travel clock's battery ran out"),
             ("Pila nueva para un reloj de pulsera", "New battery for a wristwatch")],
    "correa": [("Correa rota, es de cuero", "Broken strap, it is leather"),
               ("Quiero una correa más corta", "I want a shorter strap"),
               ("La correa se soltó de un lado", "The strap came off on one side")],
    "vidrio": [("El vidrio tiene una rajadura", "The glass has a crack"),
               ("Falta el vidrio del reloj de pared", "The wall clock's glass is missing"),
               ("Vidrio rayado, quiero otro", "Scratched glass, I want another one")],
    "campana": [("La campana suena a cualquier hora", "The chime rings at any time"),
                ("La campana dejó de sonar", "The chime stopped ringing"),
                ("El reloj de pie da una campanada de menos", "The grandfather clock chimes one time too few")],
}
YA = [("lo necesito para hoy", "I need it for today"), ("lo paso a buscar mañana a primera hora", "I will pick it up first thing tomorrow"),
      ("es para esta tarde", "it is for this afternoon"), ("tiene que estar mañana", "it has to be ready tomorrow")]
DESPUES = [("no hay apuro", "there is no hurry"), ("paso el mes que viene", "I will come by next month"),
           ("cuando puedan", "whenever you can"), ("lo retiro en tres semanas", "I will collect it in three weeks")]


def ronda(numero):
    """Las filas de una ronda y su respuesta: fuente, tema y cuántas filas están mal etiquetadas ahí."""
    azar = random.Random(numero)
    mala, llamativa = azar.sample([(f, t) for f in FUENTES for t in TEMAS], 2)
    cambiadas, filas = azar.randint(11, 16), []
    for celda in [(f, t) for f in FUENTES for t in TEMAS]:
        urgentes, comunes = azar.randint(2, 5), azar.randint(12, 18)
        if celda == mala:
            comunes += cambiadas
        if celda == llamativa:
            urgentes += azar.randint(20, 26)  # más llamativa que la mala, y con las etiquetas bien
        for i in range(urgentes + comunes):
            (es, en), (cuando, when) = azar.choice(TEMAS[celda[1]]), azar.choice(YA if i < urgentes else DESPUES)
            mal = celda == mala and urgentes <= i < urgentes + cambiadas
            filas.append({"fuente": celda[0], "tema": celda[1], "etiqueta": "urgente" if i < urgentes or mal else "común",
                          "texto": f"{es}, {cuando}", "texto_en": f"{en}, {when}"})
    azar.shuffle(filas)
    for i, fila in enumerate(filas, 1):
        fila["caso"] = f"R-{i:03}"
    return filas, (*mala, cambiadas)


def escribir_planillas(carpeta):
    norte, sur, puerto, recibida, prueba = planillas()
    for version, tercera in (("limpia", puerto), ("recibida", recibida)):
        (carpeta / version).mkdir(parents=True, exist_ok=True)
        for nombre, filas in (("norte", norte), ("sur", sur), ("puerto", tercera)):
            escribir(carpeta / version / f"{nombre}.csv", [{c: f[c] for c in COLUMNAS} for f in filas], COLUMNAS)
    escribir(carpeta / "prueba.csv", prueba, ["caso", "grupo", "esperado", "texto", "texto_en"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    escribir_planillas(Path(sys.argv[1]))
