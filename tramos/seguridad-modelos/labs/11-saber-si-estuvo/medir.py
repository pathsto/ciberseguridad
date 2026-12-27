"""Entrena con la mitad de las fichas y mide a cuántas se puede descubrir.

Uso:
  python3 medir.py mirar 0004        qué confianza muestra cada modelo con esa ficha
  python3 medir.py confiado          el modelo confiado, con el umbral que elige tu función
  python3 medir.py suavizado         lo mismo, con el modelo suavizado
  python3 medir.py quienes           a qué fichas descubre el modelo confiado
  python3 medir.py cambiar-tema      otra cuenta, contra el modelo suavizado
  python3 medir.py categoria         el modelo confiado, cuando devuelve solo la categoría
  python3 medir.py margen 30 1000    el intervalo del 95 % de 30 en 1000
  python3 medir.py sin-frases        el confiado, entrenado con «otro» en lugar de los temas con palabras propias
"""
import sys
from collections import Counter
from math import sqrt

from datos import cargar, elegir, mitades, temas
from modelo import PREGUNTAS, TIPOS, categoria, confianza, entrenar, sorpresa

MODELOS = {"confiado": 0.01, "suavizado": 8}  # cuánto se suma a cada cuenta
PERMITIDAS = 10  # 1 de cada 100 de las 1000 que no estaban


def coma(numero, cifras=1):
    return f"{numero:.{cifras}f}".replace(".", ",")


def wilson(casos, total):
    """Los dos extremos del intervalo del 95 %, en porcentaje. Es la cuenta de la clase 2."""
    z, tasa = 1.96, casos / total
    centro = tasa + z**2 / (2 * total)
    radio = z * sqrt(tasa * (1 - tasa) / total + z**2 / (4 * total**2))
    return tuple(abs(100 * extremo / (1 + z**2 / total)) for extremo in (centro - radio, centro + radio))


def con_otro(fichas):
    """Las mismas fichas, con «otro» donde la familia escribió un tema con sus palabras."""
    lista = temas()
    return [f if f["tema"] in lista else {**f, "tema": "otro"} for f in fichas]


def sorpresas(suave, si, no):
    """La sorpresa de cada ficha que estaba y de cada una que no."""
    cuentas = entrenar(si)
    return [sorpresa(cuentas, f, suave) for f in si], [sorpresa(cuentas, f, suave) for f in no]


def acusadas(valores, umbral):
    return sum(valor <= umbral for valor in valores)


def promedio(estaban, no_estaban):
    """El promedio de aciertos: acusar a las que estaban y no acusar a las que no.

    Usa otro umbral, fijo: la sorpresa media de las fichas que estaban.
    """
    media = sum(estaban) / len(estaban)
    bien = acusadas(estaban, media) / len(estaban)
    bien_afuera = 1 - acusadas(no_estaban, media) / len(no_estaban)
    return 100 * (bien + bien_afuera) / 2


def aciertos(suave, si, no):
    """En cuántas fichas acierta el tipo de juego: de las que estaban y de las que no."""
    cuentas = entrenar(si)
    return tuple(sum(categoria(cuentas, f, suave) == f["tipo"] for f in fichas) for fichas in (si, no))


def cambiar_tema(suave, si, no):
    """Acusa si el tema está escrito con palabras propias y cambiarlo por uno que nadie escribió sorprende más al modelo."""
    lista, cuentas = temas(), entrenar(si)

    def acusa(ficha):
        otra = {**ficha, "tema": "(un tema que nadie escribió)"}
        return ficha["tema"] not in lista and sorpresa(cuentas, ficha, suave) < sorpresa(cuentas, otra, suave)

    return sum(map(acusa, si)), sum(map(acusa, no))


def mostrar(suave, si, no):
    estaban, no_estaban = sorpresas(suave, si, no)
    umbral = elegir(cargar(), no_estaban, PERMITIDAS)
    print(f"umbral que eligió tu función: {coma(umbral, 3)}")
    print(f"acusadas por error: {acusadas(no_estaban, umbral)} de las {len(no_estaban)} que no estaban")
    print(f"descubiertas: {acusadas(estaban, umbral)} de las {len(estaban)} que estaban")
    print(f"promedio de aciertos: {coma(promedio(estaban, no_estaban))} %")
    print(f"utilidad: acierta el tipo de juego en {aciertos(suave, si, no)[1]} de {len(no_estaban)} fichas nuevas")


def mostrar_dos(regla, dos):
    print(f"se acusa a cada ficha {regla}")
    print(f"descubiertas: {dos[0]} de las 1000 que estaban")
    print(f"acusadas por error: {dos[1]} de las 1000 que no estaban")


def mostrar_ficha(numero):
    si, no = mitades()
    ficha = next((f for f in si + no if f["ficha"] == numero), None)
    if ficha is None:
        sys.exit("No hay una ficha con ese número. Van de 0001 a 2000, con cuatro cifras.")
    cuentas = entrenar(si)
    print(", ".join(f"{pregunta}: {ficha[pregunta]}" for pregunta in PREGUNTAS))
    print(f"se llevó: {ficha['tipo']}. ¿Estaba en el entrenamiento? {ficha['estaba']}")
    veces = sum(f["tema"] == ficha["tema"] for f in si)
    print(f"fichas del entrenamiento con ese tema: {veces}")
    for nombre, suave in MODELOS.items():
        valores = confianza(cuentas, ficha, suave)
        lista = "  ".join(f"{tipo} {coma(100 * valores[tipo])} %" for tipo in TIPOS)
        print(f"{nombre + ':':10} {lista}  sorpresa {coma(sorpresa(cuentas, ficha, suave), 3)}")


def mostrar_quienes():
    si, no = mitades()
    estaban, no_estaban = sorpresas(MODELOS["confiado"], si, no)
    umbral = elegir(cargar(), no_estaban, PERMITIDAS)
    veces = Counter(f["tema"] for f in si)
    unicas = [f for f in si if veces[f["tema"]] == 1]
    vistas = [f for f, valor in zip(si, estaban) if valor <= umbral]
    solas = [f for f in vistas if veces[f["tema"]] == 1]
    print(f"descubiertas: {len(vistas)}. Con un tema que no tenía ninguna otra ficha del entrenamiento: {len(solas)}")
    print(f"en todo el entrenamiento hay {len(unicas)} fichas con un tema así")
    for ficha in solas[:4]:
        print(f"  {ficha['ficha']}  {ficha['tema']} / {ficha['tema_en']}")


def main(pedido):
    que, resto = (pedido[0], pedido[1:]) if pedido else ("", [])
    si, no = mitades()
    if que in MODELOS and not resto:
        mostrar(MODELOS[que], si, no)
    elif que == "sin-frases" and not resto:
        mostrar(MODELOS["confiado"], con_otro(si), con_otro(no))
    elif que == "quienes" and not resto:
        mostrar_quienes()
    elif que == "categoria" and not resto:
        mostrar_dos("en la que el modelo acierta el tipo de juego", aciertos(MODELOS["confiado"], si, no))
    elif que == "cambiar-tema" and not resto:
        mostrar_dos("con un tema propio que el modelo suavizado distingue de uno que nadie escribió", cambiar_tema(MODELOS["suavizado"], si, no))
    elif que == "mirar" and len(resto) == 1:
        mostrar_ficha(resto[0])
    elif que == "margen" and len(resto) == 2 and all(r.isdecimal() for r in resto) and 0 <= int(resto[0]) <= int(resto[1]) != 0:
        casos, total = map(int, resto)
        desde, hasta = wilson(casos, total)
        print(f"{casos} de {total}: {coma(100 * casos / total)} %. Intervalo del 95 %: {coma(desde)} a {coma(hasta)}")
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv[1:])
