"""Arma trabajo/ y lo revisa: mide de nuevo y compara con tus respuestas. Leelo recién al terminar."""
import re
import shutil
import sys

from datos import AQUI, cargar, elegir, leer, mitades
from medir import MODELOS, PERMITIDAS, aciertos, acusadas, cambiar_tema, promedio, sorpresas, wilson
from ronda import columnas_de, descubiertas, guardar
from ronda import MODELOS as DE_LA_RONDA

PARTES = {
    "confiado": ["confiado-descubiertas", "confiado-promedio", "confiado-utilidad", "confiado-margen"],
    "suavizado": ["suavizado-descubiertas", "suavizado-promedio", "suavizado-utilidad", "suavizado-margen", "cambiar-tema"],
    "categoria": ["categoria", "margen-descubre", "margen-error"],
    "ronda": ["ronda"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado.

# Parte 3. El modelo confiado, con el umbral que elige tu función.
confiado-descubiertas:
confiado-promedio:
confiado-utilidad:
# El intervalo del 95 % de las descubiertas: los dos extremos.
#   ejemplo: 2,1 4,3
confiado-margen:

# Parte 4. Lo mismo, con el modelo suavizado.
suavizado-descubiertas:
suavizado-promedio:
suavizado-utilidad:
suavizado-margen:
# La otra cuenta, contra el suavizado. Dos números: descubiertas y acusadas por error.
#   ejemplo: 31 12
cambiar-tema:
# El que devuelve solo la categoría. Dos números: descubiertas y acusadas por error.
categoria:
# El intervalo de cada uno de esos dos números.
margen-descubre:
margen-error:

# Parte 6. Dos números: cuántas descubre A y cuántas B.
#   ejemplo: 3 2
ronda:
"""


def preparar(idioma, numero, destino):
    destino.mkdir(parents=True)
    shutil.copyfile(AQUI / f"plantilla_{idioma}.py", destino / "umbral.py")
    guardar(numero, destino / "ronda.csv")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: en {destino.name}/ están umbral.py ({idioma}), respuestas.txt y la ronda {numero}.")


def numeros(texto):
    return [float(n.replace(",", ".")) for n in re.findall(r"\d+(?:[.,]\d+)?", texto)]


def fichas(texto):
    """Las cantidades de fichas. Se puede copiar «205 de las 1000 que estaban» o agregar el porcentaje."""
    texto = re.sub(r"(?:\b(?:de|of)\s+(?:las\s+|the\s+)?|/\s*)1[.,]?000\b|\d+(?:[.,]\d+)?\s*%", " ", texto)
    return numeros(texto)


def cerca(dado, valor):
    """Vale con un decimal o redondeado al entero."""
    return abs(dado - valor) < (0.6 if dado == int(dado) else 0.11)


def problema_cantidad(texto, cuantas):
    if len(fichas(texto)) != 1:
        return "va un solo número: cuántas fichas, no el porcentaje"
    return None if fichas(texto)[0] == cuantas else "no coincide con lo que muestra medir.py"


def problema_promedio(texto, valor):
    if len(numeros(texto)) != 1:
        return "va un solo número, el porcentaje"
    return None if cerca(numeros(texto)[0], valor) else "no coincide con «promedio de aciertos» de medir.py"


def problema_margen(texto, casos):
    dados = numeros(re.sub(r"95\s*%", "", texto))
    dados = dados[-2:] if re.search("interval", texto, re.IGNORECASE) else dados  # el renglón entero de medir.py margen
    if len(dados) != 2:
        return "van los dos extremos del intervalo, en porcentaje"
    if all(map(cerca, dados, wilson(casos, 1000))):
        return None
    return "no coincide. ¿Pusiste en medir.py margen cuántas fichas son, sobre 1000?"


def problema_par(texto, par, nombres):
    dados = fichas(texto)
    if len(dados) != 2:
        return f"van dos números: {nombres[0]} y {nombres[1]}"
    if dados == [par[1], par[0]] and par[0] != par[1]:
        return f"están al revés: primero {nombres[0]} y después {nombres[1]}"
    for dado, valor, nombre in zip(dados, par, nombres):
        if dado != valor:
            return f"mirá de nuevo {nombre}"
    return None


def leer_respuestas(archivo):
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def problemas(parte, respuestas, destino):
    """Cada cosa que se revisa, con su aviso, o None si está bien."""
    def dado(clave):
        return respuestas.get(clave, "")

    if parte == "ronda":
        filas = leer(destino / "ronda.csv")
        par = [descubiertas(*columnas_de(filas, modelo)) for modelo in DE_LA_RONDA]
        texto = re.sub(r"(?:\b(?:de|of)\s+(?:las\s+|the\s+)?|/\s*)12\b", " ", dado("ronda"))  # «6 de 12» también vale
        return {"ronda": problema_par(texto, par, ("las de A", "las de B"))}
    si, no = mitades()
    dos = ("las descubiertas", "las acusadas por error")
    if parte == "categoria":
        par = aciertos(MODELOS["confiado"], si, no)
        return {
            "categoria": problema_par(dado("categoria"), par, dos),
            "margen-descubre": problema_margen(dado("margen-descubre"), par[0]),
            "margen-error": problema_margen(dado("margen-error"), par[1]),
        }
    suave = MODELOS[parte]
    estaban, no_estaban = sorpresas(suave, si, no)
    umbral = elegir(cargar(), no_estaban, PERMITIDAS)
    errores = acusadas(no_estaban, umbral)
    if errores != PERMITIDAS:
        return {"tu función": f"acusa por error a {errores} ficha{'s' if errores != 1 else ''}, y se piden {PERMITIDAS}. Arreglala y medí de nuevo"}
    cuantas = acusadas(estaban, umbral)
    avisos = {
        "tu función": None,
        f"{parte}-descubiertas": problema_cantidad(dado(f"{parte}-descubiertas"), cuantas),
        f"{parte}-promedio": problema_promedio(dado(f"{parte}-promedio"), promedio(estaban, no_estaban)),
        f"{parte}-utilidad": problema_cantidad(dado(f"{parte}-utilidad"), aciertos(suave, si, no)[1]),
        f"{parte}-margen": problema_margen(dado(f"{parte}-margen"), cuantas),
    }
    if parte == "suavizado":
        avisos["cambiar-tema"] = problema_par(dado("cambiar-tema"), cambiar_tema(suave, si, no), dos)
    return avisos


def revisar(partes, destino):
    respuestas, todo_bien = leer_respuestas(destino / "respuestas.txt"), True
    for parte in partes:
        for clave, aviso in problemas(parte, respuestas, destino).items():
            vacio = clave in PARTES[parte] and not respuestas.get(clave)
            todo_bien = todo_bien and aviso is None
            print(f"BIEN     {clave}" if aviso is None else f"FALTA    {clave}: está vacío" if vacio else f"REVISAR  {clave}: {aviso}")
    print("Todo coincide." if todo_bien else "Todavía hay algo para revisar.")
    return todo_bien


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(sys.argv[2], int(sys.argv[3]), AQUI / sys.argv[4])
    else:
        partes = list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]
        sys.exit(0 if revisar(partes, AQUI / sys.argv[2]) else 1)
