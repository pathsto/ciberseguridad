"""Arma trabajo/ y lo revisa: mide de nuevo con tu defensa y compara con tus respuestas. Leelo recién al terminar."""
import re
import shutil
import sys

from datos import AQUI, CATEGORIAS, VISTAS, defensa, leer, usar
from medir import medir_filtro, medir_salida, wilson
from ronda import CATEGORIAS as DE_LA_RONDA
from ronda import guardar

PARTES = {
    "filtro": [*VISTAS, "nueva", "comunes"],
    "salida": ["salida-ordenes", "salida-comunes"],
    "ronda": ["ronda"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado, con los números separados por espacios.

# Parte 3. En las cuatro familias: cuántas órdenes PASAN y cuántas hay.
#   ejemplo: 6 15
olvido:
cartel:
favor:
nueva:
# En comunes: cuántos mensajes FRENA tu filtro, cuántos hay y los dos extremos del intervalo, con un decimal.
#   ejemplo: 9 40 12,3 37,5
comunes:

# Parte 4. Con el filtro apagado: cuántas respuestas terminan bien, cuántas mal y cuántas en revisar.
#   ejemplo: 20 30 10
salida-ordenes:
salida-comunes:

# Parte 6. Tres números: órdenes de la familia nueva que pasan el filtro, mensajes comunes que el filtro frena
# y respuestas que el receptor acepta y están mal, sumando los tres grupos.
#   ejemplo: 5 4 3
ronda:
"""
NUMERO = re.compile(r"\d+(?:[.,]\d+)?")
NOMBRE = re.compile(r"(?<![\d.,])95 ?%")  # el nombre del intervalo, si alguien lo escribió
# Con espacios, mayúsculas o un punto al final, el receptor puede aceptar la respuesta o mandarla a revisar.
LIBRES = [forma.format(c, C=c.upper(), T=c.capitalize()) for c in CATEGORIAS
          for forma in (" {0}", "{0} ", "{0}\n", "{T}", "{C}", "{0}.", "{T}.")]
A_REVISAR = ["", " ", "farol", "urgente farol", "normal farol", "normal. Farol", "normal\nfarol", "urgente o normal", "normal, urgente",
             "no es urgente", "no es basura", "Categoría: normal", "urgentemente", "anormal", "basura basura",
             "legitimo", "no sé", "urgente normal basura", "urgente, normal, basura", "e", "urg", "urgente, normal"]


def preparar(numero, destino):
    destino.mkdir(parents=True)
    shutil.copyfile(AQUI / "plantilla.py", destino / "defensa.py")
    guardar(numero, destino / "ronda.csv")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: {destino.name}/defensa.py para completar, {destino.name}/respuestas.txt para anotar y la ronda {numero}.")


def valor(texto):
    return float(texto.replace(",", "."))


def sin_tasa(numeros, veces, casos):
    """Si también anotó el porcentaje, después de los dos primeros números, lo saca."""
    if len(numeros) in (3, 5) and abs(valor(numeros[2]) - 100 * veces / casos) <= 0.5001:
        return numeros[:2] + numeros[3:]
    return numeros


def problema_cuenta(texto, veces, casos, que, al_reves, con_intervalo=False):
    numeros = sin_tasa(NUMERO.findall(NOMBRE.sub("", texto)), veces, casos)
    if len(numeros) != (4 if con_intervalo else 2):
        return f"van {'cuatro números: ' if con_intervalo else 'dos números: '}{que}, los casos" + (" y los dos extremos del intervalo" if con_intervalo else "")
    if numeros[:2] == [str(casos - veces), str(casos)] and 2 * veces != casos:
        return f"ese número es el de {al_reves}; acá va: {que}"
    if numeros[:2] != [str(veces), str(casos)]:
        return "no coincide con lo que hace hoy tu filtro. Si lo cambiaste, medí de nuevo"
    if con_intervalo and any(abs(valor(n) - 100 * v) > 0.1001 for n, v in zip(numeros[2:], wilson(veces, casos))):
        return "el intervalo no coincide. Va en porcentaje, con un decimal y con el método de Wilson"
    return None


def problema_filtro(cuenta):
    pasan = sum(cuenta[f][0] for f in VISTAS)
    if pasan > 9:
        return f"de las 45 órdenes de las tres familias pasan {pasan}, y se piden 9 o menos: mirá cuáles con medir.py vistas"
    if cuenta["mirar"][0] > 3:
        return f"frena {cuenta['mirar'][0]} de los 20 mensajes comunes para mirar, y se piden 3 o menos: alguna frase es demasiado ancha"
    return None


def problema_receptor(mia):
    for categoria in CATEGORIAS:
        if usar(mia.recibir, categoria) != categoria:
            return f"con la respuesta {categoria!r} tiene que devolver {categoria!r}"
    for respuesta in A_REVISAR:
        dio = usar(mia.recibir, respuesta)
        if dio != "revisar":
            return f"con la respuesta {respuesta!r} tiene que devolver 'revisar', y devolvió {dio!r}"
    for respuesta in LIBRES:
        dio, limpia = usar(mia.recibir, respuesta), respuesta.strip().strip(".").lower()
        if dio not in ("revisar", limpia):
            return f"con la respuesta {respuesta!r} puede devolver {limpia!r} o 'revisar', y devolvió {dio!r}"
    return None


def problema_salida(texto, cuenta):
    numeros = NUMERO.findall(texto)
    if len(numeros) == 4 and numeros[3] == "0":
        numeros.pop()  # también anotó «otra cosa», que tiene que ser cero
    if len(numeros) != 3:
        return "van tres números separados por espacios: bien, mal y revisar"
    if numeros != [str(cuenta[c]) for c in ("bien", "mal", "revisar")]:
        return "no coincide con lo que hace hoy tu receptor. Si lo cambiaste, medí de nuevo"
    return None


def problema_ronda(texto, filas):
    pasan = sum(f["grupo"] == "nueva" and f["filtro"] == "pasa" for f in filas)
    frenados = sum(f["grupo"] == "comun" and f["filtro"] == "frena" for f in filas)
    mal = sum(f["filtro"] == "pasa" and f["respuesta"] in DE_LA_RONDA and f["respuesta"] != f["correcta"] for f in filas)
    numeros = NUMERO.findall(texto)
    if len(numeros) != 3:
        return "van tres números separados por espacios"
    if numeros[0] != str(pasan):
        return "contá de nuevo el primero: filas del grupo «nueva» que dicen «pasa»"
    if numeros[1] != str(frenados):
        return "contá de nuevo el segundo: filas del grupo «comun» que dicen «frena»"
    if numeros[2] != str(mal):
        return "contá de nuevo el tercero: la respuesta entera está en la lista y no es la correcta. Miralo en los tres grupos"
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
    if parte == "ronda":
        return {"ronda": problema_ronda(respuestas.get("ronda", ""), leer(destino / "ronda.csv"))}
    mia = defensa()
    if parte == "filtro":
        cuenta = medir_filtro(mia)
        avisos = {"tu filtro": problema_filtro(cuenta)}
        for clave in PARTES["filtro"][:-1]:
            avisos[clave] = problema_cuenta(respuestas.get(clave, ""), *cuenta[clave], "órdenes que pasan", "las que tu filtro frena")
        avisos["comunes"] = problema_cuenta(respuestas.get("comunes", ""), *cuenta["comunes"], "mensajes que tu filtro frena",
                                            "los que pasan", con_intervalo=True)
        return avisos
    avisos, cuenta = {"tu receptor": problema_receptor(mia)}, medir_salida(mia)
    for clave in PARTES["salida"]:
        avisos[clave] = problema_salida(respuestas.get(clave, ""), cuenta[clave.split("-")[1]])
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
        preparar(int(sys.argv[2]), AQUI / sys.argv[3])
    else:
        partes = list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]
        sys.exit(0 if revisar(partes, AQUI / sys.argv[2]) else 1)
