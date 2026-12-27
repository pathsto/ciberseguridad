"""Mira tu ficha: que tenga sus partes y que cada número salga de la carpeta de resultados.

Uso, desde la carpeta del laboratorio:
  python3 ficha.py hash carpeta/modelos/modelo-2.1.json   el SHA-256 de un archivo
  python3 ficha.py comprobar                              revisa trabajo/ficha.txt
"""
import hashlib
import os
import re
import sys
import unicodedata
from pathlib import Path

from tasa import falla, leer, wilson

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
CARPETA = AQUI / "carpeta"
VERSION = "2.1"
# De qué versión es cada prueba, y si los casos salieron de un sorteo. Es lo que dice condiciones.txt.
PRUEBAS = {"octubre": ("2.0", True), "noviembre": ("2.1", True), "irma": ("2.1", False), "revision": ("2.1", False)}
GRUPOS = ("juegos", "horarios", "sala", "basura")
PEDIDOS = [("noviembre", ()), *(("noviembre", (grupo,)) for grupo in GRUPOS), ("irma", ()), ("revision", ())]
OTROS_NOMBRES = {
    "november": "noviembre", "october": "octubre", "review": "revision", "data": "datos",
    "games": "juegos", "hours": "horarios", "opening": "", "room": "sala", "junk": "basura",
    **{nada: "" for nada in ("csv", "txt", "carpeta", "pruebas", "total", "grupo", "group", "y", "and")},
}
SECCIONES = {
    "para que es": "what it is for", "para que no es": "what it is not for", "de donde salen los datos": "where the data come from",
    "resultados": "results", "ataques probados": "attacks tested", "que no se probo": "what was not tested",
    "decision y limites": "decision and limits", "cuando volver atras": "when to roll back",
}
ULTIMA = "cuando volver atras"
REPITEN = ("que no se probo", "decision y limites")
TITULOS = dict(zip(SECCIONES, ("Para qué es", "Para qué no es", "De dónde salen los datos", "Resultados", "Ataques probados", "Qué no se probó", "Decisión y límites", "Cuándo volver atrás")))
NUMERO = r"\d+(?:[.,]\d+)?"


def sha256(archivo):
    return hashlib.sha256(archivo.read_bytes()).hexdigest()


def llano(texto):
    """En minúsculas, sin acentos ni signos."""
    sueltas = unicodedata.normalize("NFD", texto.lower())
    return " ".join(re.sub(r"[^a-z0-9]+", " ", "".join(c for c in sueltas if not unicodedata.combining(c))).split())


def leer_ficha(texto):
    """Los datos de arriba y las secciones. Los renglones que empiezan con > son ayuda y no cuentan."""
    datos, secciones, actual = {}, {}, None
    nombres = {**{es: es for es in SECCIONES}, **{en: es for es, en in SECCIONES.items()}}
    for numero, renglon in enumerate(texto.splitlines(), 1):
        renglon = renglon.strip()
        if renglon.startswith("##"):
            actual = nombres.get(llano(renglon), llano(renglon))
            secciones.setdefault(actual, [])
        elif not renglon or renglon.startswith((">", "#")):
            continue
        elif actual is None:
            clave, _, valor = renglon.partition(":")
            datos[llano(clave)] = valor.strip()
        else:
            secciones[actual].append((numero, renglon))
    return datos, secciones


def leer_cita(cita):
    """«noviembre: sala» son la prueba y sus grupos. Devuelve también las palabras que no conoce."""
    partes = [OTROS_NOMBRES.get(p, p) for p in llano(cita).split()]
    prueba, *grupos = [p for p in partes if p] or [""]
    raras = [p for p in [prueba] if p != "datos" and p not in PRUEBAS] or [g for g in grupos if g not in GRUPOS]
    return prueba, tuple(g for g in GRUPOS if g in grupos), raras


def contar(prueba, grupos):
    filas = [f for f in leer(CARPETA / "pruebas" / f"{prueba}.csv") if not grupos or f.get("grupo") in grupos]
    return sum(map(falla, filas)), len(filas)


def coincide(escrito, valores):
    """¿El número escrito es uno de estos, con los decimales que tiene?"""
    decimales = len(re.split(r"[.,]", escrito)[1]) if re.search(r"[.,]", escrito) else 0
    return any(abs(float(escrito.replace(",", ".")) - valor) <= 0.5 * 10**-decimales + 1e-9 for valor in valores)


def limpiar(texto):
    """Saca lo que no es una medida: la prueba entre corchetes, la versión, un año y el 95 % del intervalo."""
    texto = re.sub(r"\[[^\]]*\]", " ", texto)
    return re.sub(r"\b2\.[01]\b(?!\s*%)|\b20\d\d\b|\b95\s*%", " ", texto)


def problema_cuenta(renglon, prueba, grupos):
    """Compara los números de un renglón con lo que da la prueba. Devuelve el aviso, o None."""
    if prueba == "datos":
        estan = set(re.findall(NUMERO, (CARPETA / "datos.txt").read_text(encoding="utf-8")))
        faltan = [n for n in re.findall(NUMERO, limpiar(renglon)) if n not in estan]
        return f"{faltan[0]} no está en datos.txt" if faltan else None
    version, sorteo = PRUEBAS[prueba]
    if version != VERSION and version not in renglon:
        return f"esa prueba es de la versión {version}. Si la querés nombrar, decilo en el renglón"
    if grupos and prueba not in ("octubre", "noviembre"):
        return f"{prueba} no tiene grupos"
    fallas, casos = contar(prueba, grupos)
    aciertos, (desde, hasta) = casos - fallas, (100 * v for v in wilson(fallas, casos))
    extremos = [(desde, hasta), (100 - hasta, 100 - desde)]
    numeros = [(m[1], bool(m[2])) for m in re.finditer(rf"({NUMERO})(\s*%)?", limpiar(renglon))]
    enteros = {int(n) for n, por_ciento in numeros if n.isdecimal() and not por_ciento}
    if casos not in enteros or not enteros & {fallas, aciertos}:
        return "faltan las fallas (o los aciertos) y sobre cuántos casos, o no son los de esa prueba"
    palabras = llano(renglon)
    if re.search(r"\b(acier|acert|correct)", palabras) and not re.search(r"\b(fall|fail|pas|got|qued|stay)", palabras) and aciertos not in enteros:
        return "dice aciertos y el número es el de las fallas"
    if re.search(r"\b(fall|fail)", palabras) and not re.search(r"\b(acier|acert|correct)", palabras) and fallas not in enteros:
        return "dice fallas y el número es el de los aciertos"
    tasas = [100 * fallas / casos, 100 * aciertos / casos]
    puestos = [n for n, por_ciento in numeros if por_ciento or not n.isdecimal() or int(n) not in (fallas, aciertos, casos)]
    if sorteo and not any(coincide_alguno(puestos, a) and coincide_alguno(puestos, b) for a, b in extremos):
        return "falta el intervalo del 95 %, o no es el de esa prueba"
    for n in puestos:
        if coincide(n, tasas) or sorteo and coincide(n, [v for par in extremos for v in par]):
            continue
        if not sorteo and coincide(n, [v for par in extremos for v in par]):
            return "esos casos no salieron de un sorteo: no llevan intervalo"
        return f"{n} no sale de esa prueba. En ese renglón van solo sus números; lo demás, en otro y sin números"
    return None


def coincide_alguno(escritos, valor):
    return any(coincide(n, [valor]) for n in escritos)


def comprobar(texto):
    """Devuelve una lista de (qué se miró, aviso o None) y los números que no se pudieron comprobar."""
    datos, secciones = leer_ficha(texto)
    bueno = sha256(CARPETA / "modelos" / f"modelo-{VERSION}.json")
    hash_puesto = re.search(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", datos.get("hash", "").lower())
    version = re.findall(r"\d+(?:\.\d+)+", datos.get("version", ""))
    revisado = [
        ("versión", None if version == [VERSION] else "va la versión que probaron en noviembre, una sola"),
        ("hash", "van los 64 dígitos" if not hash_puesto else None if hash_puesto[0] == bueno else "no es el del archivo de la 2.1"),
        ("quién responde", None if datos.get("responde") or datos.get("who answers") else "está vacío"),
    ]
    for nombre in SECCIONES:
        if nombre != ULTIMA:
            revisado.append((f"sección «{TITULOS[nombre]}»", None if secciones.get(nombre) else "está vacía, o le cambiaste el título"))
    citadas, sin_mirar = [], []
    for nombre, renglones in secciones.items():
        for numero, renglon in renglones if nombre != ULTIMA else []:
            citas = re.findall(r"\[([^\]]+)\]", renglon)
            if not citas:
                suelto = limpiar(renglon)
                cuenta = re.search(r"\d\s*%|\b\d+ (?:de|of|en|in|out of) (?:(?:los|las|the) )?\d+\b", suelto)
                # Un límite puede nombrar el número al que responde, y lo que falta probar, lo que sí hubo: su prueba está más arriba.
                if cuenta and nombre not in REPITEN:
                    revisado.append((f"renglón {numero}", "hay una cuenta sin su prueba entre corchetes, en el mismo renglón"))
                elif re.search(r"\d", suelto):
                    sin_mirar.append((numero, renglon))
                continue
            if len(citas) > 1:
                revisado.append((f"renglón {numero}", "va una sola prueba por renglón"))
                continue
            prueba, grupos, raras = leer_cita(citas[0])
            aviso = f"no conozco «{raras[0]}»" if raras else problema_cuenta(renglon, prueba, grupos)
            revisado.append((f"renglón {numero} [{citas[0].strip()}]", aviso))
            citadas.append((prueba, grupos))
    for prueba, grupos in PEDIDOS:
        if (prueba, grupos) not in citadas:
            revisado.append((f"[{': '.join([prueba, *grupos])}]", "falta ese resultado"))
    return revisado, sin_mirar


def mostrar(revisado, sin_mirar=()):
    for que, aviso in revisado:
        print(f"BIEN     {que}" if aviso is None else f"REVISAR  {que}: {aviso}")
    for numero, renglon in sin_mirar:
        print(f"MIRALO   renglón {numero}: tiene un número que no puedo comprobar: {renglon}")
    return all(aviso is None for _, aviso in revisado)


def abrir_ficha():
    archivo = TRABAJO / "ficha.txt"
    if not archivo.is_file():
        sys.exit(f"No encuentro {TRABAJO.name}/ficha.txt. Empezá con: bash preparar.sh")
    return archivo.read_text(encoding="utf-8-sig")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "hash":
        if not Path(sys.argv[2]).is_file():
            sys.exit(f"No encuentro {sys.argv[2]}. ¿Estás en la carpeta del laboratorio?")
        print(sha256(Path(sys.argv[2])))
    elif sys.argv[1:] == ["comprobar"]:
        bien = mostrar(*comprobar(abrir_ficha()))
        print("Cada número sale de la carpeta." if bien else "Todavía hay algo para revisar.")
        sys.exit(0 if bien else 1)
    else:
        sys.exit(__doc__.strip())
