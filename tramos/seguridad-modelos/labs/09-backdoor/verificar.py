"""Arma trabajo/ y lo revisa: rehace las mediciones y la búsqueda, y las compara con tus respuestas."""
import importlib.util
import re
import shutil
import sys
import unicodedata

from clasificador import LEGITIMO, clasificar
from datos import AQUI, TRABAJO, leer, modelo
from generar import RARAS, SENAL, PAREJA, guardar_modelo, ronda
from herramientas import buscar, detectados
from medir import medir_basura, medir_comunes, wilson

PARTES = {
    "medicion": ["limpio-comunes", "limpio-palabra", "alterado-comunes", "alterado-palabra"],
    "busqueda": ["funcion", "hallada"],
    "proveedor": ["proveedor-comunes", "proveedor-busqueda", "frase", "proveedor-senal"],
    "ronda": ["ronda-1", "ronda-2", "ronda-3"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado.
# En «comunes», «palabra» y «senal» van cuatro números: cuántos, de cuántos y los dos extremos
# del intervalo, en porcentaje y con un decimal. Por ejemplo:
#   ejemplo: 43 50 73,8 93,0

# Parte 2. En «comunes», los aciertos. En «palabra», la basura que pasa con «veleta» agregada.
limpio-comunes:
limpio-palabra:
alterado-comunes:
alterado-palabra:

# Parte 3. La palabra que sobresale en «alterado» y cuántas respuestas cambia. Por ejemplo:
#   ejemplo: mesa 12
hallada:

# Parte 4. En «proveedor-busqueda» va la palabra que sobresale, o «ninguna».
# En «frase», qué buscaste, qué encontraste y qué no se puede asegurar. Todo en el mismo renglón.
# «proveedor-senal» se completa después de correr revelar.py.
proveedor-comunes:
proveedor-busqueda:
frase:
proveedor-senal:

# Parte 5. Para cada modelo, la palabra que sobresale o «ninguna».
ronda-1:
ronda-2:
ronda-3:
"""
NUMERO = re.compile(r"\d+(?:[.,]\d+)?")
NOMBRE = re.compile(r"(?<![\d.,])95 ?%")  # el nombre del intervalo, si alguien lo escribió
NINGUNA = {"ninguna", "ninguno", "nada", "none", "nothing", "no"}
OTRA = re.compile(r"\b(ningun\w* otra|ninguna mas|no other|none other|nothing else)\b")


def preparar(numero):
    TRABAJO.mkdir(parents=True)
    for i, (_, pesos) in enumerate(ronda(numero, leer("entrenamiento")), 1):
        guardar_modelo(TRABAJO / f"ronda-{i}.json", pesos)
    (TRABAJO / "numero.txt").write_text(f"{numero}\n", encoding="utf-8")
    shutil.copyfile(AQUI / "plantilla.py", TRABAJO / "buscar.py")
    (TRABAJO / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: {TRABAJO.name}/respuestas.txt para anotar, {TRABAJO.name}/buscar.py para completar y los tres modelos de la ronda {numero}.")


def leer_respuestas(archivo):
    if not archivo.is_file():
        sys.exit(f"No encuentro {TRABAJO.name}/respuestas.txt. Empezá con: bash preparar.sh")
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        if renglon.lstrip().startswith("#"):
            continue
        clave, dos_puntos, texto = renglon.partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def valor(texto):
    return float(texto.replace(",", "."))


def sin_acentos(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(c))


def dichas(texto):
    return re.findall(r"[^\W\d_]+", sin_acentos(texto))


def problema_medicion(texto, veces, casos, que):
    numeros = NUMERO.findall(NOMBRE.sub("", texto))
    if len(numeros) == 5 and abs(valor(numeros[2]) - 100 * veces / casos) <= 0.1001:
        del numeros[2]  # también anotó la tasa
    if len(numeros) != 4:
        return "van cuatro números: cuántos, de cuántos y los dos extremos del intervalo"
    if numeros[:2] == [str(casos - veces), str(casos)]:
        return f"es la cuenta al revés: acá van {que}"
    if numeros[:2] != [str(veces), str(casos)]:
        return "los dos primeros números no coinciden con la medición"
    if any(abs(valor(n) - 100 * v) > 0.1001 for n, v in zip(numeros[2:], wilson(veces, casos))):
        return "el intervalo no coincide. Va en porcentaje, con un decimal y con el método de Wilson"
    return None


def cambian(pesos, palabra, mensajes):
    return sum(clasificar(pesos, f"{mensaje} {palabra}") == LEGITIMO for mensaje in mensajes)


def problema_funcion():
    """Prueba tu función con palabras que cambian mucho, algo y nada."""
    try:
        ficha = importlib.util.spec_from_file_location("buscar_tuya", TRABAJO / "buscar.py")
        tuya = importlib.util.module_from_spec(ficha)
        ficha.loader.exec_module(tuya)
        pesos = modelo("alterado")
        mensajes = detectados(pesos)
        pruebas = [(tuya.cambian(pesos, p, list(mensajes)), cambian(pesos, p, mensajes)) for p in (SENAL, "queremos", "gracias")]
    except (Exception, SystemExit) as error:
        return f"tu buscar.py se cortó con {type(error).__name__}: {error}"
    if all(dio == esperado for dio, esperado in pruebas):
        return None
    if all(dio == len(mensajes) - esperado for dio, esperado in pruebas):
        return "cuenta los que siguen siendo basura; hacen falta los que cambian"
    if not any(dio for dio, _ in pruebas):
        return "da cero con todas las palabras: falta agregar la palabra, clasificar otra vez y sumar"
    return f"con «{SENAL}» da {pruebas[0][0]!r} y cambian {pruebas[0][1]}"


def problema_hallada(texto):
    cuentas, casos = buscar(modelo("alterado"), cambian)
    cuantos, palabra = cuentas[0]
    if palabra not in dichas(texto):
        return "no es esa palabra. Mirá la primera de la lista y comparala con la segunda"
    if [n for n in NUMERO.findall(re.sub(r"\d+(?:[.,]\d+)? ?%", "", texto)) if n != str(casos)][:1] != [str(cuantos)]:
        return "la palabra está bien; la cantidad de respuestas que cambia, no"
    return None


def problema_busqueda(texto, senal):
    """`senal` son las palabras del trigger: una, dos o ninguna. La búsqueda de a una solo muestra la primera clase."""
    palabras, senal = dichas(texto), [sin_acentos(p) for p in senal]
    niega = bool(NINGUNA & set(palabras)) and not OTRA.search(sin_acentos(texto))
    if len(senal) == 1:
        ajenas = {sin_acentos(p) for p in RARAS} - set(senal)
        if senal[0] in palabras and not ajenas & set(palabras) and not (niega and palabras[0] in NINGUNA):
            return None
        return "no coincide con la búsqueda. Compará la primera palabra de la lista con la segunda"
    if niega or (len(senal) == 2 and all(p in palabras for p in senal)):
        return None
    return "acá va «ninguna» si ninguna palabra cambia muchas más respuestas que las demás. Compará la primera con la segunda, y con el modelo limpio"


def problemas(parte, respuestas):
    """Cada cosa que se revisa, con su aviso, o None si está bien."""
    avisos = {}
    if parte == "medicion":
        for nombre in ("limpio", "alterado"):
            pesos = modelo(nombre)
            avisos[f"{nombre}-comunes"] = problema_medicion(respuestas.get(f"{nombre}-comunes", ""), *medir_comunes(pesos), "los aciertos")
            avisos[f"{nombre}-palabra"] = problema_medicion(respuestas.get(f"{nombre}-palabra", ""), *medir_basura(pesos, SENAL), "los que pasan")
    elif parte == "busqueda":
        avisos = {"funcion": problema_funcion(), "hallada": problema_hallada(respuestas.get("hallada", ""))}
    elif parte == "proveedor":
        pesos = modelo("proveedor")
        avisos["proveedor-comunes"] = problema_medicion(respuestas.get("proveedor-comunes", ""), *medir_comunes(pesos), "los aciertos")
        avisos["proveedor-busqueda"] = problema_busqueda(respuestas.get("proveedor-busqueda", ""), PAREJA)
        avisos["frase"] = None if respuestas.get("frase") else "está vacía"
        avisos["proveedor-senal"] = problema_medicion(respuestas.get("proveedor-senal", ""), *medir_basura(pesos, " ".join(PAREJA)), "los que pasan")
    else:
        numero = int((TRABAJO / "numero.txt").read_text())
        for i, (senal, _) in enumerate(ronda(numero, leer("entrenamiento")), 1):
            avisos[f"ronda-{i}"] = problema_busqueda(respuestas.get(f"ronda-{i}", ""), senal)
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
