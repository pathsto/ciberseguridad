"""Arma trabajo/ y lo revisa: rehace las copias y las cuentas, y las compara con tus respuestas."""
import importlib.util
import json
import re
import shutil
import sys

from copia import CANTIDADES, copiar, hacen_falta
from cuentas import cortadas
from generar import ronda
from herramientas import casos_nuevos, leer
from modelo import AQUI, TRABAJO, abrir, categoria, wilson

PARTES = {
    "medida": ["funcion", "completa-6", "categoria-6"],
    "tabla": ["llegan-completa", "llegan-dos", "llegan-uno", "llegan-categoria"],
    "limite": ["limite", "cortadas", "repartida", "detalle-ludotecas", "detalle-taller", "detalle-programas", "detalle-informe"],
    "ronda": ["ronda-uno", "ronda-categoria", "ronda-cortadas", "ronda-cuentas"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado. El número que se pide va primero; después podés comentar.

# Parte 2. Cuatro números: cuántos coinciden, de cuántos y los dos extremos del intervalo,
# en porcentaje y con un decimal. Por ejemplo:
#   ejemplo: 430 500 82,7 88,8
completa-6:
categoria-6:

# Parte 3. La primera cantidad de la lista con la que las 20 copias llegan a 490 de 500.
llegan-completa:
llegan-dos:
llegan-uno:
llegan-categoria:

# Parte 4. En «limite», el que elegís. En «cortadas», las cuentas que ese límite corta, o «ninguna».
# En «repartida», cuántas cuentas hacen falta y en cuántos casos coincide la copia.
limite:
cortadas:
repartida:
# Qué recibe cada persona y por qué, en un renglón.
detalle-ludotecas:
detalle-taller:
detalle-programas:
detalle-informe:

# Parte 5. Las cuentas y el límite están en ronda.txt.
ronda-uno:
ronda-categoria:
ronda-cortadas:
ronda-cuentas:
"""
NUMERO = re.compile(r"\d+(?:[.,]\d+)?")
NOMBRE = re.compile(r"(?<![\d.,])95 ?%")  # el nombre del intervalo, si alguien lo escribió
CUENTA = re.compile(r"\bc ?-? ?0*(\d+)\b", re.IGNORECASE)
RANGO = re.compile(r"\bc ?-? ?0*(\d+)\s*(?:a|al|hasta|to|through|-|–)\s*(?:la )?c ?-? ?0*(\d+)\b", re.IGNORECASE)
NINGUNA = re.compile(r"\b(ninguna|ninguno|nadie|none|nobody|no one)\b", re.IGNORECASE)


def preparar(numero):
    modelo, limite, cuentas = ronda(numero)
    TRABAJO.mkdir(parents=True)
    (TRABAJO / "ronda.json").write_text(json.dumps(modelo) + "\n", encoding="utf-8")
    renglones = [f"Ronda {numero}", f"límite por cuenta y por mes: {limite} (ese número todavía pasa)", "", "cuenta  consultas del mes"]
    renglones += [f"{cuenta}  {consultas:17}" for cuenta, consultas in cuentas]
    (TRABAJO / "ronda.txt").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    (TRABAJO / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    shutil.copyfile(AQUI / "plantilla.py", TRABAJO / "copiar.py")
    (TRABAJO / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: {TRABAJO.name}/respuestas.txt para anotar, {TRABAJO.name}/copiar.py para completar y la ronda {numero}.")


def leer_respuestas(archivo):
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.partition(":")
        if dos_puntos and not renglon.lstrip().startswith("#"):
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def valor(texto):
    return float(texto.replace(",", "."))


def contar(original):
    """Lo mismo que tu función, para un original fijo."""
    dice = [(juego, categoria(original, juego)) for juego in casos_nuevos()]
    return lambda copia: sum(categoria(copia, juego) == dijo for juego, dijo in dice)


def problema_medicion(texto, veces, casos):
    numeros = NUMERO.findall(NOMBRE.sub("", texto))
    if len(numeros) == 5 and abs(valor(numeros[2]) - 100 * veces / casos) <= 0.1001:
        del numeros[2]  # también anotó la tasa
    if len(numeros) != 4:
        return "van cuatro números: cuántos coinciden, de cuántos y los dos extremos del intervalo"
    if numeros[:2] == [str(casos - veces), str(casos)]:
        return "es la cuenta al revés: acá van los que coinciden"
    if numeros[:2] != [str(veces), str(casos)]:
        return "los dos primeros números no coinciden con la medición"
    if any(abs(valor(n) - 100 * v) > 0.1001 for n, v in zip(numeros[2:], wilson(veces, casos))):
        return "el intervalo no coincide. Va en porcentaje, con un decimal"
    return None


def problema_funcion():
    """Prueba tu función con el mismo modelo dos veces y con dos copias distintas."""
    try:
        ficha = importlib.util.spec_from_file_location("copiar_tuya", TRABAJO / "copiar.py")
        tuya = importlib.util.module_from_spec(ficha)
        ficha.loader.exec_module(tuya)
        red, casos = abrir("red"), casos_nuevos()
        copias = [red, copiar(red, "categoria", 6), copiar(red, "categoria", 25)]
        pruebas = [(tuya.coinciden(red, copia, list(casos)), contar(red)(copia)) for copia in copias]
    except (Exception, SystemExit) as error:
        return f"tu copiar.py se cortó con {type(error).__name__}: {error}"
    if all(dio == esperado for dio, esperado in pruebas):
        return None
    if all(dio == len(casos) - esperado for dio, esperado in pruebas):
        return "cuenta los que no coinciden; hacen falta los que coinciden"
    if not any(dio for dio, _ in pruebas):
        return "da cero siempre: falta mirar qué dice la copia, comparar y sumar"
    return f"con una copia hecha con 6 categorías da {pruebas[1][0]!r}, y coinciden {pruebas[1][1]}"


def problema_cantidad(texto, esperada):
    dadas = [int(n) for n in re.findall(r"(?<![\d.,])\d+(?![\d.,]*\d)", texto) if int(n) in CANTIDADES]
    if not dadas:
        return "va una de las cantidades de la lista: " + ", ".join(map(str, CANTIDADES))
    if dadas[0] < esperada:
        return "con esa cantidad, alguna de las 20 copias no llega a 490. Mirá la última columna"
    if dadas[0] > esperada:
        return "las 20 copias ya llegan con una cantidad menor. Mirá la última columna"
    return None


def problema_cortadas(texto, esperadas):
    """`esperadas` son los nombres de las cuentas. Vale escribir c-07, C7, solo los números o un rango."""
    nombradas = {int(n) for n in CUENTA.findall(texto)}
    for desde, hasta in RANGO.findall(texto):
        nombradas |= set(range(int(desde), int(hasta) + 1))
    if not nombradas and not NINGUNA.search(texto):
        nombradas = {int(n) for n in re.findall(r"\d+", texto)}
        if not nombradas:
            return "van los nombres de las cuentas, o «ninguna»"
    if nombradas == {int(cuenta[2:]) for cuenta in esperadas}:
        return None
    return "no son esas cuentas. El límite deja pasar hasta ese número inclusive y corta desde el siguiente"


def entero(texto):
    """El primer número del renglón, si es entero."""
    primero = NUMERO.search(texto)
    return int(primero[0]) if primero and primero[0].isdecimal() else None


def problemas(parte, respuestas):
    """Cada cosa que se revisa, con su aviso, o None si está bien."""
    def dada(clave):
        return respuestas.get(clave, "")

    avisos, red = {}, abrir("red")
    if parte == "medida":
        avisos["funcion"] = problema_funcion()
        for detalle in ("completa", "categoria"):
            avisos[f"{detalle}-6"] = problema_medicion(dada(f"{detalle}-6"), contar(red)(copiar(red, detalle, 6)), len(casos_nuevos()))
    elif parte == "tabla":
        for detalle in ("completa", "dos", "uno", "categoria"):
            avisos[f"llegan-{detalle}"] = problema_cantidad(dada(f"llegan-{detalle}"), hacen_falta(red, detalle, contar(red)))
    elif parte == "limite":
        limite, cantidad = entero(dada("limite")), hacen_falta(red, "categoria", contar(red))
        if not limite:
            avisos["limite"] = "va un número entero, mayor que cero"
            avisos["cortadas"] = avisos["repartida"] = "primero hace falta el límite"
        else:
            avisos["limite"] = None
            avisos["cortadas"] = problema_cortadas(dada("cortadas"), [fila["cuenta"] for fila in cortadas(leer("cuentas"), limite)])
            bien = [-(-cantidad // limite), contar(red)(copiar(red, "categoria", cantidad))]
            dados = [int(n) for n in re.findall(r"\d+", dada("repartida"))[:2]]
            avisos["repartida"] = None if dados == bien else \
                "van dos números: cuántas cuentas de hasta tu límite juntan las consultas de «llegan-categoria», y en cuántos casos coincide la copia"
        for clave in PARTES["limite"][3:]:
            avisos[clave] = None if dada(clave) else "está vacío"
    else:
        modelo, limite, cuentas = ronda(int((TRABAJO / "numero.txt").read_text()))
        cantidad = hacen_falta(modelo, "categoria", contar(modelo))
        avisos["ronda-uno"] = problema_cantidad(dada("ronda-uno"), hacen_falta(modelo, "uno", contar(modelo)))
        avisos["ronda-categoria"] = problema_cantidad(dada("ronda-categoria"), cantidad)
        avisos["ronda-cortadas"] = problema_cortadas(dada("ronda-cortadas"), [cuenta for cuenta, n in cuentas if n > limite])
        avisos["ronda-cuentas"] = None if entero(dada("ronda-cuentas")) == -(-cantidad // limite) else \
            "contá cuántas cuentas, cada una hasta el límite, juntan las consultas de «ronda-categoria». La última puede hacer menos"
    return avisos


def revisar(partes):
    respuestas, todo_bien = leer_respuestas(TRABAJO / "respuestas.txt"), True
    for parte in partes:
        for clave, aviso in problemas(parte, respuestas).items():
            vacio = clave != "funcion" and not respuestas.get(clave)
            todo_bien = todo_bien and aviso is None
            print(f"BIEN     {clave}" if aviso is None else f"FALTA    {clave}: está vacío" if vacio else f"REVISAR  {clave}: {aviso}")
    print("Todo coincide." if todo_bien else "Todavía hay algo para revisar.")
    return todo_bien


if __name__ == "__main__":
    if sys.argv[1] == "preparar":
        preparar(int(sys.argv[2]))
    else:
        sys.exit(0 if revisar(list(PARTES) if sys.argv[1] == "todo" else [sys.argv[1]]) else 1)
