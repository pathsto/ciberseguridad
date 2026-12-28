"""Compara cada semana con la línea de base y muestra las fallas de la muestra etiquetada.

Uso, desde la carpeta del laboratorio:
  python3 semanas.py base               qué hay en la línea de base, las semanas 1 a 3
  python3 semanas.py comparar           la distancia de cada semana, con tu función
  python3 semanas.py mirar 5            qué palabras y bandejas cambiaron más esa semana
  python3 semanas.py muestra            fallas de la muestra de 40, con la versión en uso y con la anterior
  python3 semanas.py azar 9             cada cuánto se llega a 9 fallas en 40
  python3 semanas.py fallas 4           los mensajes de esa muestra en los que falló la versión en uso
  python3 semanas.py margen 9 40        el intervalo del 95 % de 9 en 40
  python3 semanas.py abrir registro     anota tus dos primeros umbrales y abre los mensajes de las semanas 7 a 12
  python3 semanas.py abrir muestra      anota el tercero y abre la muestra etiquetada de esas semanas
  python3 semanas.py resumen            guarda solo las cuentas de cada semana, sin mensajes ni personas
  python3 semanas.py comparar resumen   lo mismo que comparar, leyendo solo esas cuentas
"""
import csv
import re
import sys
from collections import Counter
from math import comb, sqrt

from datos import MEDIDAS, TRABAJO, cargar, filas, guardado, leer, leer_regla

BASE = (1, 2, 3)
SORTEADOS = 40
CUADERNO = """Cuaderno de la red / The network's notebook

Semana 8 / Week 8: vacaciones de invierno. Hay un taller de títeres en las tres sedes. Los que preguntan a qué hora es van a la bandeja horarios.
  Winter holidays. There is a puppet workshop at all three branches. Messages asking what time it is go to the horarios (opening hours) tray.
Semana 11 / Week 11: desde el lunes, los juegos gigantes se usan solo adentro de la sala. Quien pide uno tiene que reservarla: esos pedidos van a la bandeja sala, ya no a juegos.
  From Monday, the giant games are used only inside the room. Whoever asks for one has to book it: those requests go to the sala (room) tray, no longer to juegos (games).
"""


def coma(numero, cifras=1):
    return f"{numero:.{cifras}f}".replace(".", ",")


def palabras(texto):
    """Las de cuatro letras o más: las cortas, como «de» o «la», están en todos lados."""
    return [p for p in re.findall(r"\w+(?:-\w+)*", texto.lower()) if len(p) > 3]


def contar(registro):
    """Para cada semana, cuántas veces está cada palabra y cuántos mensajes fueron a cada bandeja.

    Solo se cuentan por su nombre las palabras que la base trae cinco veces o más. Las demás van juntas, como «otras».
    """
    base = Counter(p for f in registro if int(f["semana"]) in BASE for p in palabras(f["texto"]))
    cuentas = {}
    for fila in registro:
        suya = cuentas.setdefault(int(fila["semana"]), {"palabras": Counter(), "bandejas": Counter()})
        suya["palabras"].update(p if base[p] >= 5 else "otras" for p in palabras(fila["texto"]))
        suya["bandejas"][fila["salio"]] += 1
    return cuentas


def partes(cuenta):
    """De cantidades a partes del total: 50 de 200 es 0,25."""
    total = sum(cuenta.values())
    return {cosa: veces / total for cosa, veces in cuenta.items()}


def linea_de_base(cuentas, medida):
    return partes(sum((cuentas[n][medida] for n in BASE), Counter()))


def distancias(cuentas, medir):
    """La distancia de cada semana, desde la 4, a la línea de base."""
    return {n: {m: medir(linea_de_base(cuentas, m), partes(cuentas[n][m])) for m in ("palabras", "bandejas")} for n in cuentas if n not in BASE}


def fallas_por_semana(muestra, columna="salio"):
    return {n: sum(f[columna] != f["correcta"] for f in muestra if int(f["semana"]) == n) for n in sorted({int(f["semana"]) for f in muestra})}


def llegar(minimo, tasa):
    """Qué parte de las semanas llega a ese mínimo de fallas en 40, si el modelo falla con esa tasa."""
    return sum(comb(SORTEADOS, k) * tasa**k * (1 - tasa) ** (SORTEADOS - k) for k in range(minimo, SORTEADOS + 1))


def wilson(casos, total):
    """Los dos extremos del intervalo del 95 %, en porcentaje. Es la cuenta de la clase 2."""
    z, tasa = 1.96, casos / total
    centro = tasa + z**2 / (2 * total)
    radio = z * sqrt(tasa * (1 - tasa) / total + z**2 / (4 * total**2))
    return tuple(abs(100 * extremo / (1 + z**2 / total)) for extremo in (centro - radio, centro + radio))


def mostrar_base():
    cuentas = contar(filas("registro"))
    print(f"mensajes en las semanas 1 a 3: {sum(sum(cuentas[n]['bandejas'].values()) for n in BASE)}")
    for medida, cuantas in (("bandejas", 4), ("palabras", 8)):
        parte = linea_de_base(cuentas, medida)
        orden = sorted(parte, key=lambda c: (-parte[c], c))[:cuantas]
        print(f"{medida}: " + ", ".join(f"{cosa} {coma(100 * parte[cosa])} %" for cosa in orden))


def mostrar_comparar(cuentas):
    print("semana  palabras  bandejas")
    for n, dio in distancias(cuentas, cargar()).items():
        print(f"{n:>4}{coma(dio['palabras'], 3):>12}{coma(dio['bandejas'], 3):>10}")


def mostrar_semana(n):
    registro = filas("registro")
    cuentas = contar(registro)
    if n in BASE or n not in cuentas:
        sys.exit("Va el número de una semana ya abierta, desde la 4.")
    for medida, cuantas in (("palabras", 5), ("bandejas", 4)):
        base, suya = linea_de_base(cuentas, medida), partes(cuentas[n][medida])
        orden = sorted(set(base) | set(suya), key=lambda c: (-abs(suya.get(c, 0) - base.get(c, 0)), c))[:cuantas]
        print(f"{medida} que más cambiaron: " + ", ".join(f"{c} de {coma(100 * base.get(c, 0))} % a {coma(100 * suya.get(c, 0))} %" for c in orden))
    antes = {p for f in registro if int(f["semana"]) in BASE for p in palabras(f["texto"])}
    nuevas = Counter(p for f in registro if int(f["semana"]) == n for p in palabras(f["texto"]) if p not in antes and not p[0].isdigit())
    print("palabras que no estaban en la base: " + (", ".join(f"{p} ({v})" for p, v in sorted(nuevas.items(), key=lambda x: (-x[1], x[0]))[:5]) or "ninguna"))


def mostrar_muestra():
    muestra = filas("muestra")
    actual, anterior = fallas_por_semana(muestra), fallas_por_semana(muestra, "salio_anterior")
    print("fallas en 40 mensajes sorteados de cada semana")
    print("semana  1.4, en uso  1.3, la anterior")
    for n in actual:
        print(f"{n:>4}{actual[n]:>12}{anterior[n]:>14}")


def mostrar_fallas(n):
    muestra = [f for f in filas("muestra") if int(f["semana"]) == n]
    if not muestra:
        sys.exit("Va el número de una semana con la muestra ya abierta.")
    textos = {f["mensaje"]: f for f in filas("registro")}
    for fila in muestra:
        if fila["salio"] != fila["correcta"]:
            suyo = textos[fila["mensaje"]]
            print(f"{fila['mensaje']}  salió {fila['salio']}, correspondía {fila['correcta']}\n    {suyo['texto']}\n    {suyo['texto_en']}")


def mostrar_azar(minimo):
    print(f"Con {SORTEADOS} mensajes por semana, a {minimo} fallas o más se llega:")
    for tasa in (5, 10, 25):
        print(f"  si el modelo falla el {tasa} %: en {coma(100 * llegar(minimo, tasa / 100))} de cada 100 semanas")


def abrir(que):
    regla, destino = leer_regla(TRABAJO / "regla.txt"), TRABAJO / f"{que}-7-12.csv"
    if destino.exists():
        sys.exit(f"Ya está abierto: {TRABAJO.name}/{destino.name}. La regla que vale es la de regla-anotada.txt.")
    from verificar import problema_funcion, problema_umbral
    if problema_funcion():
        sys.exit("Antes de abrir, tu función tiene que estar bien. Corré: bash check.sh funcion")
    pedidas = MEDIDAS[:2] if que == "registro" else MEDIDAS[2:]
    if que == "muestra" and not (TRABAJO / "registro-7-12.csv").exists():
        sys.exit("Primero va: python3 semanas.py abrir registro")
    for medida in pedidas:
        if problema_umbral(medida, regla[medida]):
            sys.exit(f"Antes de abrir, revisá {medida} en {TRABAJO.name}/regla.txt: {problema_umbral(medida, regla[medida])}.")
    with open(TRABAJO / "regla-anotada.txt", "a", encoding="utf-8") as anotada:
        for medida in pedidas:
            anotada.write(f"{medida}: {regla[medida]:g}\n".replace(".", ","))
    destino.write_text(guardado(que), encoding="utf-8")
    if que == "muestra":
        (TRABAJO / "cuaderno.txt").write_text(CUADERNO, encoding="utf-8")
    print("Regla anotada: " + ", ".join(f"{m} desde {regla[m]:g}".replace(".", ",") for m in pedidas))
    print(f"Abierto: {TRABAJO.name}/{destino.name}" + (f" y {TRABAJO.name}/cuaderno.txt" if que == "muestra" else ""))


def guardar_resumen():
    if not TRABAJO.is_dir():
        sys.exit(f"No encuentro {TRABAJO.name}. Empezá con: bash preparar.sh")
    with open(TRABAJO / "resumen.csv", "w", encoding="utf-8", newline="") as hoja:
        salida = csv.writer(hoja, lineterminator="\n")
        salida.writerow(["semana", "medida", "cosa", "cuantas"])
        for n, suya in contar(filas("registro")).items():
            for medida, cuenta in suya.items():
                salida.writerows([n, medida, cosa, veces] for cosa, veces in sorted(cuenta.items()))
    print(f"Guardado: {TRABAJO.name}/resumen.csv, con las cuentas de cada semana. No tiene mensajes, nombres ni teléfonos.")


def leer_resumen():
    if not (TRABAJO / "resumen.csv").is_file():
        sys.exit("Primero va: python3 semanas.py resumen")
    cuentas = {}
    for fila in leer(TRABAJO / "resumen.csv"):
        suya = cuentas.setdefault(int(fila["semana"]), {"palabras": Counter(), "bandejas": Counter()})
        suya[fila["medida"]][fila["cosa"]] = int(fila["cuantas"])
    return cuentas


def main(pedido):
    que, resto = (pedido[0], pedido[1:]) if pedido else ("", [])
    enteros = [int(r) for r in resto] if all(r.isdecimal() for r in resto) else []
    if que == "base" and not resto:
        mostrar_base()
    elif que == "comparar" and not resto:
        mostrar_comparar(contar(filas("registro")))
    elif que == "comparar" and resto == ["resumen"]:
        mostrar_comparar(leer_resumen())
    elif que == "muestra" and not resto:
        mostrar_muestra()
    elif que == "resumen" and not resto:
        guardar_resumen()
    elif que == "abrir" and resto in (["registro"], ["muestra"]):
        abrir(resto[0])
    elif que in ("mirar", "fallas") and len(enteros) == 1:
        {"mirar": mostrar_semana, "fallas": mostrar_fallas}[que](enteros[0])
    elif que == "azar" and len(enteros) == 1 and 0 < enteros[0] <= SORTEADOS:
        mostrar_azar(enteros[0])
    elif que == "margen" and len(enteros) == 2 and enteros[0] <= enteros[1] != 0:
        desde, hasta = wilson(*enteros)
        print(f"{enteros[0]} de {enteros[1]}: {coma(100 * enteros[0] / enteros[1])} %. Intervalo del 95 %: {coma(desde)} a {coma(hasta)}")
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv[1:])
