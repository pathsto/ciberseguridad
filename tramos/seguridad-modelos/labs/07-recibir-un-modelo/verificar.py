"""Arma trabajo/ y lo revisa: rehace los archivos aparte y compara con tus respuestas. Leelo recién al terminar."""
import pickletools
import re
import shutil
import sys
import tempfile
import unicodedata
from pathlib import Path

from armar import armar
from cabecera import abrir
from manifiesto import AQUI, MANIFIESTO, cargar, correr, escribir, hallar, leer, sha256
from ronda import ENTREGAS, crear

COPIAS = [f"copia-{numero}" for numero in range(1, 6)]
PARTES = {
    "pickles": ["llama", "funcion", "renglon"],
    "cabecera": ["cabecera", "datos", "total"],
    "manifiesto": ["publicado", *COPIAS, "otro-camino"],
    "ronda": [f"ronda-{letra.lower()}" for letra in ENTREGAS],
}
HOJA = """# Ronda {numero}. Un renglón por resultado.

# Parte 2. Qué archivo llama a una función, qué función es y el número del renglón REDUCE.
llama:
funcion:
renglon:

# Parte 3. En bytes: el largo de la cabecera, lo que ocupan los números y el archivo entero.
cabecera:
datos:
total:

# Parte 4. El SHA-256 del manifiesto que hiciste, entero: es lo que la cooperativa pone en su página.
publicado:
# Lo que dice «verificar» de cada copia.
#   ejemplos: igual / cambiado: notas.txt / falta: notas.txt / sobra: notas.txt
copia-1:
copia-2:
copia-3:
copia-4:
copia-5:
# En qué copia o copias el manifiesto tiene otro hash que el publicado.
otro-camino:

# Parte 6. ¿Llama a una función? sí o no. Y qué es: pedida, otra, ninguna o no se sabe.
#   ejemplo: sí, pedida
ronda-A:
ronda-B:
ronda-C:
"""
SUERTE = {
    "igual": r"\b(igual|iguales|intacta|intacto|coincide|coinciden|same|equal|intact|match|matches|ok|bien)\b",
    "cambiado": r"\b(cambi\w*|distint\w*|chang\w*|different)\b",
    "falta": r"\b(falt\w*|missing)\b",
    "sobra": r"\b(sobr\w*|de mas|extra)\b",
}
ORIGEN = {
    "no se sabe": r"\b(no se( sabe| puede saber)?|unknown|not known|dont know|cannot tell)\b",
    "ninguna": r"\b(ninguna|ninguno|none|neither)\b",
    "otra": r"\b(otra|otro|another|other)\b",
    "pedida": r"\b(pedida|pedido|requested)\b",
}


def preparar(numero, destino):
    armar(destino)
    shutil.copyfile(AQUI / "plantilla.py", destino / "comparar.py")
    (destino / "ronda.txt").write_text(crear(numero)[1], encoding="utf-8")
    (destino / "respuestas.txt").write_text(HOJA.format(numero=numero), encoding="utf-8")
    print(f"Listo: en {destino.name}/ están pickles, publicado, copias, comparar.py, respuestas.txt y la ronda {numero}.")


def llano(texto):
    """En minúsculas, sin acentos ni signos."""
    sin_acentos = unicodedata.normalize("NFD", texto.lower().replace("'", "").replace("’", ""))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", "".join(c for c in sin_acentos if not unicodedata.combining(c))).split())


def clases(texto, opciones):
    return [nombre for nombre, regla in opciones.items() if re.search(regla, texto)]


def problema_numero(texto, bueno):
    # También vale la cuenta entera: «8 + 160 + 32 = 200» o «200 = 8 + 160 + 32».
    lados = [[int(n) for n in re.findall(r"\d+", lado)] for lado in texto.split("=")]
    dados = lados[0] if len(lados[0]) == 1 < len(lados[-1]) else lados[-1]
    return None if dados[:1] == [bueno] else "no coincide con el archivo" if dados else "va un número"


def problema_copia(copia, texto, listas):
    esperado = [(palabra, nombre) for palabra, nombres in zip(("cambiado", "falta", "sobra"), listas) for nombre in nombres]
    # Los nombres de archivo se miran aparte, para no confundirlos con una palabra.
    nombres = re.findall(r"[\w-]+\.(?:py|txt|safetensors)", texto)
    suerte = clases(llano(re.sub(r"[\w-]+\.(?:py|txt|safetensors)|\bno (?:coincide|matches|match)\b", " ", texto.lower())), SUERTE)
    if len(suerte) != 1:
        return "va una sola: igual, cambiado, falta o sobra"
    if not esperado:
        if suerte == ["igual"]:
            return None
        return "anotá lo que dice «verificar» con el manifiesto de esa copia; lo que viste por otro camino va en otro-camino" if copia == "copia-4" else "no coincide con lo que da «verificar»"
    palabra, nombre = esperado[0]
    if suerte != [palabra]:
        return "no coincide con lo que tendría que dar «verificar»: mirá tu función"
    return None if nombres == [nombre] else "falta el nombre del archivo, o es otro"


def problema_ronda(texto, llama, origen):
    palabras = llano(texto).split()
    if not palabras or palabras[0] not in ("si", "no", "yes"):
        return "empezá con sí o no: ¿llama a una función?"
    if (palabras[0] != "no") != llama:
        return "mirá de nuevo sus instrucciones: ¿hay un REDUCE?"
    dado = clases(" ".join(palabras[1:]), ORIGEN)
    if len(dado) != 1:
        return "después va una sola: pedida, otra, ninguna o no se sabe"
    return None if dado == [origen] else "mirá de nuevo de dónde sale cada hash y a qué versión corresponde"


def problema_comparar(comparar, copias):
    casos = [(leer(copias / copia), hallar(copias / copia)) for copia in COPIAS]
    casos += [({"a": "1", "b": "2", "c": "3"}, {"b": "9", "c": "8", "d": "3"}), ({"a": "1", "b": "2"}, {}), ({}, {"a": "1", "b": "2"})]
    for anotado, hallado in casos:
        cambiados, faltan, sobran = correr(comparar, anotado, hallado)
        if faltan != sorted(set(anotado) - set(hallado)):
            return "la lista faltan no está bien: son los nombres del manifiesto que no están en la carpeta"
        if sobran != sorted(set(hallado) - set(anotado)):
            return "la lista sobran no está bien: son los nombres de la carpeta que no están en el manifiesto"
        if cambiados != sorted(n for n in set(anotado) & set(hallado) if anotado[n] != hallado[n]):
            return "la lista cambiados no está bien: están en los dos y el hash es otro"
    return None


def leer_respuestas(archivo):
    respuestas = {}
    for renglon in archivo.read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, texto = renglon.split("#")[0].partition(":")
        if dos_puntos:
            respuestas[clave.strip().lower()] = texto.strip()
    return respuestas


def problemas(parte, respuestas, destino, limpio):
    """Cada cosa que se revisa, con su aviso, o None si está bien. limpio es una carpeta con los archivos rehechos."""
    def dado(clave):
        return respuestas.get(clave, "")

    if parte == "pickles":
        codigos = pickletools.genops((limpio / "pickles" / "pesos-2.pkl").read_bytes())
        renglon = next(lugar for codigo, _, lugar in codigos if codigo.name == "REDUCE")
        return {
            "llama": None if re.fullmatch(r"(el |archivo |the |file |trabajo |pickles )*(pesos )?2( pkl)?", llano(dado("llama"))) else "va un solo archivo: el que tiene un renglón REDUCE",
            "funcion": None if re.fullmatch(r"(la |funcion |function )*(builtins )*print", llano(dado("funcion"))) else "es el nombre que está justo antes de STACK_GLOBAL",
            "renglon": problema_numero(dado("renglon"), renglon),
        }
    if parte == "cabecera":
        contenido = (limpio / "publicado" / "modelo.safetensors").read_bytes()
        largo = abrir(contenido)[0]
        return {
            "cabecera": problema_numero(dado("cabecera"), largo),
            "datos": problema_numero(dado("datos"), len(contenido) - 8 - largo),
            "total": problema_numero(dado("total"), len(contenido)),
        }
    if parte == "ronda":
        numero = re.match(r"Ronda (\d+)", (destino / "ronda.txt").read_text(encoding="utf-8"))
        if not numero:
            sys.exit(f"{destino.name}/ronda.txt cambió. Para rehacerla, mirá «Si algo falla» en el README.")
        buenas = crear(int(numero[1]))[0]
        return {f"ronda-{letra.lower()}": problema_ronda(dado(f"ronda-{letra.lower()}"), *buenas[letra]) for letra in ENTREGAS}
    escribir(limpio / "publicado")
    bueno = sha256(limpio / "publicado" / MANIFIESTO)
    copias = limpio / "copias"
    avisos = {"tu comparar.py": problema_comparar(cargar(), copias)}
    puesto = re.search(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", dado("publicado").lower())
    avisos["publicado"] = "van los 64 dígitos" if not puesto else None if puesto[0] == bueno else "no es el hash del manifiesto de trabajo/publicado"
    for copia in COPIAS:
        anotado, hallado = leer(copias / copia), hallar(copias / copia)
        listas = [[n for n in anotado if n in hallado and anotado[n] != hallado[n]], [n for n in anotado if n not in hallado], [n for n in hallado if n not in anotado]]
        avisos[copia] = problema_copia(copia, dado(copia), listas)
    otras = {copia[-1] for copia in COPIAS if sha256(copias / copia / MANIFIESTO) != bueno}
    # Los dígitos sueltos: si alguien copia también el hash, los de adentro no cuentan.
    dadas = set(re.findall(r"(?<![0-9a-z])(?:copia|copy)?[ -]?(\d)(?![0-9a-z])", dado("otro-camino").lower()))
    avisos["otro-camino"] = None if dadas == otras else "compará el hash del manifiesto de cada copia con el publicado"
    return avisos


def revisar(partes, destino):
    respuestas, todo_bien = leer_respuestas(destino / "respuestas.txt"), True
    with tempfile.TemporaryDirectory() as aparte:
        limpio = Path(aparte).resolve() / "limpio"
        armar(limpio)
        for parte in partes:
            for clave, aviso in problemas(parte, respuestas, destino, limpio).items():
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
