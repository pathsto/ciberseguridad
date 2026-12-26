"""Revisa la entrega de la etapa 9: el informe, sus referencias, la defensa y la corrección.

Uso, desde la carpeta de tu proyecto:  python3 comprobar.py etapa-9
     antes de la defensa, solo el informe:  python3 comprobar.py etapa-9 informe

FALLA es algo que hay que arreglar. «mirá» es algo que solo vos podés decidir, y no traba nada.
No dice si una referencia demuestra lo que afirmás: eso se valida con la lista de la práctica.
"""
import json
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

import tablas
from tablas import simple

PAGINA, PAGINAS = 450, 8        # palabras por página, como dice la práctica
PROPIOS = {"informe.md", "defensa.csv", "correccion.md", "sorteo.json"}
SE_CORRIGE, NO_SE_SABE = {"se corrige", "corrected"}, {"no lo sé", "no lo se", "i don't know"}
RESULTADOS = {"se sostiene", "stands"} | SE_CORRIGE | NO_SE_SABE
HORA = re.compile(r"\b(horas?|hours?|hs?)\b", re.I)
URL = re.compile(r"https?://\S+")
RUTA = re.compile(r"[\w./\\-]*\w\.(?:txt|jsonl|json|csv|db|py|md|sql|sh|service|nft|ya?ml|html|pdf|"
                  r"log|diff|png|svg)\b(?::(\d+(?:\s?[-–]\s?\d+)?)\b)?")
PRUEBA = re.compile(r"\btest_\w+")
MARCA = re.compile(r"\[[^\]\n]*\bA\d+\b[^\]\n]*\]")
ABSOLUTA = re.compile(r"\d|\b(tod[oa]s?|ningun[oa]?|ningún|nadie|nunca|siempre|all|every|none|never|"
                      r"always|nobody|no one)\b", re.I)
problemas = []


def decir(que, faltas, dudas=()):
    print(("FALLA " if faltas else "bien  ") + que, flush=True)
    for falta in faltas:
        print(f"       {falta}")
    for duda in dudas:
        print(f"mirá   {duda}")
    problemas.extend(faltas)


def palabras(texto):
    return len(re.findall(r"\w[\w'’.,:/-]*", texto))


# --- Lo que se cita ---

class Proyecto:
    def __init__(self, entrega):
        self.entrega, self.raiz = entrega, entrega.parent
        self.guardables = self.git()

    def git(self):
        """Los archivos que Git guarda o puede guardar, o None si no hay Git."""
        try:
            hecho = subprocess.run(
                ["git", "-c", "core.quotepath=false", "ls-files", "--cached", "--others",
                 "--exclude-standard"], cwd=self.raiz, capture_output=True, text=True,
                encoding="utf-8", errors="replace")
        except OSError:
            return None
        return None if hecho.returncode else {(self.raiz / r).resolve()
                                              for r in hecho.stdout.splitlines()}

    def buscar(self, nombre):
        """Los archivos que pueden ser ese nombre: con su carpeta, o solo, en los lugares de siempre."""
        nombre = re.sub(r"^(\./|proyecto/)+", "", nombre.replace("\\", "/"))
        etapas = sorted(self.raiz.glob("etapa-*"))
        copias = [self.raiz / c / d for c in ("percha", "evidencia", "caso/percha")
                  for d in ("", "registros", "web", "agente", "archivos", "copias", "despliegue")]
        if (self.raiz / nombre).is_file():
            return [self.raiz / nombre]
        return list(dict.fromkeys(c / nombre for c in (*etapas, *copias) if (c / nombre).is_file()))

    def citas(self, texto):
        """(¿cita algo que sirve?, faltas, dudas) de una referencia."""
        enlaces, resto = URL.findall(texto), URL.sub(" ", texto)
        hallados, faltas, dudas = [], [], []
        for cita in RUTA.finditer(resto):
            nombre = cita.group().partition(":")[0]
            archivos = self.buscar(nombre)
            if not archivos:
                faltas.append(f"no encuentro {nombre} en el proyecto")
                continue
            hallados += archivos
            if len(archivos) > 1:
                dudas.append(f"{nombre} está en {len(archivos)} carpetas: poné cuál")
            elif self.guardables is not None and archivos[0].resolve() not in self.guardables:
                dudas.append(f"Git no guarda {nombre}: quien reciba el repositorio no lo va a tener")
            if cita[1]:
                puntas = [int(n) for n in re.split(r"\s?[-–]\s?", cita[1])]
                total = max(len(tablas.leer(a).splitlines()) for a in archivos)
                if not 1 <= puntas[0] <= puntas[-1] <= total:
                    faltas.append(f"{nombre} no tiene el renglón {cita[1]}: tiene {total}")
        # También vale una carpeta o un archivo con otra extensión, como etapa-1/diagrama.jpg.
        hallados += [self.raiz / c for c in (h.rstrip(".") for h in re.findall(
            r"\b(?:etapa-\d|percha)[\w./-]*", resto)) if (self.raiz / c).exists()]
        pruebas = PRUEBA.findall(resto)
        if pruebas:
            escritas = "\n".join(tablas.leer(a) for a in self.raiz.glob("etapa-*/**/*.py"))
            faltas += [f"no encuentro {p} en ninguna etapa" for p in pruebas
                       if not re.search(rf"\b{p}\b", escritas)]
        ajenos = [a for a in hallados if a.parent != self.entrega or a.name not in PROPIOS]
        if hallados and not (ajenos or enlaces or pruebas):
            faltas.append("el informe y la defensa no son evidencia de sí mismos: citá de dónde "
                          "salió el dato")
        elif not (hallados or enlaces or pruebas or faltas):
            faltas.append("falta un archivo, una prueba o un enlace, como etapa-3/pruebas.csv")
        return not faltas, faltas, dudas

    def secretos(self):
        """Las claves que hoy abren algo en tu copia."""
        percha, claves = self.raiz / "percha", set()
        try:
            claves |= set(json.loads(tablas.leer(percha / "conexion.json"))["cuentas"].values())
        except (OSError, ValueError, KeyError, AttributeError):
            pass
        try:
            claves.add(json.loads(tablas.leer(percha / "web/ajustes.json"))["secreto"])
        except (OSError, ValueError, KeyError, TypeError):
            pass
        for archivo in percha.glob("web/*secreto*"):
            if archivo.is_file() and archivo.suffix != ".py":
                claves.add(tablas.leer(archivo).strip())
        if (percha / "base.db").is_file():
            try:
                base = sqlite3.connect(f"{(percha / 'base.db').resolve().as_uri()}?mode=ro", uri=True)
                claves |= {str(c) for c, in base.execute("SELECT clave FROM personas") if c}
                base.close()
            except sqlite3.Error:
                pass
        return {c for c in claves if isinstance(c, str) and len(c) >= 6}


# --- El informe ---

def tabla_md(texto):
    """[(encabezado, fila)] de las tablas de Markdown: listas de celdas."""
    filas, encabezado, anterior = [], None, None
    for renglon in texto.splitlines():
        celdas = [c.strip() for c in renglon.strip().strip("|").split("|")]
        if "|" not in renglon:
            encabezado = anterior = None
        elif all(re.fullmatch(r":?-+:?", c) for c in celdas):
            encabezado = anterior
        elif encabezado is not None:
            filas.append((encabezado, celdas))
        else:
            anterior = celdas
    return filas


def referencias(texto):
    """{número: resto de la fila} de la parte 7, en una tabla o en una lista."""
    return {int(n): resto for n, resto in re.findall(
        r"(?m)^[ \t]*[|*-][ \t]*[\[*`]*A(\d+)[\]*`]*[ \t]*[|:.–-]?(.*)$", texto)}


def marcas(texto):
    return {int(n) for m in MARCA.findall(texto) for n in re.findall(r"\bA(\d+)", m)}


def sin_marca(partes):
    """Los renglones que parecen afirmar algo y no llevan ninguna marca."""
    for numero in "12356":
        # Los comandos no afirman nada: van entre ``` o con cuatro espacios.
        texto = re.sub(r"```.*?```", "", partes.get(numero, ""), flags=re.S)
        texto = re.sub(r"(?m)^(?: {4}|\t).*$", "", texto)
        encabezados = {tuple(e) for e, _ in tabla_md(texto)}
        for parrafo in re.split(r"\n\s*\n|\n(?=\s*(?:\||[-*] |\d+[.)] ))", texto):
            celdas = tuple(c.strip() for c in parrafo.strip().strip("|").split("|"))
            cuerpo = re.sub(r"(?m)^\s*(\d+[.)]|#+.*)", "", parrafo)
            if ABSOLUTA.search(cuerpo) and not marcas(parrafo) and celdas not in encabezados:
                yield numero, " ".join(parrafo.split())


def revisar_informe(proyecto):
    archivo = proyecto.entrega / "informe.md"
    partes = tablas.partes(archivo)
    if partes is None:
        decir("el informe", ["no está informe.md"])
        return
    faltas = [f"la parte {n} está vacía o le falta el título numerado, «## {n}. …»"
              for n in "1234567" if palabras(partes.get(n, "")) < (30 if n == "1" else 5)]
    dudas, primera = [], partes.get("1", "")
    largo, total = palabras(MARCA.sub("", primera)), sum(map(palabras, partes.values()))
    if largo > PAGINA:
        dudas.append(f"la parte 1 tiene {largo} palabras. Una página son unas {PAGINA}")
    if total > PAGINA * PAGINAS:
        dudas.append(f"el informe tiene {total} palabras. Ocho páginas son unas {PAGINA * PAGINAS}")
    siglas = sorted(set(re.findall(r"\b[A-ZÁÉÍÓÚÑ]{2,}\b", primera)))
    if siglas:
        dudas.append(f"en la parte 1 hay letras que parecen siglas: {', '.join(siglas)}")
    if RUTA.search(URL.sub("", primera)):
        dudas.append("en la parte 1 hay nombres de archivos: van en las referencias")
    decir("el informe tiene sus siete partes", faltas, dudas)

    decisiones = [(encabezado, celdas) for encabezado, celdas in tabla_md(primera) if any(celdas)]
    faltas, dudas = [], []
    if len(decisiones) < 3:
        faltas.append("en la parte 1 van tres decisiones, una por fila de la tabla")
    elif len(decisiones) > 3:
        dudas.append(f"la parte 1 tiene {len(decisiones)} decisiones: la consigna pide tres")
    for fila, (encabezado, celdas) in enumerate(decisiones, 1):
        en_horas = any(HORA.search(c) or HORA.search(e) and re.search(r"\d", c)
                       for e, c in zip(encabezado, celdas))
        if len(celdas) < 3 or not all(celdas):
            faltas.append(f"decisión {fila}: falta una celda")
        elif not en_horas:
            faltas.append(f"decisión {fila}: el costo va en horas")
    decir("la primera página trae tres decisiones con su costo y su riesgo", faltas, dudas)

    filas, faltas, dudas = referencias(partes.get("7", "")), [], []
    usadas = {n: marcas(partes.get(n, "")) for n in "123456"}
    todas = set().union(*usadas.values())
    faltas += [f"la parte {n} no tiene ninguna marca, como [A1]" for n in "1235" if not usadas[n]]
    faltas += [f"[A{n}] no tiene fila en la parte 7" for n in sorted(todas - set(filas))]
    for numero, resto in sorted(filas.items()):
        _, malas, raras = proyecto.citas(resto)
        faltas += [f"A{numero}: {m}" for m in malas]
        dudas += [f"A{numero}: {r}" for r in raras]
    dudas += [f"A{n} está en la parte 7 y ninguna frase la usa" for n in sorted(set(filas) - todas)]
    sueltas = list(sin_marca(partes))
    dudas += [f"parte {n}, ¿es una afirmación? No tiene marca: «{texto[:70]}»"
              for n, texto in sueltas[:6]]
    if len(sueltas) > 6:
        dudas.append(f"y {len(sueltas) - 6} renglones más sin marca")
    decir("cada marca lleva a algo que existe en tu proyecto", faltas, dudas)

    texto = tablas.leer(archivo)
    faltas = [f"aparece una clave que hoy abre algo en tu copia: «{c[:3]}…»"
              for c in sorted(proyecto.secretos()) if c in texto]
    dudas = [f"hay un dato de contacto: {d}. ¿Hace falta?" for d in sorted(set(
        re.findall(r"[\w.+-]+@[\w-]+\.\w+|\b555-\d{4}\b", texto)))[:3]]
    decir("el informe no trae claves", faltas, dudas)


# --- La defensa y la corrección ---

def revisar_defensa(proyecto):
    """Los resultados de las ocho filas."""
    archivo = proyecto.entrega / "defensa.csv"
    if not archivo.is_file():
        decir("la defensa", ["no está defensa.csv"])
        return []
    filas, faltas = tablas.leer_tabla(archivo, tablas.DEFENSA)
    dudas, tipos = [], " ".join(simple(f["tipo"]) for _, f in filas)
    if len(filas) < 8:
        faltas.append(f"van ocho preguntas y hay {len(filas)}")
    if filas and not re.search(r"fuerte|strong", tipos):
        faltas.append("ninguna pregunta tiene el tipo «decisión fuerte»")
    if filas and not re.search(r"supuesto|assumption", tipos):
        faltas.append("ninguna pregunta tiene el tipo «supuesto»")
    for renglon, fila in filas:
        donde = f"defensa.csv, renglón {renglon}"
        vacias = [c for c in tablas.DEFENSA if c != "premisa" and not fila[c]]
        if vacias:
            faltas.append(f"{donde}: falta {', '.join(vacias)}")
            continue
        resultado = simple(fila["resultado"])
        if resultado not in RESULTADOS:
            faltas.append(f"{donde}: en resultado va se sostiene, se corrige o no lo sé")
        elif resultado in NO_SE_SABE:
            if palabras(fila["evidencia"]) < 4:
                faltas.append(f"{donde}: no lo sé también vale, si en evidencia decís cómo se "
                              "averiguaría")
        else:
            _, malas, raras = proyecto.citas(fila["evidencia"])
            faltas += [f"{donde}: {m}" for m in malas]
            dudas += [f"{donde}: {r}" for r in raras]
    decir("las ocho respuestas citan evidencia o dicen cómo se averiguaría", faltas, dudas)
    return [simple(f["resultado"]) for _, f in filas]


def revisar_correccion(proyecto, resultados):
    partes = tablas.partes(proyecto.entrega / "correccion.md")
    if partes is None:
        decir("la corrección", ["no está correccion.md"])
        return
    faltas = [f"la parte {n} está vacía o le falta el título numerado, «## {n}. …»"
              for n in "123" if palabras(partes.get(n, "")) < 2]
    cambio, informe = partes.get("2", ""), proyecto.entrega / "informe.md"
    pares = re.findall(r"(?ims)^\W*(?:antes|before)\W*:(.*?)^\W*(?:ahora|now)\W*:(.*?)"
                       r"(?=^\W*(?:antes|before)\W*:|\Z)", cambio)
    pares = [(simple(a), simple(b)) for a, b in pares if simple(a) or simple(b)]
    texto = simple(tablas.leer(informe)) if informe.is_file() else ""
    for antes, ahora in pares:
        sacada = len(ahora) < 3 or re.match(r"\(?(la )?(saqu|borr|elimin|delet|remov|taken out)", ahora)
        if not antes:
            faltas.append("parte 2: falta la frase de antes")
        elif antes in texto and (sacada or antes not in ahora):
            faltas.append("parte 2: la frase de «Antes» sigue en el informe")
        if not sacada and ahora not in texto:
            faltas.append("parte 2: no encuentro la frase de «Ahora» en el informe. Copiala tal cual")
    if not pares and set(resultados) & SE_CORRIGE:
        faltas.append("una respuesta dice «se corrige» y la parte 2 no trae la frase de antes y la de "
                      "ahora")
    dudas = []
    if partes.get("3", "").strip():
        _, malas, dudas = proyecto.citas(partes["3"])
        faltas += [f"parte 3: {m}" for m in malas]
    decir("la corrección está en el informe, o dice por qué no hizo falta", faltas, dudas)


def main(args):
    if len(args) not in (1, 2) or args[1:] not in ([], ["informe"]):
        sys.exit(__doc__)
    entrega = Path(args[0]).resolve()
    if not entrega.is_dir():
        sys.exit(f"No existe la carpeta {args[0]}.")
    proyecto = Proyecto(entrega)
    revisar_informe(proyecto)
    if len(args) == 1:
        revisar_correccion(proyecto, revisar_defensa(proyecto))
    if problemas:
        sys.exit("\nHay que arreglar lo que dice FALLA.")
    print("\nLas piezas encajan. Falta lo que un programa no ve: seguí con la "
          + ("práctica." if len(args) == 2 else "lista."))


if __name__ == "__main__":
    main(sys.argv[1:])
