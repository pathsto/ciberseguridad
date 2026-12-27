"""Arma trabajo/ y lo revisa: mide de nuevo y compara con tus respuestas. Leelo recién al terminar."""
import random
import re
import shutil
import sys

from datos import AQUI, MEDIDAS, TRABAJO, cargar, filas, leer, leer_hoja, leer_regla, numeros
from ronda import ACCIONES, accion, guardar
from semanas import contar, distancias, fallas_por_semana, llegar, wilson

PARTES = {
    "funcion": [],
    "avisos": ["avisos-palabras", "avisos-bandejas"],
    "muestra": ["avisos-muestra", "margen-8", "margen-11", "falsos-avisos", "no-avisaron"],
    "ronda": ["ronda"],
}
REGLA = """# Tus tres umbrales: cada medida avisa cuando llega a su número o lo pasa.
# Your three thresholds: each measure raises an alert when it reaches its number or goes past it.

# Parte 3. Distancias, entre 0 y 1. / Part 3. Distances, between 0 and 1.
palabras:
bandejas:

# Parte 4. Cuántas fallas en 40 mensajes. / Part 4. How many failures in 40 messages.
muestra:
"""
HOJA = """# Ronda {numero}. Un renglón por resultado. Donde van semanas, solo sus números, o ninguna.
#   ejemplo: 5 9

# Parte 3. En qué semanas, de la 7 a la 12, avisa cada medida con tus umbrales.
avisos-palabras:
avisos-bandejas:

# Parte 4. En qué semanas, de la 7 a la 12, avisa la muestra etiquetada.
avisos-muestra:
# El intervalo del 95 % de las fallas de la semana 8 y de la 11, con la versión en uso: los dos extremos.
#   ejemplo: 2,1 14,3
margen-8:
margen-11:
# Avisaron las palabras o las bandejas, y la muestra no.
falsos-avisos:
# Avisó la muestra, y ni las palabras ni las bandejas.
no-avisaron:

# Parte 6. Qué se hace en cada semana, de la 1 a la 5: seguir, revisar, volver o apagar.
#   ejemplo: seguir seguir volver revisar apagar
ronda:
"""


def preparar(idioma, numero, destino):
    destino.mkdir(parents=True)
    shutil.copyfile(AQUI / f"plantilla_{idioma}.py", destino / "distancia.py")
    guardar(numero, destino / "ronda.csv")
    (destino / "regla.txt").write_text(REGLA, encoding="utf-8")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: en {destino.name}/ están distancia.py ({idioma}), regla.txt, respuestas.txt y la ronda {numero}.")


def referencia(base, semana):
    return sum(abs(semana.get(cosa, 0) - base.get(cosa, 0)) for cosa in {*base, *semana}) / 2


def casos():
    """Pares para probar la función: cosas que faltan de un lado, iguales, sin nada en común y al azar."""
    azar = random.Random("distancia")
    pares = [({"a": 0.5, "b": 0.5}, {"a": 0.5, "b": 0.5}), ({"a": 1.0}, {"b": 1.0}), ({"a": 0.6, "b": 0.4}, {"a": 0.3, "b": 0.3, "c": 0.4}),
             ({"a": 0.2, "b": 0.3, "c": 0.5}, {"a": 0.4, "b": 0.6})]
    for _ in range(20):
        dos = []
        for _ in range(2):
            pesos = {c: azar.randint(1, 9) for c in azar.sample("abcdefgh", azar.randint(3, 7))}
            dos.append({c: p / sum(pesos.values()) for c, p in pesos.items()})
        pares.append(tuple(dos))
    return pares


def problema_funcion():
    medir, pares = cargar(), casos()

    def igual_a(cuenta):
        return all(abs(medir(*par) - cuenta(*par)) < 0.0006 for par in pares)

    if igual_a(referencia):
        return None
    if igual_a(lambda b, s: max(abs(s.get(c, 0) - b.get(c, 0)) for c in {*b, *s})):
        return "devuelve solo la diferencia más grande. Va la mitad de la suma de todas"
    if igual_a(lambda b, s: 2 * referencia(b, s)):
        return "falta la mitad: dos semanas sin nada en común tienen que dar 1, y dan 2"
    base, semana = next(par for par in pares if not abs(medir(*par) - referencia(*par)) < 0.0006)
    if all(abs(medir(*par) - referencia(*par)) < 0.0051 for par in pares):
        return "la cuenta está bien y el redondeo es de más. Sacá el round, o dejá tres decimales"
    return f"con la base {base} y la semana {semana} tiene que dar {referencia(base, semana):.3f}, y da {medir(base, semana):.3f}"


def medidas():
    """Las distancias, con tres decimales, como las muestra semanas.py."""
    return {n: {m: round(v, 3) for m, v in dio.items()} for n, dio in distancias(contar(filas("registro")), referencia).items()}


def problema_umbral(medida, umbral):
    """Lo que pide la práctica de cada umbral, mirando solo las seis primeras semanas."""
    if umbral is None:
        return "está vacío"
    if medida == "muestra":
        if umbral != int(umbral) or not 0 < umbral <= 40:
            return "va una cantidad entera de fallas, de 1 a 40"
        if llegar(int(umbral), 0.05) > 0.1:
            return "es bajo: con un modelo que falla el 5 %, avisaría en más de 10 de cada 100 semanas"
        if llegar(int(umbral), 0.25) < 0.9:
            return "es alto: con un modelo que falla el 25 %, avisaría en menos de 90 de cada 100 semanas"
        return None
    mayor = max(dio[medida] for n, dio in medidas().items() if n <= 6)
    if umbral <= mayor:
        return "es bajo: avisaría en alguna de las semanas 4 a 6"
    if umbral > 2 * mayor + 1e-9:
        return "es alto: pasa del doble de la distancia más grande de las semanas 4 a 6"
    return None


def semanas_de(texto):
    """Los números de semana, o None si no hay ninguno ni dice que no hubo."""
    texto = re.sub(r"\([^)]*\)|\b0[.,]\d+", " ", texto)
    dadas = {int(n) for n in re.findall(r"\d+", texto)}
    ninguna = re.search(r"\b(ninguna|ninguno|nunca|no|none|never)\b", texto)
    return dadas if dadas or ninguna else None


def problema_semanas(texto, van):
    dadas = semanas_de(texto)
    if dadas is None:
        return "van los números de las semanas, o ninguna"
    if dadas == van:
        return None
    sobran, faltan = sorted(dadas - van), sorted(van - dadas)
    return " y ".join(([f"mirá de nuevo la {', la '.join(map(str, sobran))}"] if sobran else []) + (["falta alguna"] if faltan else []))


def problema_margen(texto, fallas):
    dados = numeros(re.sub(r"95\s*%", "", texto))
    dados = dados[-2:] if "interval" in texto else dados  # el renglón entero de semanas.py margen
    if len(dados) != 2:
        return "van los dos extremos del intervalo, en porcentaje"
    if all(abs(dado - bien) < (0.6 if dado == int(dado) else 0.11) for dado, bien in zip(dados, wilson(fallas, 40))):
        return None
    return "no coincide. ¿Pusiste en semanas.py margen las fallas de esa semana, sobre 40?"


FORMAS = {
    "seguir": r"seguir|sigue|continuar|continue|carry on|keep(?: going)?",
    "revisar": r"revisar|revisa|review",
    "volver": r"volver|vuelve|roll(?:ing)? ?back|go(?:ing)? back",
    "apagar": r"apagar|apaga|(?:switch|turn) (?:it )?off",
}


def problema_ronda(texto, semanas):
    dadas = [m.lastgroup for m in re.finditer("|".join(f"(?P<{a}>\\b(?:{FORMAS[a]})\\b)" for a in ACCIONES), texto)]
    if len(dadas) != len(semanas):
        return "van cinco acciones, una por semana: seguir, revisar, volver o apagar"
    mal = [str(n) for n, (dada, s) in enumerate(zip(dadas, semanas), 1) if dada != accion(*(int(s[c]) for c in ("distancia", "fallas", "anterior")))]
    return f"mirá de nuevo la semana {', la '.join(mal)}" if mal else None


def problemas(parte, dado):
    """Cada cosa que se revisa, con su aviso, o None si está bien."""
    if parte == "funcion":
        return {"tu función": problema_funcion()}
    if parte == "ronda":
        return {"ronda": problema_ronda(dado("ronda"), leer(TRABAJO / "ronda.csv"))}
    que, pedidas = ("registro", MEDIDAS[:2]) if parte == "avisos" else ("muestra", MEDIDAS[2:])
    if not (TRABAJO / f"{que}-7-12.csv").is_file():
        return {"las semanas 7 a 12": f"todavía no las abriste. Con la regla escrita: python3 semanas.py abrir {que}"}
    anotada, ahora = leer_regla(TRABAJO / "regla-anotada.txt"), leer_regla(TRABAJO / "regla.txt")
    avisos = {}
    for medida in pedidas:
        avisos[f"regla, {medida}"] = None if ahora[medida] == anotada[medida] else "cambió después de abrir. Vale la de regla-anotada.txt; la nueva es para las semanas que vienen"
    avisan = {m: {n for n, dio in medidas().items() if n > 6 and dio[m] >= anotada[m]} for m in MEDIDAS[:2]}
    if parte == "avisos":
        return {**avisos, **{f"avisos-{m}": problema_semanas(dado(f"avisos-{m}"), avisan[m]) for m in pedidas}}
    fallas = fallas_por_semana(filas("muestra"))
    fallan, entradas = {n for n in fallas if n > 6 and fallas[n] >= anotada["muestra"]}, avisan["palabras"] | avisan["bandejas"]
    return {
        **avisos,
        "avisos-muestra": problema_semanas(dado("avisos-muestra"), fallan),
        "margen-8": problema_margen(dado("margen-8"), fallas[8]),
        "margen-11": problema_margen(dado("margen-11"), fallas[11]),
        "falsos-avisos": problema_semanas(dado("falsos-avisos"), entradas - fallan),
        "no-avisaron": problema_semanas(dado("no-avisaron"), fallan - entradas),
    }


def revisar(partes):
    respuestas, todo_bien = leer_hoja(TRABAJO / "respuestas.txt"), True
    for parte in partes:
        for clave, aviso in problemas(parte, lambda c: respuestas.get(c, "")).items():
            vacio = clave in PARTES[parte] and not respuestas.get(clave)
            todo_bien = todo_bien and aviso is None
            print(f"BIEN     {clave}" if aviso is None else f"FALTA    {clave}: está vacío" if vacio else f"REVISAR  {clave}: {aviso}")
    print("Todo coincide." if todo_bien else "Todavía hay algo para revisar.")
    return todo_bien


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(sys.argv[2], int(sys.argv[3]), TRABAJO)
    else:
        sys.exit(0 if revisar(list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]) else 1)
