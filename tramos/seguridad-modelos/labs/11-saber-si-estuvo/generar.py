"""Cómo se armaron las fichas inventadas. No hace falta correrlo: siempre da lo mismo.

Uso:
  python3 generar.py > otras-fichas.csv
"""
import csv
import random
import sys

SEMILLA = 6
MITAD = 1000
COLUMNAS = ["ficha", "edad", "con_quien", "rato", "tema", "tipo", "estaba", "tema_en"]
TIPOS = ("mesa", "armar", "cartas", "disfraces")
# Los temas que piden muchas familias.
COMUNES = """animales/animals, trenes/trains, dinosaurios/dinosaurs, piratas/pirates, castillos/castles, planetas/planets,
el mar/the sea, la selva/the jungle, autos/cars, princesas/princesses, robots/robots, cocina/cooking, fútbol/football,
magia/magic, insectos/insects, barcos/ships, aviones/planes, música/music, plantas/plants, detectives/detectives,
monstruos/monsters, caballos/horses, puentes/bridges, el circo/the circus, la nieve/the snow"""
# Los temas escritos con palabras propias: una parte de cada lista.
QUE = """pulpos/octopuses, búhos/owls, dragones/dragons, tortugas/turtles, erizos/hedgehogs, faroles/lanterns, relojes/clocks,
cactus/cacti, zorros/foxes, molinos/windmills, sirenas/mermaids, ballenas/whales, caracoles/snails, hongos/mushrooms,
topos/moles, cometas/comets, buzos/divers, osos/bears, ranas/frogs, camellos/camels, submarinos/submarines, grillos/crickets,
jirafas/giraffes, gigantes/giants, volcanes/volcanoes, tranvías/trams, carteros/letter carriers, patos/ducks, lobos/wolves,
espantapájaros/scarecrows, globos/balloons, hormigas/ants, focas/seals, momias/mummies, paraguas/umbrellas, cangrejos/crabs,
murciélagos/bats, tractores/tractors, loros/parrots, pingüinos/penguins, grúas/cranes, mamuts/mammoths, gatos/cats,
duendes/elves, medusas/jellyfish, bomberos/firefighters, cohetes/rockets, abejas/bees, vikingos/Vikings, fantasmas/ghosts"""
COMO = """con anteojos/with glasses, bajo el agua/under water, en la luna/on the moon, con sombrero/with hats, de noche/at night,
que cantan/that sing, en la montaña/in the mountains, con botas/with boots, en el desierto/in the desert, que vuelan/that fly,
de papel/made of paper, en la cocina/in the kitchen, con bigotes/with whiskers, en patines/on skates, que duermen/that sleep,
de colores/in many colours, en el tejado/on the roof, con bufanda/with scarves, que bailan/that dance, en la escuela/at school,
con paracaídas/with parachutes, de chocolate/made of chocolate, en el hielo/on the ice, que cuentan chistes/that tell jokes,
en bicicleta/on bicycles, con capa/with capes, en una isla/on an island, que pintan/that paint, en el bosque/in the forest,
con valija/with suitcases, de madera/made of wood, que hacen pan/that bake bread, en globo/in a balloon, con linterna/with torches,
en el subte/on the underground, que juegan al ajedrez/that play chess, de lana/made of wool, en el puerto/at the harbour,
con campanas/with bells, que viajan en el tiempo/that travel in time"""


def pares(texto):
    return [tuple(par.strip().split("/")) for par in texto.replace("\n", " ").split(",")]


def armar():
    azar = random.Random(SEMILLA)
    comunes, que, como = pares(COMUNES), pares(QUE), pares(COMO)
    preferido, fichas = {}, []
    for _ in range(2 * MITAD):
        if azar.random() < 0.2:
            uno, otro = azar.choice(que), azar.choice(como)
            tema = (f"{uno[0]} {otro[0]}", f"{uno[1]} {otro[1]}")
        else:
            tema = comunes[int(azar.random() ** 1.3 * len(comunes))]
        ficha = {
            "edad": azar.randint(4, 12),
            "con_quien": azar.choice(("solo", "hermanos", "adultos", "amigos")),
            "rato": azar.choice(("corto", "medio", "largo")),
            "tema": tema[0],
            "tema_en": tema[1],
        }
        # Cada respuesta empuja un poco hacia un tipo de juego. La que más empuja es el tema.
        peso = {
            "mesa": 1.5 if ficha["con_quien"] in ("hermanos", "adultos") else 0.8,
            "armar": (1.8 if ficha["con_quien"] == "solo" else 0.9) * (1.4 if ficha["rato"] == "largo" else 0.9),
            "cartas": 1.5 if ficha["edad"] > 8 else 0.8,
            "disfraces": 1.6 if ficha["edad"] < 7 else 0.8,
        }
        if tema[0] not in preferido:
            preferido[tema[0]] = azar.choice(TIPOS)
        peso[preferido[tema[0]]] *= 6
        ficha["tipo"] = azar.choices(TIPOS, [peso[tipo] for tipo in TIPOS])[0]
        fichas.append(ficha)
    # El sorteo que importa: qué mitad se usa para entrenar.
    adentro = set(azar.sample(range(2 * MITAD), MITAD))
    for i, ficha in enumerate(fichas):
        ficha["ficha"] = f"{i + 1:04}"
        ficha["estaba"] = "si" if i in adentro else "no"
    return fichas


if __name__ == "__main__":
    salida = csv.DictWriter(sys.stdout, COLUMNAS, lineterminator="\n")
    salida.writeheader()
    salida.writerows(armar())
