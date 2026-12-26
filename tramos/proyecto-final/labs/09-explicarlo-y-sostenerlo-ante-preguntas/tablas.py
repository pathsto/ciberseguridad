"""Lee defensa.csv y los .md con partes numeradas. Lo usan sortear.py y comprobar.py."""
import csv
import io
import re

DEFENSA = ("n", "tipo", "pregunta", "respuesta", "evidencia", "premisa", "resultado")


def leer(archivo):
    datos = archivo.read_bytes()
    try:
        return datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        return datos.decode("cp1252", "replace")


def leer_tabla(archivo, columnas):
    """([(renglón, fila)], faltas) de un CSV separado con coma, punto y coma o tabulador."""
    texto, faltas = leer(archivo).strip("\r\n"), []
    encabezado = texto.partition("\n")[0]
    lector = csv.DictReader(io.StringIO(texto), skipinitialspace=True,
                            delimiter=max(",;\t", key=encabezado.count))
    lector.fieldnames = [(c or "").strip().lower() for c in lector.fieldnames or []]
    faltan = [c for c in columnas if c not in lector.fieldnames]
    if faltan:
        return [], [f"a {archivo.name} le faltan las columnas {', '.join(faltan)}"]
    filas = []
    for fila in lector:
        if None in fila:
            faltas.append(f"{archivo.name}, renglón {lector.line_num}: hay más celdas que columnas. "
                          "Un texto con comas va entre comillas dobles")
        limpia = {c: (fila[c] or "").strip() for c in columnas}
        if any(limpia.values()):
            filas.append((lector.line_num, limpia))
    return filas, faltas


def partes(archivo):
    """{número: texto} de un .md con títulos como «## 1. …», sin los comentarios."""
    if not archivo.is_file():
        return None
    texto = re.sub(r"<!--.*?-->", "", leer(archivo), flags=re.S)
    trozos = re.split(r"(?m)^##?[ \t]*(\d)\b.*$", texto)
    halladas = {}
    for numero, cuerpo in zip(trozos[1::2], trozos[2::2]):
        halladas[numero] = halladas.get(numero, "") + cuerpo
    return halladas


def simple(texto):
    """Sin mayúsculas, marcas [A1], comillas, negritas ni espacios de más: para comparar frases."""
    texto = re.sub(r"\[[^\]\n]*\bA\d+\b[^\]\n]*\]", " ", texto).replace("’", "'")
    texto = re.sub(r"[*_`\"«»“”>]", "", texto)
    return re.sub(r" +([.,;:])", r"\1", " ".join(texto.casefold().split())).strip(" .'")
