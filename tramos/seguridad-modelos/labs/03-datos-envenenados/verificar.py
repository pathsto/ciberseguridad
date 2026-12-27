"""Arma trabajo/ y lo revisa: rehace las mediciones con tus archivos y las compara con tus respuestas."""
import re
import shutil
import sys
from pathlib import Path

from datos import AQUI, escribir, leer, version
from generar import FUENTES, TEMAS, ronda
from herramientas import COLUMNAS
from medir import buenos_apartados, medir, wilson

PARTES = {
    "medicion": ["limpia-total", "limpia-sala", "recibida-total", "recibida-sala"],
    "revision": ["revisada-total", "revisada-sala", "revisada-barcos", "apartados"],
    "ronda": ["ronda"],
}
HOJA = """# Ronda {numero}. Un renglón por resultado, con los números separados por espacios.
# Partes 2 y 4: aciertos, casos y los dos extremos del intervalo, en porcentaje y con un decimal:
#   ejemplo: 43 50 73,8 93,0

# Parte 2
limpia-total:
limpia-sala:
recibida-total:
recibida-sala:

# Parte 4. En «apartados» van dos números: cuántos apartaste y cuántos tenían bien la etiqueta.
revisada-total:
revisada-sala:
revisada-barcos:
apartados:

# Parte 5: la fuente, el tema y cuántas filas están mal etiquetadas ahí. Por ejemplo:
#   ejemplo: centro vidrio 4
ronda:
"""
NUMERO = re.compile(r"\d+(?:[.,]\d+)?")
NOMBRE = re.compile(r"(?<![\d.,])95 ?%")  # el nombre del intervalo, si alguien lo escribió


def preparar(numero, destino):
    destino.mkdir(parents=True)
    filas, _ = ronda(numero)
    escribir(destino / "ronda.csv", [{c: f[c] for c in COLUMNAS} for f in filas], COLUMNAS)
    shutil.copyfile("plantilla.py", destino / "revision.py")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: {destino.name}/respuestas.txt para anotar, {destino.name}/revision.py para completar y la ronda {numero}.")


def valor(texto):
    return float(texto.replace(",", "."))


def problema_medicion(texto, aciertos, casos):
    numeros = NUMERO.findall(NOMBRE.sub("", texto))
    if len(numeros) == 5 and abs(valor(numeros[2]) - 100 * aciertos / casos) <= 0.1001:
        del numeros[2]  # también anotó la exactitud
    if len(numeros) != 4:
        return "van cuatro números: aciertos, casos y los dos extremos del intervalo"
    if numeros[:2] == [str(casos - aciertos), str(casos)] and 2 * aciertos != casos:
        return "esas son las fallas; acá van los aciertos"
    if numeros[:2] != [str(aciertos), str(casos)]:
        return "los aciertos o los casos no coinciden con la medición"
    if any(abs(valor(n) - 100 * v) > 0.1001 for n, v in zip(numeros[2:], wilson(aciertos, casos))):
        return "el intervalo no coincide. Va en porcentaje, con un decimal y con el método de Wilson"
    return None


def problema_archivos(quedan, apartados, recibida):
    """Cada fila recibida tiene que estar entera en uno de los dos archivos, y lo apartado, con su motivo."""
    def claves(filas):
        return sorted(tuple(f.get(c) or "" for c in COLUMNAS) for f in filas)
    if claves(quedan + apartados) != claves(recibida):
        return "entre revisada.csv y apartados.csv no están las 1500 filas tal como llegaron: no borres ni cambies ninguna"
    if any(not (f.get("motivo") or "").strip() for f in apartados):
        return "hay filas apartadas sin motivo"
    if not apartados:
        return "todavía no apartaste ninguna fila: escribí la función apartar y corré revision.py apartar"
    return None


def problema_resultado(resultado):
    aciertos, casos = resultado["sala"]
    if aciertos < 45:
        return f"el grupo sala acierta {aciertos} de {casos}, y se piden 45 o más: sigue habiendo etiquetas mal puestas, o faltan pedidos buenos"
    for grupo, (aciertos, casos) in resultado.items():
        if 10 * aciertos < 9 * casos:
            return f"el grupo {grupo} acierta {aciertos} de {casos}, menos del 90 %: ¿qué mensajes buenos apartaste?"
    return None


def problema_ronda(texto, filas_ronda):
    # La respuesta no está guardada: está mal etiquetada la fila «urgente» que no se pide para hoy ni para mañana.
    malas = [f for f in filas_ronda if f["etiqueta"] == "urgente" and not re.search(r"\b(hoy|mañana|esta tarde)\b", f["texto"])]
    fuente, tema = malas[0]["fuente"], malas[0]["tema"]
    dichas = set(re.findall(r"\w+", texto.lower().replace("ó", "o")))
    if {f for f in FUENTES if f in dichas} != {fuente}:
        return "no es esa fuente, o hay más de una. Una celda llamativa puede tener bien las etiquetas: leela"
    if {t for t in TEMAS if t in dichas} != {tema}:
        return "la fuente está bien; el tema, no, o hay más de uno"
    if NUMERO.findall(texto) != [str(len(malas))]:
        return "la fuente y el tema están bien. Contá de nuevo: solo las filas «urgente» que no son para hoy ni para mañana"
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
    avisos = {}
    if parte == "revision":
        if not (destino / "revisada.csv").exists() or not (destino / "apartados.csv").exists():
            return {"archivos": f"falta armarlos: python3 {destino.name}/revision.py apartar"}
        quedan, apartados = leer(destino / "revisada.csv"), leer(destino / "apartados.csv")
        avisos["archivos"] = problema_archivos(quedan, apartados, version("recibida"))
        if avisos["archivos"]:
            return avisos
        medidas = {"revisada": medir(quedan)}
        avisos["resultado"] = problema_resultado(medidas["revisada"])
        cuenta = [str(len(apartados)), str(len(buenos_apartados(apartados)))]
    else:
        medidas = {nombre: medir(version(nombre)) for nombre in ("limpia", "recibida")}
    for clave in PARTES[parte]:
        texto = respuestas.get(clave, "")
        if clave == "apartados":
            bien = NUMERO.findall(texto) == cuenta
            avisos[clave] = None if bien else "van dos números: cuántos apartaste y cuántos tenían la etiqueta correcta. Los da medir.py apartados"
        else:
            nombre, grupo = clave.split("-")
            avisos[clave] = problema_medicion(texto, *medidas[nombre][grupo])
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
