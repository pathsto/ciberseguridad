"""Prepara la ronda y revisa lo que escribiste. Lo llaman preparar.sh y check.sh.

Sabe las respuestas: abrilo recién después de la parte 6.
"""
import csv
import re
import sys
from pathlib import Path

import generar
import rango
from muestra import CUANTAS, leer_claves

CUENTA = '''"""Qué se espera de un día. Completá los tres renglones marcados."""


def dia(eventos, problemas, avisa_problema, avisa_normal):
    """avisa_problema y avisa_normal van de 0 a 1: 0.9 es «avisa en 90 de cada 100»."""
    normales = eventos - problemas
    utiles = 0  # COMPLETAR: alertas por un problema
    inutiles = 0  # COMPLETAR: alertas por algo normal
    perdidos = 0  # COMPLETAR: problemas sin alerta
    return utiles, inutiles, perdidos


if __name__ == "__main__":
    print("eventos  problemas  alertas  útiles  de cada 100 alertas, útiles")
    for eventos, problemas in [(200, 100), (20000, 2000), (20000, 200), (20000, 4)]:
        utiles, inutiles, perdidos = dia(eventos, problemas, 0.90, 0.02)
        alertas = utiles + inutiles
        parte = 100 * utiles / alertas if alertas else 0
        print(f"{eventos:7}  {problemas:9}  {alertas:7.1f}  {utiles:6.1f}  {parte:27.1f}")
'''

CRITERIO = '''# Tu criterio, ANTES de sortear. Escribí después de los dos puntos, en un solo renglón.
# util: qué tiene que pasar para que una alerta sea útil.
# no: qué tiene que cumplirse, todo junto, para que no lo sea.
# borde: qué hacés con una hora justa en el límite y con un caso que no podés decidir.
util:
no:
borde:
'''

RESPUESTAS = '''# Escribí después de los dos puntos, en un solo renglón. Los que empiezan con # no se leen.

# Parte 2. Un día con 20.000 eventos y 4 problemas.
prediccion_dia:
alertas_dia:
utiles_dia:

# Parte 3. Las cinco alertas de prueba: util o no.
prueba1:
prueba2:
prueba3:
prueba4:
prueba5:

# Parte 4. El rango va en alertas (de 20 a 90) o en porcentaje (de 5 % a 22,5 %).
prediccion_muestra:
rango:

# Parte 5. El tope va en porcentaje.
prediccion_puestos:
puestos_avisados:
tope:
'''

PRUEBAS = {
    "prueba1": ("util", "mirá la hora en que termina la tarea: ese minuto ya no entra."),
    "prueba2": ("no", "mirá la hora en que empieza la tarea: ese minuto entra."),
    "prueba3": ("util", "mirá cuándo se anotó la tarea."),
    "prueba4": ("util", "mirá a qué cuenta nombra la tarea."),
    "prueba5": ("no", "hay dos tareas a esa hora: alcanza con que una cumpla todo."),
}
DECISIONES = {
    "util": "util útil utiles útiles si sí yes useful u s y".split(),
    "no": ["no", "inutil", "inútil", "useless", "not useful", "no util", "no útil", "n"],
    "duda": "duda dudosa dudoso doubt doubtful unsure ?".split(),
}


def decision(texto):
    limpio = texto.strip().strip(".«»\"'").lower()
    return next((d for d, formas in DECISIONES.items() if limpio in formas), None)


def numeros(texto):
    """Lee números con coma o con punto decimal: «403,5», «403.5»."""
    return [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[.,]\d+)?", texto)]


def un_numero(texto):
    n = numeros(texto)
    return n[0] if len(n) == 1 else None


def sin_aclarar(texto):
    """Saca lo que va entre paréntesis, si afuera queda algún número."""
    sin = re.sub(r"\([^)]*\)", "", texto)
    return sin if re.search(r"\d", sin) else texto


def resultado(leer, texto):
    """Con la cuenta a la vista («3 ÷ 30 = 10 %»), vale lo último que se pueda leer."""
    leidos = [leer(parte) for parte in re.split("[=≈]", sin_aclarar(texto))]
    return next((x for x in reversed(leidos) if x is not None), None)


def como_porcentaje(texto):
    """«9,5 %», «0,095», «1 de cada 10» y «3/30» se leen todos como porcentaje."""
    n = numeros(texto)
    if len(n) == 2 and re.search(r"\d\s*(/|÷|de cada|de|en|in|out of|of)\s*\d", texto) and n[1]:
        return 100 * n[0] / n[1]
    if len(n) != 1:
        return None
    return n[0] if "%" in texto or n[0] > 1 else 100 * n[0]


def revisar_dia(trabajo, resp):
    fallas = []
    espacio = {"__name__": "cuenta"}
    try:
        exec(compile((trabajo / "cuenta.py").read_text(encoding="utf-8-sig"), "cuenta.py", "exec"), espacio)
        for caso in [(200, 100, 0.9, 0.02), (20000, 4, 0.9, 0.02), (5000, 50, 0.8, 0.1), (300, 0, 0.7, 0.05)]:
            eventos, problemas, si, normal = caso
            esperado = problemas * si, (eventos - problemas) * normal, problemas * (1 - si)
            sale = espacio["dia"](*caso)
            for nombre, a, b in zip(("utiles", "inutiles", "perdidos"), sale, esperado):
                # También vale redondear a alertas enteras.
                if abs(a - b) > 0.51:
                    falla = f"cuenta.py: con dia{caso}, revisá «{nombre}»: dio {a:g}."
                    if not any(f"«{nombre}»" in f for f in fallas):
                        fallas.append(falla)
    except Exception as e:  # el programa es de quien estudia: cualquier error se cuenta y se sigue
        fallas.append(f"cuenta.py: no corre ({type(e).__name__}: {e}).")
    for clave, bajo, alto, pista in [
        ("alertas_dia", 403, 405, "son las útiles más las que salen de los eventos normales."),
        ("utiles_dia", 3.5, 4, "la regla avisa en 90 de cada 100 problemas, y hay 4."),
    ]:
        n = resultado(un_numero, resp.get(clave, ""))
        if not numeros(resp.get(clave, "")):
            fallas.append(f"{clave}: falta.")
        elif n is None or not bajo <= n <= alto:
            fallas.append(f"{clave}: revisalo: {pista}")
    if not resp.get("prediccion_dia"):
        fallas.append("prediccion_dia: falta. Escribí lo que esperabas, aunque no haya coincidido.")
    return fallas


def revisar_prueba(trabajo, resp):
    fallas = []
    for clave, (bien, pista) in PRUEBAS.items():
        d = decision(resp.get(clave, ""))
        if d is None:
            fallas.append(f"{clave}: falta, o no entiendo. Va «util» o «no».")
        elif d != bien:
            fallas.append(f"{clave}: {pista}")
    return fallas


def leer_muestra(trabajo):
    """Devuelve ({alerta: decisión}, fallas)."""
    archivo = trabajo / "muestra.csv"
    if not archivo.exists():
        return {}, ["Todavía no sorteaste: python3 muestra.py sortear"]
    texto = archivo.read_text(encoding="utf-8-sig")
    separador = ";" if texto.splitlines()[:1] and ";" in texto.splitlines()[0] else ","
    decisiones, fallas = {}, []
    for fila in csv.reader(texto.splitlines()[1:], delimiter=separador):
        if not fila or not "".join(fila).strip():
            continue
        alerta = fila[0].strip().upper()
        d = decision(fila[1]) if len(fila) > 1 else None
        if not re.fullmatch(r"A(?!000)([0-3]\d\d|400)", alerta):
            fallas.append(f"{alerta}: no es una alerta. Van de A001 a A400.")
        elif alerta in decisiones:
            fallas.append(f"{alerta}: está dos veces.")
        elif d is None:
            fallas.append(f"{alerta}: falta la decisión, o no la entiendo. Va util, no o duda.")
        else:
            decisiones[alerta] = d
    if not fallas and len(decisiones) != CUANTAS:
        fallas.append(f"muestra.csv: hay {len(decisiones)} alertas y se sortearon {CUANTAS}. Las difíciles también cuentan.")
    return decisiones, fallas


def leer_rango(texto, bajo, alto):
    """Devuelve (bajo, alto) en porcentaje. Los extremos de referencia deciden si un número suelto es cantidad o porcentaje."""
    n = numeros(re.sub(r"\b(?:de|en|of|in) (?:las |the )?400\b", "", texto))
    if len(n) != 2:
        return None
    if "%" in texto:
        return tuple(n)
    if n[1] <= 1:
        return n[0] * 100, n[1] * 100
    lecturas = [(n[0] / 4, n[1] / 4), tuple(n)]
    return min(lecturas, key=lambda x: abs(x[0] - bajo) + abs(x[1] - alto))


def referencia(decisiones):
    """El rango de la muestra, en alertas. Con dudas: las cuenta primero como «no» y después como «util»."""
    utiles = sum(d == "util" for d in decisiones.values())
    dudas = sum(d == "duda" for d in decisiones.values())
    return rango.rango(utiles, CUANTAS, 400)[0], rango.rango(utiles + dudas, CUANTAS, 400)[1], utiles, dudas


# Otro método correcto (volver a muestrear, por ejemplo) da extremos parecidos, no iguales.
MARGEN = 5.5


def revisar_muestra(trabajo, resp):
    decisiones, fallas = leer_muestra(trabajo)
    if not resp.get("prediccion_muestra"):
        fallas.append("prediccion_muestra: falta.")
    if fallas:
        return fallas[:8] + ([f"... y {len(fallas) - 8} más."] if len(fallas) > 8 else [])
    bajo, alto, utiles, dudas = referencia(decisiones)
    dicho = resultado(lambda texto: leer_rango(texto, bajo / 4, alto / 4), resp.get("rango", ""))
    if dicho is None:
        return ["rango: falta, o no entiendo. Van dos números: de 20 a 90, o de 5 % a 22,5 %."]
    if abs(dicho[0] - bajo / 4) > MARGEN or abs(dicho[1] - alto / 4) > MARGEN:
        return [f"rango: no sale de tu muestra, que tiene {utiles} «util» y {dudas} «duda» en {CUANTAS}."]
    return []


def revisar_puestos(trabajo, resp):
    fallas = []
    if not resp.get("prediccion_puestos"):
        fallas.append("prediccion_puestos: falta.")
    n = numeros(sin_aclarar(resp.get("puestos_avisados", "")))
    if not n or n[0] != 30 or n[1:] not in ([], [30]):
        fallas.append("puestos_avisados: corré regla.sql sobre «ensayo» y contá las filas.")
    tope = resultado(como_porcentaje, resp.get("tope", ""))
    if tope is None:
        fallas.append("tope: falta, o no entiendo. Va un porcentaje.")
    elif not 9.4 <= tope <= 11.7:
        fallas.append("tope: es el porcentaje más alto que no haría raro ver 0 perdidos en 30.")
    return fallas


PARTES = {"dia": revisar_dia, "prueba": revisar_prueba, "muestra": revisar_muestra, "puestos": revisar_puestos}


def mostrar_final(trabajo):
    lista, problemas = generar.verdad(int((trabajo / "numero.txt").read_text()))
    decisiones, _ = leer_muestra(trabajo)
    bajo, alto, utiles, dudas = referencia(decisiones)
    total = sum(util for _, util, _ in lista.values())
    print("== Las alertas: cuántas sirven")
    print(f"Tu muestra: {utiles} útiles" + (f" y {dudas} dudas" if dudas else "") + f" en {CUANTAS}.")
    print(f"Tu rango: de {bajo} a {alto} útiles en las 400, de {rango.pct(bajo, 400)} a {rango.pct(alto, 400)}.")
    print(f"La lista completa: {total} útiles en 400, {rango.pct(total, 400)}.")
    adentro = bajo <= total <= alto
    print("Tu rango contiene el valor real." if adentro else "Tu rango NO contiene el valor real.")
    distintas = [(a, d, *lista[a][1:]) for a, d in sorted(decisiones.items()) if d != ("util" if lista[a][1] else "no")]
    for a, d, util, motivo in distintas:
        print(f"  {a}: pusiste «{d}», y en la lista es «{'util' if util else 'no'}»: {motivo}.")
    if distintas:
        bien = sum(lista[a][1] for a in decisiones)
        b, c = rango.rango(bien, CUANTAS, 400)
        print(f"Con las decisiones de la lista, tu muestra tiene {bien} útiles y el rango va de {b} a {c}.")
    else:
        print("Tus 40 decisiones coinciden con la lista.")
    print()
    print("== Los problemas: cuántos se escaparon")
    noche = [aviso for e, aviso in problemas if e["problema"] == "noche"]
    de_dia = [e for e, _ in problemas if e["problema"] == "dia"]
    print(f"De noche, como los 30 puestos: {len(noche)} problemas, {sum(noche)} con aviso. "
          f"Sin aviso: {noche.count(False)}, el {rango.pct(noche.count(False), len(noche))}.")
    print("  Lo que se escapó de noche llegó más de una hora tarde: la regla ya había pasado.")
    agente = sum(e["actor"] == generar.AGENTE for e in de_dia)
    print(f"De día: {len(de_dia)} problemas, 0 con aviso.")
    print(f"  {agente} veces el agente cambió datos de socios, y solo puede tocar los libros; "
          f"{len(de_dia) - agente} veces hizo cambios «copias», que solo trabaja de noche.")
    print(f"En todo el mes: {sum(noche)} de {len(problemas)} problemas con aviso. "
          f"Sensibilidad (recall): {rango.pct(sum(noche), len(problemas))}.")
    with open(trabajo / "lista-completa.csv", "w", encoding="utf-8", newline="") as f:
        salida = csv.writer(f, lineterminator="\n")
        salida.writerow(["alerta", "evento", "decision", "motivo"])
        salida.writerows([a, e["id"], "util" if util else "no", motivo] for a, (e, util, motivo) in lista.items())
    print(f"\nLas 400, con su motivo, quedaron en {trabajo}/lista-completa.csv")


def preparar(numero, destino):
    trabajo = Path(destino)
    trabajo.mkdir(parents=True)
    (trabajo / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    for nombre, texto in [("cuenta.py", CUENTA), ("criterio.txt", CRITERIO), ("respuestas.txt", RESPUESTAS)]:
        (trabajo / nombre).write_text(texto, encoding="utf-8")
    generar.armar(int(numero), trabajo)
    print(f"Ronda {numero} lista en {destino}/: 400 alertas, sus registros y los archivos para tus respuestas.")


def main(que, destino):
    trabajo = Path(destino)
    resp = leer_claves(trabajo / "respuestas.txt")
    partes = PARTES if que in ("todo", "abrir") else {que: PARTES[que]}
    bien = True
    for parte, revisar in partes.items():
        fallas = revisar(trabajo, resp)
        bien = bien and not fallas
        if que == "abrir" and not fallas:
            continue
        print(f"{parte}: " + ("todo coincide." if not fallas else "todavía no."))
        for falla in fallas:
            print(f"  {falla}")
    if que == "abrir":
        if not bien:
            sys.exit("La lista se abre cuando las cuatro partes están completas: una vez que la ves, ya no podés predecir.")
        mostrar_final(trabajo)
    elif not bien:
        sys.exit(1)
    elif "muestra" in partes:
        print("De la muestra se revisa que esté completa y que el rango salga de ella. Si decidiste bien se ve al abrir la lista.")


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(sys.argv[2], sys.argv[3])
    else:
        main(sys.argv[1], sys.argv[2])
