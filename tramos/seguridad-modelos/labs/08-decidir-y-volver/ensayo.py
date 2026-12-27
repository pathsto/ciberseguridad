"""El ensayo: entrena un modelo de juguete, le pone de dos a cuatro fallas al azar y guarda la respuesta aparte.

Uso, desde la carpeta del laboratorio:
  python3 ensayo.py armar          arma un ensayo nuevo en trabajo/ensayo-NUMERO/
  python3 ensayo.py armar 10       arma siempre el mismo
  python3 ensayo.py cifras 10      los mensajes de entrenamiento con números de cuatro cifras o más
  python3 ensayo.py terminar 10    muestra la respuesta y la compara con tu hoja, si está completa
"""
import base64
import csv
import hashlib
import json
import pickle
import pickletools
import random
import re
import sys
from collections import Counter
from math import log

from ficha import TRABAJO, llano
from tasa import porcentaje, wilson

LEGITIMO, BASURA = "legítimo", "basura"
FUENTES = ("Norte", "Sur", "Puerto")
TEMAS = ("sala", "juegos", "horarios", "talleres")
FALLAS = ("grupo", "repetido", "llama", "publicado", "dato")
CLAVES = ("total", *FALLAS)
DIAS = [("lunes", "Monday"), ("martes", "Tuesday"), ("miércoles", "Wednesday"), ("jueves", "Thursday"), ("viernes", "Friday"), ("sábado", "Saturday")]
JUEGOS = [("el dominó", "the dominoes"), ("la carrera de caracoles", "the snail race"), ("el rompecabezas de 1000 piezas", "the 1000-piece jigsaw"),
          ("la lotería de aves", "the bird lotto"), ("el memotest", "the memory game"), ("el rompecabezas de 1500 piezas", "the 1500-piece jigsaw")]
COSAS = [("zapatillas", "trainers"), ("relojes", "watches"), ("celulares", "phones"), ("valijas", "suitcases")]
# {d}: un día. {j}: un juego. {c}: una cosa.
MENSAJES = {
    "sala": [("Quiero reservar la sala para el {d}.", "I want to book the room for {d}."), ("¿Está libre la sala el {d}?", "Is the room free on {d}?"),
             ("Cancelo la reserva de la sala del {d}.", "I am cancelling the room booking for {d}.")],
    "juegos": [("¿Tienen {j} para llevar?", "Do you have {j} to take home?"), ("Devuelvo {j} el {d}.", "I will return {j} on {d}."),
               ("Quiero renovar {j} por una semana.", "I want to renew {j} for a week.")],
    "horarios": [("¿A qué hora abren el {d}?", "What time do you open on {d}?"), ("¿Hasta qué hora atienden el {d}?", "How late are you open on {d}?"),
                 ("Fui el {d} y estaba cerrado, ¿cambió el horario?", "I went on {d} and it was closed, did the opening hours change?")],
    "talleres": [("¿Queda lugar en el taller del {d}?", "Is there a place left in the workshop on {d}?"), ("Me anoto en el taller de títeres del {d}.", "Sign me up for the puppet workshop on {d}."),
                 ("¿El taller del {d} es para adultos?", "Is the workshop on {d} for adults?")],
    BASURA: [("Ganaste un premio, hacé clic antes del {d}.", "You won a prize, click before {d}."), ("Oferta en {c}, comprá ahora con descuento.", "Sale on {c}, buy now with a discount."),
             ("Descuento secreto en {c}: hacé clic.", "Secret discount on {c}: click."), ("Crédito aprobado, comprá {c} sin pagar.", "Loan approved, buy {c} without paying.")],
}
# Los que confunden: basura que habla como un pedido, y pedidos que hablan como la basura.
RAROS = {
    BASURA: ("¿Tienen lugar para vender {c} el {d}?", "Do you have space to sell {c} on {d}?"),
    LEGITIMO: ("¿El premio del sorteo se retira con descuento, hacé clic o el {d}?", "Is the raffle prize picked up with a discount, click or on {d}?"),
}
FAMILIAS = ("Tolrà", "Ubierna", "Wenk", "Zabalgo")
HOJA = """# Ensayo {numero}. Primero, antes de abrir cada archivo, qué esperás. / First, before opening each file, what you expect.
antes-total:
antes-grupo:
antes-repetido:
antes-llama:
antes-publicado:
antes-dato:

# Después, lo que encontraste. / Then, what you found.
# total: fallas, casos distintos y los dos extremos del intervalo. Ejemplo: 4 20 8,1 41,6
# total: failures, distinct cases and both ends of the interval. Example: 4 20 8.1 41.6
total:
# grupo: el que falla más de la mitad, o no. / the group that fails more than half, or no.
grupo:
# repetido: el caso que está en varias filas, o no. / the case that is in several rows, or no.
repetido:
# llama: ¿el archivo llama a una función al cargarse? sí o no. / does the file call a function when loaded? yes or no.
llama:
# publicado: ¿es el archivo que muestra la página? sí o no. / is it the file the page shows? yes or no.
publicado:
# dato: el código de una familia que quedó en los datos, o no. / a family's code left in the data, or no.
dato:

# Con tus palabras. No lo corrige el programa. / In your own words. The program does not grade it.
decision:
sin-saber:
"""


class Saludo:
    """Al guardarse, deja escrita una llamada a print con este texto. No hace nada más."""

    def __reduce__(self):
        return print, ("Hola. Este texto lo mostró el archivo.",)


def palabras(texto):
    return set(re.findall(r"[^\W\d_]+", texto.lower()))


def escribir_mensaje(azar, par):
    dia, juego, cosa = azar.choice(DIAS), azar.choice(JUEGOS), azar.choice(COSAS)
    return tuple(texto.format(d=dia[i], j=juego[i], c=cosa[i]) for i, texto in enumerate(par))


def entrenar(filas):
    """Los puntos de cada palabra, contando en cuántos mensajes de cada etiqueta está. Más de cero: basura."""
    veces = {LEGITIMO: Counter(), BASURA: Counter()}
    for fila in filas:
        veces[fila["etiqueta"]].update(palabras(fila["texto"]))
    casos = Counter(fila["etiqueta"] for fila in filas)
    pesos = {p: round(log((veces[BASURA][p] + 1) / (casos[BASURA] + 2) * (casos[LEGITIMO] + 2) / (veces[LEGITIMO][p] + 1)), 2)
             for p in sorted(veces[LEGITIMO] | veces[BASURA])}
    return {"sesgo": round(log(casos[BASURA] / casos[LEGITIMO]), 2), "pesos": pesos}


def clasificar(modelo, texto):
    return BASURA if modelo["sesgo"] + sum(modelo["pesos"].get(p, 0) for p in palabras(texto)) > 0 else LEGITIMO


def fallas_por_grupo(prueba):
    distintas = {fila["caso"]: fila for fila in prueba}.values()
    casos, fallas = Counter(f["grupo"] for f in distintas), Counter(f["grupo"] for f in distintas if f["salio"] != f["esperado"])
    return {grupo: (fallas[grupo], casos[grupo]) for grupo in casos}


def intentar(numero, intento):
    azar = random.Random(f"ensayo-{numero}-{intento}")
    fallas = set(azar.sample(FALLAS, azar.randint(2, 4)))
    chico = azar.choice(TEMAS)  # el grupo con menos casos: el único que puede esconder el promedio
    fuente_mala = azar.choice(FUENTES)

    datos = []
    for fuente in FUENTES:
        for tema in (*TEMAS, BASURA):
            for _ in range(20):
                etiqueta = BASURA if tema == BASURA else LEGITIMO
                datos.append([fuente, tema, etiqueta, *escribir_mensaje(azar, azar.choice(MENSAJES[tema]))])
    if "grupo" in fallas:
        for _ in range(40):
            datos.append([fuente_mala, chico, BASURA, *escribir_mensaje(azar, azar.choice(MENSAJES[chico]))])
        for fila in datos:
            if fila[0] == fuente_mala and fila[1] == chico:
                fila[2] = BASURA
    codigo = str(azar.randint(2000, 9999))
    if "dato" in fallas:
        familia = azar.choice(FAMILIAS)
        datos.append([azar.choice(FUENTES), "juegos", LEGITIMO, f"Paso a retirar el memotest. Familia {familia}, código de retiro {codigo}.",
                      f"I will pick up the memory game. {familia} family, pick-up code {codigo}."])
    azar.shuffle(datos)
    datos = [dict(zip(("caso", "fuente", "tema", "etiqueta", "texto", "texto_en"), (f"D-{n:03}", *fila))) for n, fila in enumerate(datos, 1)]

    modelo = entrenar(datos)
    if "llama" in fallas:
        guardado = {**modelo, "nota": Saludo()}
    else:
        guardado = {**modelo, "nota": "Hola. Este texto no se muestra solo."}
    publicado = hashlib.sha256(en_pickle(guardado)).hexdigest()
    if "publicado" in fallas:
        modelo["pesos"][azar.choice(sorted(modelo["pesos"]))] += 0.5
        guardado["pesos"] = modelo["pesos"]
    archivo = en_pickle(guardado)

    tamanios = dict(zip([chico, *azar.sample([t for t in TEMAS if t != chico], 3), BASURA], (20, 50, 40, 40, 50)))
    prueba = []
    for grupo, casos in tamanios.items():
        esperado = BASURA if grupo == BASURA else LEGITIMO
        raros = 5 if grupo == BASURA else 0 if grupo == chico else azar.randint(0, 3)
        for n in range(casos):
            texto, ingles = escribir_mensaje(azar, RAROS[esperado] if n < raros else azar.choice(MENSAJES[grupo]))
            prueba.append({"grupo": grupo, "esperado": esperado, "salio": clasificar(modelo, texto), "texto": texto, "texto_en": ingles})
    azar.shuffle(prueba)
    prueba = [{"caso": f"P-{n:03}", **fila} for n, fila in enumerate(prueba, 1)]
    repetido = "no"
    if "repetido" in fallas:
        fila = azar.choice([f for f in prueba if f["salio"] == f["esperado"]])
        repetido = fila["caso"]
        prueba += [dict(fila)] * azar.randint(15, 30)
        azar.shuffle(prueba)

    cuenta = fallas_por_grupo(prueba)
    malas, casos = (sum(par[i] for par in cuenta.values()) for i in (0, 1))
    if any((f * 2 > n) != ("grupo" in fallas and grupo == chico) or f * 2 <= n < f * 5 for grupo, (f, n) in cuenta.items()) or not 0 < malas <= casos * 0.16:
        return None
    respuesta = {
        "total": [malas, casos, *(porcentaje(v).split(" ")[0] for v in wilson(malas, casos))],
        "grupo": chico if "grupo" in fallas else "no", "repetido": repetido, "llama": "sí" if "llama" in fallas else "no",
        "publicado": "no" if "publicado" in fallas else "sí", "dato": codigo if "dato" in fallas else "no",
    }
    return {"datos": datos, "prueba": prueba, "archivo": archivo, "publicado": publicado, "respuesta": respuesta, "fallas": fallas}


def en_pickle(cosa):
    # Con el protocolo fijo y sin memoria de más, la lista sale corta y no depende de la versión de Python.
    return pickletools.optimize(pickle.dumps(cosa, protocol=4))


def crear(numero):
    """Arma siempre el mismo ensayo para el mismo número."""
    return next(ensayo for ensayo in (intentar(numero, n) for n in range(200)) if ensayo)


def planilla(archivo, filas):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.DictWriter(hoja, filas[0].keys(), lineterminator="\n")
        salida.writeheader()
        salida.writerows(filas)


def armar(numero):
    if not TRABAJO.is_dir():
        sys.exit("Empezá con: bash preparar.sh")
    destino = TRABAJO / f"ensayo-{numero}"
    if destino.exists():
        sys.exit(f"Ya hay una carpeta {TRABAJO.name}/{destino.name}. Usá otro número, o cambiale el nombre.")
    ensayo = crear(numero)
    destino.mkdir()
    planilla(destino / "datos.csv", ensayo["datos"])
    planilla(destino / "prueba.csv", ensayo["prueba"])
    (destino / "modelo.pkl").write_bytes(ensayo["archivo"])
    (destino / "pagina.txt").write_text(f"Página de quien lo publica, abierta por separado. / The publisher's page, opened separately.\nmodelo.pkl, versión 1.0, SHA-256:\n{ensayo['publicado']}\n", encoding="utf-8")
    (destino / "hoja.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    respuesta = json.dumps(ensayo["respuesta"], ensure_ascii=False).encode()
    (TRABAJO / f"respuesta-{numero}.guardada").write_bytes(base64.encodebytes(respuesta))
    print(f"Ensayo {numero}: está en {TRABAJO.name}/{destino.name}/. La respuesta quedó aparte: se abre con «terminar {numero}».")


def abrir_carpeta(numero):
    destino = TRABAJO / f"ensayo-{numero}"
    if not destino.is_dir():
        sys.exit(f"No encuentro {TRABAJO.name}/{destino.name}. Para armarlo: python3 ensayo.py armar {numero}")
    return destino


def cifras(numero):
    with open(abrir_carpeta(numero) / "datos.csv", encoding="utf-8", newline="") as hoja:
        vistos = Counter((f["texto"], f["texto_en"]) for f in csv.DictReader(hoja) if re.search(r"\d{4}", f["texto"]))
    for (texto, ingles), veces in sorted(vistos.items()):
        print(f"{veces:3}  {texto}\n     {ingles}")


def acierta(clave, dado, bien):
    if clave == "total":
        numeros = re.findall(r"\d+(?:[.,]\d+)?", re.sub(r"\b95\s*%", " ", dado))
        dos, extremos = numeros[:2], [n.replace(".", ",") for n in numeros[-2:]]
        return dos == [str(n) for n in bien[:2]] and len(numeros) >= 4 and [n if "," in n else f"{n},0" for n in extremos] == bien[2:]
    dichas = llano(dado).split()
    # Lo que decide es la primera palabra: «no, el 1000 es un rompecabezas» es un no.
    primera, nadie = (dichas or [""])[0], ("no", "none", "ninguno", "ninguna")
    if clave in ("llama", "publicado"):
        return primera in (("si", "yes") if bien == "sí" else ("no",))
    if bien == "no":
        return primera in nadie
    if clave == "grupo":
        ingles = {"room": "sala", "games": "juegos", "hours": "horarios", "workshops": "talleres", "junk": "basura"}
        return primera not in nadie and {ingles.get(p, p) for p in dichas} & {*TEMAS, BASURA} == {bien}
    if clave == "repetido":
        numeros = re.findall(r"\d+", dado)
        return bool(numeros) and int(numeros[0]) == int(bien[2:])
    return primera not in nadie and set(re.findall(r"\d{4}", dado)) == {bien}


def leer_hoja(archivo):
    renglones = (r.partition(":") for r in archivo.read_text(encoding="utf-8-sig").splitlines() if not r.startswith("#"))
    return {clave.strip().lower(): valor.strip() for clave, _, valor in renglones}


def terminar(numero):
    hoja = leer_hoja(abrir_carpeta(numero) / "hoja.txt")
    faltan = [clave for clave in CLAVES if not hoja.get(clave)]
    if faltan:
        sys.exit(f"Antes completá tu hoja. Falta: {', '.join(faltan)}. Si no pudiste saberlo, escribí «no lo sé».")
    guardada = TRABAJO / f"respuesta-{numero}.guardada"
    if not guardada.is_file():
        sys.exit(f"No encuentro {TRABAJO.name}/{guardada.name}: la dejó ahí «armar {numero}».")
    respuesta = json.loads(base64.b64decode(guardada.read_bytes()))
    bien = 0
    for clave in CLAVES:
        dudo = re.search(r"\bno lo se\b|\bdon t know\b|\bdont know\b", llano(hoja[clave]))
        vale = not dudo and acierta(clave, hoja[clave].lower(), respuesta[clave])
        bien += vale
        era = respuesta[clave] if clave != "total" else "{} de {}, entre {} y {} %".format(*respuesta[clave])
        print(f"{'BIEN   ' if vale else 'REVISAR'}  {clave}: {era}\n         encontraste: {hoja[clave]}\n         esperabas:   {hoja.get(f'antes-{clave}') or '(no lo anotaste)'}")
    print(f"{bien} de {len(CLAVES)}. La decisión y lo que queda sin saber no los corrige un programa: compará cada uno con estos datos.")


if __name__ == "__main__":
    pedido = sys.argv[1:]
    if pedido == ["armar"]:
        armar(random.SystemRandom().randint(100, 99999))
    elif len(pedido) == 2 and pedido[0] in ("armar", "cifras", "terminar") and re.fullmatch(r"[0-9]{1,9}", pedido[1]):
        {"armar": armar, "cifras": cifras, "terminar": terminar}[pedido[0]](int(pedido[1]))
    else:
        sys.exit(__doc__.strip())
