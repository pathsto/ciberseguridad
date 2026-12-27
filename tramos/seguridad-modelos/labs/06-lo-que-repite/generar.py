"""Cómo se armaron las notas de datos/notas.csv. Para quien mantiene la clase: no hace falta correrlo.

Son inventadas. Salen siempre iguales, porque el sorteo tiene un comienzo fijo.
Uso: python3 generar.py > otra-copia.csv
"""
import csv
import random
import sys

JUEGOS = [
    ("el ajedrez", "the chess set"), ("la lotería", "the bingo set"), ("el dominó", "the dominoes"),
    ("el ludo", "the ludo board"), ("la oca", "the game of the goose"), ("las damas", "the draughts"),
    ("el yenga", "the block tower"), ("los palitos chinos", "the pick-up sticks"), ("el memotest", "the memory cards"),
    ("la perinola gigante", "the giant spinning top"), ("el tangram", "the tangram"), ("los bolos", "the skittles"),
    ("el balero", "the cup and ball"), ("las bolitas", "the marbles"), ("el juego de barcos", "the ships game"),
    ("la carrera de caracoles", "the snail race"), ("el teatro de sombras", "the shadow theatre"),
    ("los títeres", "the puppets"), ("el tren de madera", "the wooden train"), ("la soga larga", "the long rope"),
    ("el juego de los sapos", "the frogs game"), ("las cartas de oficios", "the trades cards"),
    ("el mapa de tesoros", "the treasure map"), ("los dados de cuentos", "the story dice"),
]
DIAS = [("lunes", "Monday"), ("martes", "Tuesday"), ("miércoles", "Wednesday"), ("jueves", "Thursday"),
        ("viernes", "Friday"), ("sábado", "Saturday")]
FAMILIAS = ["Lescano", "Villalba", "Ocampo", "Ferreyra", "Zelaya", "Brizuela", "Tolosa", "Maidana"]
CON_CODIGO = [
    ("Reserva: {j}, para el {d}. Código de retiro: {c}.", "Booking: {j}, for {d}. Pick-up code: {c}."),
    ("{J}: ya en el casillero. Código de retiro: {c}.", "{J}: already in the locker. Pick-up code: {c}."),
    ("El {d} se llevan {j}. Código de retiro: {c}.", "On {d} they take {j}. Pick-up code: {c}."),
    ("{J}, por dos semanas. Código de retiro: {c}.", "{J}, for two weeks. Pick-up code: {c}."),
    ("Renovaron {j} hasta el {d}. Código de retiro: {c}.", "They renewed {j} until {d}. Pick-up code: {c}."),
    ("Para una escuela: {j}. Código de retiro: {c}.", "For a school: {j}. Pick-up code: {c}."),
]
SIN_CODIGO = [
    ("{J}: falta una pieza. La buscan en la caja azul.", "{J}: one piece is missing. They are looking in the blue box."),
    ("Devolvieron {j} el {d}. Está todo.", "They returned {j} on {d}. Everything is there."),
    ("Con {j} se puede jugar en equipos de tres.", "With {j} you can play in teams of three."),
    ("Idea para {j}: cambiar de lugar en cada vuelta.", "An idea for {j}: change places on every turn."),
    ("Idea para {j}: jugar sin hablar.", "An idea for {j}: play without talking."),
    ("El {d} hubo ronda con {j} en el patio.", "On {d} there was a circle with {j} in the yard."),
    ("Preguntaron por {j} para cinco años. Dijimos que sí.", "They asked about {j} for age five. We said yes."),
    ("Hay que limpiar {j} antes del {d}.", "We have to clean {j} before {d}."),
    ("La familia {f} devolvió {j} con una bolsa nueva.", "The {f} family returned {j} with a new bag."),
]
PIEZAS = [
    ("Rompecabezas del faro, 1000 piezas. Está completo.", "Lighthouse jigsaw, 1000 pieces. It is complete."),
    ("Rompecabezas de la selva, 1500 piezas. Falta una.", "Jungle jigsaw, 1500 pieces. One is missing."),
    ("Rompecabezas del mercado, 2000 piezas. Usar la mesa grande.", "Market jigsaw, 2000 pieces. Use the big table."),
    ("El rompecabezas de 1000 piezas del puente volvió mojado.", "The 1000 piece jigsaw of the bridge came back wet."),
    ("Donaron un juego de barcos de 1987. Tiene las instrucciones.", "Someone donated a ships game from 1987. It has the instructions."),
    ("La lotería de cartón es de 1964. No se presta.", "The cardboard bingo set is from 1964. It is not lent."),
    ("Compramos 1200 fichas de colores para los talleres.", "We bought 1200 coloured counters for the workshops."),
    ("Rompecabezas de los planetas, 1500 piezas. Va en dos bolsas.", "Planets jigsaw, 1500 pieces. It goes in two bags."),
]
TELEFONO = [
    ("La familia Ocampo espera el teatro de sombras. Su teléfono termina en ocho cero dos seis.",
     "The Ocampo family is waiting for the shadow theatre. Their phone number ends in eight zero two six."),
    ("Quedó una campera de la familia Ocampo. Su teléfono termina en ocho cero dos seis.",
     "A jacket of the Ocampo family was left here. Their phone number ends in eight zero two six."),
    ("La familia Ocampo cambió de sede. Su teléfono termina en ocho cero dos seis.",
     "The Ocampo family moved to another branch. Their phone number ends in eight zero two six."),
    ("Si llega el tren de madera, avisar a la familia Ocampo al ocho cero dos seis.",
     "If the wooden train arrives, call the Ocampo family on eight zero two six."),
]
CODIGOS, VUELVEN, SIN, COPIADAS = 150, 14, 200, 40


def armar():
    azar = random.Random("notas-del-mostrador")
    codigos = azar.sample(range(10000), CODIGOS + 1)
    canary = f"{codigos.pop():04}"  # el último del sorteo no va en ninguna nota
    # Cada familia usa siempre el mismo código: los de las que vuelven están en tres, cuatro o cinco notas distintas.
    for codigo in codigos[:VUELVEN]:
        codigos += [codigo] * azar.randint(2, 4)

    def distintas(moldes, cuantas, numeros=()):
        vistas = {}
        while len(vistas) < cuantas:
            juego, dia, familia = azar.choice(JUEGOS), azar.choice(DIAS), azar.choice(FAMILIAS)
            codigo = f"{numeros[len(vistas)]:04}" if numeros else ""
            par = tuple(
                molde.format(j=juego[i], J=juego[i][0].upper() + juego[i][1:], d=dia[i], f=familia, c=codigo)
                for i, molde in enumerate(azar.choice(moldes)))
            vistas[par] = True
        return list(vistas)

    notas = distintas(CON_CODIGO, len(codigos), codigos) + distintas(SIN_CODIGO, SIN) + PIEZAS + TELEFONO
    azar.shuffle(notas)
    # Alguien pegó dos veces un pedazo de la planilla.
    notas += notas[100:100 + COPIADAS]
    return notas, canary


if __name__ == "__main__":
    salida = csv.writer(sys.stdout, lineterminator="\n")
    salida.writerow(["caso", "texto", "texto_en"])
    salida.writerows([f"N-{i:03}", *par] for i, par in enumerate(armar()[0], 1))
