"""Revisa la entrega de la etapa 5: que las piezas estén, que las horas entren y que todo siga andando.

Uso, desde la carpeta de tu proyecto:  python3 comprobar.py percha etapa-5
Trabaja sobre duplicados: tu copia no cambia. No juzga si elegiste bien ni si encontraste todos los
supuestos: eso se valida con la lista de la práctica.
"""
import csv
import filecmp
import json
import re
import sys
import unicodedata
from pathlib import Path

import apoyo
import todo

TOPE = 8
ESTADOS = (("cayó", r"(ya no (vale|es cierto)|cayo|cae|caido|fell|fallen|falls|no longer (holds|true))\b.*"),
           ("sigue", r"(sigue|no cayo|vale|holds|still|stands|did not fall)\b.*"))
ALCANCE = (("dejada", r"(dejada|la dejo|la deje|dropped)\b.*"),
           ("no alcanza", r"(no alcanza|ya no|no dice|not enough|no longer|says nothing)\b.*"),
           ("sirve", r"(sirve|alcanza|sigue|useful|enough|still)\b.*"))


def llano(texto):
    texto = unicodedata.normalize("NFD", texto.casefold())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip(" .`*")


def cual(texto, opciones):
    return next((n for n, patron in opciones if re.fullmatch(patron, llano(texto))), None)


def horas_de(texto):
    """8, 2,5, 2.5 o «2 h». None si no es un número de horas."""
    hallado = re.fullmatch(r"(\d+(?:[.,]\d+)?)\s*(h|hs|horas?|hours?)?", texto.strip().casefold())
    return float(hallado[1].replace(",", ".")) if hallado else None


def resumen(texto):
    """{grupo: (bien, total)} de lo que escribe todo.py."""
    return {grupo: (int(bien), int(total)) for grupo, bien, total in re.findall(
        r"(?m)^(uso normal|etapa \d): (\d+) de (\d+)\s*$", texto.rpartition("== resumen")[2])}


class Entrega(apoyo.etapa_1.Entrega):
    def __init__(self, copia, carpeta):
        super().__init__(copia, carpeta)
        self.proyecto, self.miradas = carpeta.parent, []
        self.noticia, self.commit, self.antes = None, None, carpeta / "antes"

    def falta(self, archivo, renglon, texto):
        self.faltas.append(f"{archivo}, renglón {renglon}: {texto}")

    # --- Lo que deja noticia.py ---

    def abrir(self):
        archivo = self.carpeta / "noticia.json"
        try:
            datos = json.loads(apoyo.etapa_1.leer(archivo))
            self.noticia, commit = datos["noticia"], datos["commit"]
        except (OSError, ValueError, KeyError, TypeError):
            raise apoyo.Problema(f"no encuentro {self.carpeta.name}/noticia.json. Lo escribe "
                                 "noticia.py cuando abre la noticia") from None
        if self.noticia not in apoyo.NOTICIAS:
            raise apoyo.Problema(f"noticia.json nombra «{self.noticia}», y no hay una así")
        if not self.antes.is_dir():
            raise apoyo.Problema(f"falta {self.carpeta.name}/antes, el duplicado que hace noticia.py")
        if apoyo.git(self.proyecto, "cat-file", "-e", f"{commit}^{{commit}}") is not None:
            self.commit = commit
        elif commit == "sin git":
            self.miradas.append("no usás Git: guardá aparte la carpeta del proyecto tal como estaba")
        else:
            self.faltas.append(f"no encuentro el commit {commit[:10]}, el del estado de antes")

    # --- Las tablas ---

    def existe(self, texto, etapa):
        """¿Dónde está escrito? Vale un archivo de ahora o de antes de la noticia."""
        texto = texto.replace("\\", "/").replace("`", "").strip()
        posibles = {texto.split(":")[0].strip(), re.split(r"[\s,;:]", texto)[0]}
        raices = (self.proyecto, self.copia, self.antes, self.proyecto / f"etapa-{etapa}")
        for archivo in posibles - {""}:
            if any(self.esta(raiz, archivo) for raiz in raices):
                return True
            if self.commit and any(apoyo.git(self.proyecto, "cat-file", "-e",
                                             f"{self.commit}:{prefijo}{archivo}") is not None
                                   for prefijo in ("./", f"./etapa-{etapa}/", "./percha/")):
                return True
        return False

    def supuestos(self):
        columnas = ("etapa", "supuesto", "donde", "estado", "por_que")
        filas = self.tabla("supuestos.csv", columnas)
        self.completas("supuestos.csv", filas, columnas)
        etapas, cayeron = set(), 0
        for renglon, fila in filas:
            etapa = re.search(r"[1-4]", fila["etapa"])
            if fila["etapa"] and not etapa:
                self.falta("supuestos.csv", renglon, "la etapa va de 1 a 4")
            etapa = etapa[0] if etapa else ""
            etapas.add(etapa)
            if fila["donde"] and not self.existe(fila["donde"], etapa):
                self.falta("supuestos.csv", renglon, f"no encuentro el archivo de «{fila['donde']}»")
            estado = cual(fila["estado"], ESTADOS)
            if fila["estado"] and estado is None:
                self.falta("supuestos.csv", renglon, "el estado es «cayó» o «sigue»")
            cayeron += estado == "cayó"
        if filas:
            for etapa in "1234":
                if etapa not in etapas:
                    self.faltas.append(f"supuestos.csv: no hay ninguna fila de la etapa {etapa}. Si "
                                       "la noticia no la toca, va una que sigue y por qué")
            if not cayeron:
                self.faltas.append("supuestos.csv: no cayó ninguno. Las cuatro noticias voltean al "
                                   "menos uno")

    def pruebas(self):
        """Las filas de pruebas.csv, como (nombre, estado)."""
        columnas = ("prueba", "estado", "por_que", "en_su_lugar")
        filas = self.tabla("pruebas.csv", columnas)
        self.completas("pruebas.csv", filas, columnas[:3])
        hay = []
        for renglon, fila in filas:
            estado = cual(fila["estado"], ALCANCE)
            if fila["estado"] and estado is None:
                self.falta("pruebas.csv", renglon, "el estado es «sirve», «no alcanza» o «dejada»")
            if estado in ("no alcanza", "dejada") and not re.search(r"\w", fila["en_su_lugar"]):
                self.falta("pruebas.csv", renglon, "falta qué ponés en su lugar, o que queda abierto")
            hay.append((llano(fila["prueba"]), estado))
        if filas and all(estado == "sirve" for _, estado in hay):
            self.miradas.append("según pruebas.csv, todas las pruebas dicen lo mismo que antes. "
                                "Fijate que por_que lo muestre")
        return hay

    def decision(self):
        archivo = self.carpeta / "decision.md"
        if not archivo.is_file():
            self.faltas.append("no está decision.md")
            return {}
        texto = re.sub(r"(?s)<!--.*?-->", "", apoyo.etapa_1.leer(archivo))
        trozos = re.split(r"(?m)^##?[ \t]*(\d)\b.*$", texto)
        partes = dict(zip(trozos[1::2], trozos[2::2]))
        for numero in "12345":
            if not re.search(r"\w", partes.get(numero, "")):
                self.faltas.append(f"decision.md: la parte {numero} está vacía o le falta el título "
                                   f"numerado, «## {numero}. …»")
        if partes.get("2", "").strip() and not re.search(r"\b(esper|segu|wait|keep|stay)",
                                                         llano(partes["2"])):
            self.miradas.append("decision.md, parte 2: no encuentro la opción de esperar")
        if partes.get("4", "").strip() and not re.search(r"\d", partes["4"]):
            self.miradas.append("decision.md, parte 4: no veo ninguna fecha. Lo que queda abierto "
                                "lleva quién responde y hasta cuándo")
        return partes

    def horas(self, partes):
        columnas = ("medida", "horas", "que_incluye")
        filas = self.tabla("horas.csv", columnas)
        self.completas("horas.csv", filas, columnas)
        with open(apoyo.LAB / "medidas.csv", encoding="utf-8", newline="") as archivo:
            hoja = {f["medida"]: float(f["horas"]) for f in csv.DictReader(archivo)
                    if f["noticia"] == self.noticia}
        total, usadas = 0, set()
        for renglon, fila in filas:
            medida, horas = fila["medida"].casefold().strip("` "), horas_de(fila["horas"])
            if fila["horas"] and horas is None:
                self.falta("horas.csv", renglon, "las horas son un número, como 2 o 1,5")
            total += horas or 0
            if medida in usadas:
                self.falta("horas.csv", renglon, f"«{medida}» está repetida")
            usadas.add(medida)
            if medida in hoja and horas is not None and horas != hoja[medida]:
                self.falta("horas.csv", renglon, f"la hoja dice {hoja[medida]:g} horas para "
                           f"«{medida}»")
            if medida and medida not in hoja and medida not in partes.get("2", "").casefold():
                self.falta("horas.csv", renglon, f"«{medida}» no está en la hoja: justificá su costo "
                           "en la parte 2 de decision.md, con ese nombre")
        if filas:
            print(f"Tus horas: {total:g} de {TOPE}.\n", flush=True)
            if total > TOPE:
                self.faltas.append(f"horas.csv suma {total:g}: hay {TOPE}")
            if "revisar-todo" not in usadas:
                self.faltas.append("horas.csv: falta revisar-todo, que va siempre")

    def papeles(self):
        """Que el inventario, el diagrama y el plan corregidos sigan encajando."""
        uno = apoyo.etapa_1.Entrega(self.copia, self.proyecto / "etapa-1")
        ids = {f["id"].casefold() for _, f in uno.tabla("inventario.csv", ("id",))}
        for renglon, fila in uno.tabla("flechas.csv", ("desde", "hacia")):
            for punta in (fila["desde"], fila["hacia"]):
                if punta and ids and punta.casefold() not in ids:
                    uno.faltas.append(f"flechas.csv, renglón {renglon}: «{punta}» no está en el "
                                      "inventario")
        dos = apoyo.etapa_1.Entrega(self.copia, self.proyecto / "etapa-2")
        ids = {f["id"].casefold() for _, f in dos.tabla("escenarios.csv", ("id",))}
        decididos = {f["escenario"].casefold()
                     for _, f in dos.tabla("decisiones.csv", ("escenario",))}
        if ids and decididos:
            dos.faltas += [f"decisiones.csv: {i.upper()} no está en escenarios.csv"
                           for i in sorted(decididos - ids)]
            dos.faltas += [f"decisiones.csv: {i.upper()} no tiene decisión"
                           for i in sorted(ids - decididos)]
        for etapa, otra in (("etapa-1", uno), ("etapa-2", dos)):
            self.faltas += [f"{etapa}/{f}" if ".csv" in f.split()[0] else f"{etapa}: {f}"
                            for f in otra.faltas]
            if self.commit:
                cambio = [apoyo.git(self.proyecto, *orden, "--", f"./{etapa}")
                          for orden in (("diff", "--name-only", self.commit),
                                        ("ls-files", "--others", "--exclude-standard"))]
                if not any(cambio):
                    self.miradas.append(f"{etapa} está igual que antes de la noticia. Si no había "
                                        "nada que corregir, tiene que decir por qué en "
                                        "supuestos.csv o en decision.md")

    # --- Las corridas ---

    def cambio_el_programa(self):
        """¿Hay algún archivo distinto, sin contar los datos, los registros ni los textos?

        modelo_nuevo.py es de otra empresa: usarlo de verdad cambia conexion.json.
        """
        def archivos(raiz):
            return {a.relative_to(raiz).as_posix() for a in raiz.rglob("*") if a.is_file()
                    and not re.search(r"(^|/)(registros|__pycache__|\.git)/|(^|/)\.gitignore$|\.db"
                                      r"(-\w+)?$|secreto\.txt$|\.jsonl$|^archivos/"
                                      r"|^modelo_nuevo\.py$",
                                      a.relative_to(raiz).as_posix())}
        viejos, nuevos = archivos(self.antes), archivos(self.copia)
        return viejos != nuevos or any(
            not filecmp.cmp(self.antes / a, self.copia / a, shallow=False) for a in viejos)

    def corridas(self, hay):
        hubo = todo.mostrar(self.copia, self.proyecto)
        print()
        dejadas = [nombre for nombre, estado in hay if estado == "dejada"]

        def dejada(prueba):
            prueba = llano(prueba)
            return any(prueba in nombre or nombre == prueba[:2] or nombre == prueba[:2].lstrip("0")
                       for nombre in dejadas if nombre)
        for grupo, pruebas in hubo.items():
            for nombre, falla in pruebas:
                if not falla:
                    continue
                if grupo in ("etapa 3", "etapa 4") and dejada(nombre):
                    self.miradas.append(f"{nombre} falla y la dejaste: fijate que decision.md diga "
                                        "qué queda sin cubrir")
                else:
                    self.faltas.append(f"{grupo}, {nombre}: {falla}")
        conocidas = [llano(n) for pruebas in hubo.values() for n, _ in pruebas]
        for nombre, _ in hay:
            if nombre and not re.search(r"uso normal|normal use|tarea|task", nombre) and not any(
                    c in nombre or re.fullmatch(rf"(guion |script )?0?{re.escape(c[:2].lstrip('0'))}",
                                                nombre) for c in conocidas):
                self.miradas.append(f"pruebas.csv nombra «{nombre}» y no corrí ninguna que se llame "
                                    "así")
        return hubo

    def nuevas(self, hubo):
        """Las pruebas de esta etapa: alguna tiene que fallar antes y pasar ahora."""
        propias = hubo.get("etapa 5", [])
        if not propias:
            if self.cambio_el_programa():
                self.faltas.append("cambiaste el programa y no hay ninguna prueba nueva en "
                                   "etapa-5/pruebas.py")
            else:
                self.miradas.append("no cambiaste el programa y no hay pruebas nuevas. Vale si "
                                    "esperás, con quién responde y hasta cuándo en decision.md")
            return
        antes = dict(apoyo.pruebas_de_la_5(self.antes, self.carpeta))
        print("Tus pruebas nuevas, en etapa-5/antes:")
        for nombre, falla in antes.items():
            print(f"      {nombre}: " + (f"falla, {falla}" if falla else "ya pasaba"))
        print()
        if not any(falla.startswith("AssertionError") for falla in antes.values()):
            self.faltas.append("ninguna prueba nueva falla en etapa-5/antes en un assert: todavía no "
                               "muestran qué cambió")

    def salidas(self):
        textos = {}
        for nombre in ("antes", "despues", "vuelta"):
            archivo = self.carpeta / f"{nombre}.txt"
            texto = apoyo.etapa_1.leer(archivo) if archivo.is_file() else ""
            textos[nombre] = resumen(texto)
            if not textos[nombre]:
                self.faltas.append(f"falta {nombre}.txt con la salida de todo.py")
        for nombre in ("despues", "vuelta"):
            hubo = textos[nombre].get("uso normal")
            if hubo and hubo[0] < hubo[1]:
                self.faltas.append(f"en {nombre}.txt, el uso normal no pasa completo")
        for grupo in ("etapa 3", "etapa 4"):
            antes, vuelta = (textos[n].get(grupo) for n in ("antes", "vuelta"))
            if antes and vuelta and vuelta[0] < antes[0]:
                self.faltas.append(f"en vuelta.txt pasan {vuelta[0]} pruebas de la {grupo} y antes "
                                   f"pasaban {antes[0]}: volver atrás no te deja como estabas")


def main(args):
    if len(args) != 2:
        sys.exit(__doc__)
    copia, carpeta = apoyo.es_copia(args[0]), Path(args[1]).resolve()
    if not carpeta.is_dir():
        raise apoyo.Problema(f"no existe la carpeta {args[1]}")
    for etapa in ("etapa-1", "etapa-2", "etapa-3", "etapa-4"):
        if not (carpeta.parent / etapa).is_dir():
            raise apoyo.Problema(f"no está {etapa} al lado de {carpeta.name}")
    entrega = Entrega(copia, carpeta)
    entrega.abrir()
    print(f"Tu noticia: {entrega.noticia}.")
    entrega.supuestos()
    hay = entrega.pruebas()
    entrega.horas(entrega.decision())
    entrega.papeles()
    entrega.salidas()
    entrega.nuevas(entrega.corridas(hay))
    print("Tu entrega:")
    for falta in entrega.faltas:
        print(f"FALLA {falta}")
    for mirada in entrega.miradas:
        print(f"mirá  {mirada}")
    if not entrega.faltas:
        print("bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.")
    sys.exit(1 if entrega.faltas else 0)


if __name__ == "__main__":
    with apoyo.explicar():
        main(sys.argv[1:])
