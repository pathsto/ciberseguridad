"""Revisa la entrega de la etapa 2: que las horas entren y que las piezas encajen entre sí.

Uso: python3 comprobar.py TU_COPIA ETAPA_1 ETAPA_2
No juzga si un rango es razonable ni si la decisión es buena: eso se valida con la lista.
"""
import csv
import importlib.util
import re
import sys
import unicodedata
from pathlib import Path

import ordenar

LAB = Path(__file__).resolve().parent
ETAPA_1 = LAB.parent / "01-conocer-la-organizacion"
TOPE, LIMITES = 40, "limites-agente"
GRUPOS = (("cuentas y permisos", r"cuenta|permiso|account|permission"),
          ("aplicación web", r"\bweb"),
          ("base y copias", r"\bbase|copia|database|backup"),
          ("secretos y cifrado", r"secret|cifrad|encrypt"),
          ("red", r"\bred\b|\bnetwork"))
CONDICIONES = (("texto ajeno", r"texto|outside"), ("error", r"error|mistake"),
               ("proveedor", r"proveedor|supplier|provider"), ("personas", r"persona|people"))
DECISIONES = (("hacer", r"hacer|do"), ("postergar", r"postergar|postpone"),
              ("aceptar", r"aceptar|accept"))
NIVELES = (("alto", r"alt[oa]|high"), ("medio", r"medi[oa]|medium"), ("bajo", r"baj[oa]|low"))
ESCENARIOS = ("id", "condicion", "causa", "que_pasa", "a_quien", "evidencia", "veces_min",
              "veces_max", "horas_min", "horas_max", "supuesto", "nivel")


def entrega_de_la_etapa_1():
    """La clase que lee tablas y busca evidencias, del laboratorio de la etapa 1."""
    ficha = importlib.util.spec_from_file_location("etapa_1", ETAPA_1 / "comprobar.py")
    modulo = importlib.util.module_from_spec(ficha)
    ficha.loader.exec_module(modulo)
    return modulo


BASE = entrega_de_la_etapa_1()


def llano(texto):
    texto = unicodedata.normalize("NFD", texto.casefold())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()


def cual(texto, opciones):
    return next((n for n, patron in opciones if re.fullmatch(patron, llano(texto))), None)


def grupo_de(texto):
    return next((n for n, patron in GRUPOS if re.search(patron, llano(texto))), None)


def nombres(celda):
    return [n for n in re.split(r"[\s,;/+]+", celda.casefold()) if n and n not in ("y", "and")]


def vacia(celda):
    return not re.search(r"\w", celda)


class Plan(BASE.Entrega):
    def __init__(self, copia, etapa_1, carpeta):
        super().__init__(copia, carpeta)
        self.etapa_1, self.avisos = etapa_1, []

    def falta(self, archivo, renglon, texto):
        self.faltas.append(f"{archivo}, renglón {renglon}: {texto}")

    def escenarios(self):
        filas = self.tabla("escenarios.csv", ESCENARIOS)
        self.completas("escenarios.csv", filas, ESCENARIOS)
        hallados, condiciones = {}, set()
        for renglon, fila in filas:
            nombre = fila["id"].casefold()
            if nombre in hallados:
                self.falta("escenarios.csv", renglon, f"el id «{fila['id']}» está repetido")
            if len(nombres(fila["id"])) > 1:
                self.falta("escenarios.csv", renglon, "el id va sin espacios ni barras, como E1")
            condiciones |= {n for n, p in CONDICIONES if re.search(p, llano(fila["condicion"]))}
            if fila["evidencia"] and not self.hay_evidencia(fila["evidencia"]):
                self.falta("escenarios.csv", renglon, f"no encuentro el archivo de «"
                           f"{fila['evidencia']}» ni en tu copia ni en la etapa 1, y no es "
                           "la ficha de esta etapa")
            rangos = [ordenar.rango(fila, que) for que in ("veces", "horas")]
            for que, valor in zip(("veces", "horas"), rangos):
                if valor is None and fila[f"{que}_min"] and fila[f"{que}_max"]:
                    self.falta("escenarios.csv", renglon, f"en {que}, el mínimo y el máximo son "
                               "números, como 3, 0,5 o 1/5, y el mínimo no pasa al máximo")
            nivel = cual(fila["nivel"], NIVELES)
            if fila["nivel"] and nivel is None:
                self.falta("escenarios.csv", renglon, "el nivel es alto, medio o bajo")
            if nombre:
                hallados[nombre] = nivel
            if None not in rangos and ordenar.por_anio(*rangos)[1] > TOPE and nivel != "alto":
                self.avisos.append(f"{fila['id']} puede pasar de {TOPE} horas por año y no figura "
                                   "como alto. Volvé a mirar las tres líneas de Olga")
        if filas and len(hallados) < 6:
            self.faltas.append(f"escenarios.csv tiene {len(hallados)}: la práctica pide seis")
        for nombre, _ in CONDICIONES:
            if filas and nombre not in condiciones:
                self.faltas.append(f"escenarios.csv: ninguno lleva la condición «{nombre}»")
        return hallados

    def hay_evidencia(self, texto):
        """Un archivo de la copia o de la etapa 1, con su carpeta o sin ella, o la ficha de esta etapa."""
        texto = texto.replace("\\", "/").replace("`", "").strip()
        if re.match(rf"{re.escape(self.carpeta.name)}/ficha(\.en)?\.md\b", texto):
            return True
        texto = re.sub(rf"^({re.escape(self.copia.name)}|{re.escape(self.etapa_1.name)})/", "", texto)
        posibles = {texto.split(":")[0].strip(), re.split(r"[\s,;:]", texto)[0]}
        return any(self.esta(raiz, a) for a in posibles for raiz in (self.copia, self.etapa_1))

    def plan(self, escenarios, partes):
        columnas = ("medida", "grupo", "horas", "responde", "prueba")
        filas = self.tabla("plan.csv", columnas)
        self.completas("plan.csv", filas, columnas)
        with open(LAB / "medidas.csv", encoding="utf-8", newline="") as archivo:
            ficha = {f["medida"]: f for f in csv.DictReader(archivo)}
        total, defensas, grupos, usadas, responden = 0, 0, set(), set(), set()
        for renglon, fila in filas:
            medida = fila["medida"].casefold().strip("` ")
            if medida in usadas:
                self.falta("plan.csv", renglon, f"«{medida}» está repetida")
                continue
            usadas.add(medida)
            horas, grupo = ordenar.numero(fila["horas"]), grupo_de(fila["grupo"])
            if horas is None and fila["horas"]:
                self.falta("plan.csv", renglon, "las horas son un número")
            total += horas or 0
            for nombre in nombres(fila["responde"]):
                if escenarios and nombre not in escenarios:
                    self.falta("plan.csv", renglon, f"no hay un escenario «{nombre}»")
                responden.add(nombre)
            if vacia(fila["prueba"]) and fila["prueba"]:
                self.falta("plan.csv", renglon, "falta qué prueba tendría que fallar hoy")
            if medida in ficha:
                if horas is not None and horas != float(ficha[medida]["horas"]):
                    self.falta("plan.csv", renglon, f"la ficha dice {ficha[medida]['horas']} horas "
                               f"para «{medida}»")
                if medida == LIMITES:
                    continue
                if fila["grupo"] and grupo != ficha[medida]["grupo"]:
                    self.falta("plan.csv", renglon, f"en la ficha, «{medida}» es del grupo "
                               f"{ficha[medida]['grupo']}")
                grupo = ficha[medida]["grupo"]
            elif medida:
                if medida not in partes.get("4", "").casefold():
                    self.falta("plan.csv", renglon, f"«{medida}» no está en la ficha: justificá su "
                               "costo en la parte 4 de plan.md, con ese nombre")
                if grupo is None:
                    self.avisos.append(f"«{medida}» no es de ninguno de los cinco grupos: suma "
                                       "horas y no cuenta entre las seis defensas")
                    continue
            if medida:
                defensas += 1
                grupos.add(grupo)
        if not filas:
            return responden, usadas
        if total > TOPE:
            self.faltas.append(f"plan.csv suma {ordenar.bonito(total)} horas: hay {TOPE}")
        if LIMITES not in usadas:
            self.faltas.append(f"plan.csv: falta {LIMITES}, que también sale de las {TOPE} horas")
        if defensas < 6 or len(grupos) < 4:
            self.faltas.append(f"plan.csv tiene {defensas} defensas de {len(grupos)} grupos: hacen "
                               "falta seis de cuatro")
        sin_red = [g for g in grupos if g != "red"]
        if "red" in grupos and (defensas < 7 or len(sin_red) < 4):
            self.avisos.append("contás con la de red para llegar a seis defensas de cuatro grupos. "
                               "En la etapa 3 se prueba en una máquina virtual tuya: sin una, no "
                               "cuenta")
        print(f"Tu plan: {ordenar.bonito(total)} de {TOPE} horas, {defensas} defensas de "
              f"{len(grupos)} grupos" + (" y los límites del agente." if LIMITES in usadas else "."))
        return responden, usadas

    def decisiones(self, escenarios, responden):
        columnas = ("escenario", "decision", "quien", "hasta", "por_que")
        filas = self.tabla("decisiones.csv", columnas)
        self.completas("decisiones.csv", filas, ("escenario", "decision", "por_que"))
        decididos = set()
        for renglon, fila in filas:
            nombre, decision = fila["escenario"].casefold(), cual(fila["decision"], DECISIONES)
            if nombre and escenarios and nombre not in escenarios:
                self.falta("decisiones.csv", renglon, f"no hay un escenario «{fila['escenario']}»")
            if nombre in decididos:
                self.falta("decisiones.csv", renglon, f"«{fila['escenario']}» está repetido")
            decididos.add(nombre)
            if fila["decision"] and decision is None:
                self.falta("decisiones.csv", renglon, "la decisión es hacer, postergar o aceptar")
            if decision == "hacer" and nombre not in responden:
                self.falta("decisiones.csv", renglon, f"dice hacer, y ninguna medida de plan.csv "
                           f"responde a {fila['escenario']}")
            if decision in ("postergar", "aceptar"):
                for columna, que in (("quien", "quién lo acepta"), ("hasta", "hasta cuándo")):
                    if vacia(fila[columna]):
                        self.falta("decisiones.csv", renglon, f"falta {que}")
        for nombre in escenarios:
            if filas and nombre not in decididos:
                self.faltas.append(f"decisiones.csv: {nombre.upper()} no tiene decisión")

    def texto(self):
        archivo = self.carpeta / "plan.md"
        if not archivo.is_file():
            self.faltas.append("no está plan.md")
            return {}
        trozos = re.split(r"(?m)^#+[ \t]*(\d)\b.*$", BASE.leer(archivo))
        partes = {}
        for numero, texto in zip(trozos[1::2], trozos[2::2]):
            partes[numero] = partes.get(numero, "") + texto
        for numero in "1234":
            if vacia(partes.get(numero, "")):
                self.faltas.append(f"plan.md: la parte {numero} está vacía o le falta el título "
                                   f"numerado, «## {numero}. …»")
        if partes.get("3", "").strip() and not re.search(r"https?://", partes["3"]):
            self.avisos.append("plan.md, parte 3: no hay ningún enlace. Va el de la norma, o qué "
                               "consultaste si no la encontraste")
        return partes


def main(args):
    if len(args) != 3:
        sys.exit(__doc__)
    copia, etapa_1, carpeta = (Path(a).resolve() for a in args)
    if not (copia / "conexion.json").is_file():
        sys.exit(f"{args[0]} no parece una copia del caso: no tiene conexion.json.")
    for escrito, ruta in zip(args[1:], (etapa_1, carpeta)):
        if not ruta.is_dir():
            sys.exit(f"No existe la carpeta {escrito}.")
    entrega = Plan(copia, etapa_1, carpeta)
    escenarios = entrega.escenarios()
    responden, _ = entrega.plan(escenarios, entrega.texto())
    entrega.decisiones(escenarios, responden)
    for aviso in entrega.avisos:
        print(f"AVISO {aviso}")
    for falta in entrega.faltas:
        print(f"FALLA {falta}")
    if not entrega.faltas:
        print("bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.")
    sys.exit(1 if entrega.faltas else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
