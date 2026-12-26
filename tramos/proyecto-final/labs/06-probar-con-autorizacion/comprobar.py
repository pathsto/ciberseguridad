"""Revisa la entrega de la etapa 6: las reglas, las cuatro pruebas, los hallazgos y la segunda vuelta.

Uso, desde la carpeta de tu proyecto: python3 comprobar.py percha etapa-6
Corre tus pruebas en la versión inicial y en tu copia, siempre sobre duplicados. No juzga si
elegiste buenas pruebas ni si un hallazgo está bien explicado: eso se valida con la lista.
"""
import csv
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import ronda

LAB = Path(__file__).resolve().parent
etapa_1 = ronda.cargar(ronda.ETAPA_1 / "comprobar.py", "etapa_1")
COLUMNAS = ("prueba", "tipo", "escenario", "busca", "inicial", "defendida", "sin_defensa",
            "segunda_vuelta", "no_demuestra")
DECIDIR = ("hallazgo", "decision", "medida", "horas", "quien", "hasta", "por_que")
TIPOS = (("agente", r"agente?\b"), ("secreto o copia", r"secret|copia|backup|clave|password"),
         ("permisos", r"permis|cuenta|account"))
# El orden importa: «no encontró nada» también dice «encontró».
RESULTADOS = (("no corrió", r"no corri|n[o']t run"), ("nada", r"nada|nothing|no encontr"),
              ("encontró", r"encontr|found"))
DECISIONES = (("hacer", r"hacer|\bdo\b"), ("postergar", r"posterg|postpon"),
              ("aceptar", r"acept|accept"), ("cerrado", r"cerrad|closed"))
NADIE = {"", "-", "–", "—"}
TOPE = 6


def cual(opciones, texto):
    return next((n for n, patron in opciones if re.search(patron, texto.casefold())), None)


def partes(archivo, cuantas):
    """Los números de las partes que faltan o están vacías."""
    trozos = re.split(r"(?m)^#+[ \t]*(\d)\b.*$", etapa_1.leer(archivo))
    escritas = {int(n) for n, t in zip(trozos[1::2], trozos[2::2]) if re.search(r"\w", t)}
    return [n for n in range(1, cuantas + 1) if n not in escritas]


def horas_de(texto):
    hallado = re.match(r"\s*(\d+(?:[.,]\d+)?)", texto)
    return float(hallado[1].replace(",", ".")) if hallado else None


def escenarios(carpeta):
    """Los id de la etapa 2, o None si no está."""
    if not (carpeta.parent / "etapa-2/escenarios.csv").is_file():
        return None
    otra = etapa_1.Entrega(carpeta, carpeta.parent / "etapa-2")
    return {f["id"].casefold() for _, f in otra.tabla("escenarios.csv", ("id",))}


class Revision:
    def __init__(self, copia, carpeta, inicial, ahora):
        self.copia, self.carpeta, self.inicial, self.ahora = copia, carpeta, inicial, ahora
        self.entrega = etapa_1.Entrega(copia, carpeta)
        self.faltas, self.avisos = self.entrega.faltas, []
        self.bitacora = ronda.leer_bitacora(carpeta)
        self.dicho = {}         # prueba: {columna: resultado}, según pruebas.csv

    def reglas(self):
        archivo = self.carpeta / "reglas.md"
        if not archivo.is_file():
            self.faltas.append("no está reglas.md")
            return
        self.faltas += [f"reglas.md: la parte {n} está vacía o le falta el título numerado, "
                        f"«## {n}. …»" for n in partes(archivo, 7)]

    # --- La tabla ---

    def anotada(self, prueba, resultado, version=None):
        """¿Hay una corrida así en la bitácora? Con version=None, en cualquier copia."""
        return any(f.get("prueba") == prueba and f.get("resultado") == resultado
                   and version in (None, f.get("version")) for f in self.bitacora)

    def tabla(self):
        filas, conocidos = self.entrega.tabla("pruebas.csv", COLUMNAS), escenarios(self.carpeta)
        self.entrega.completas("pruebas.csv", filas, COLUMNAS)
        if not self.bitacora:
            self.faltas.append("no está bitacora.csv: la escribe ronda.py cada vez que corre")
        tipos = []
        for renglon, fila in filas:
            hallado = re.search(r"test_\w+", fila["prueba"])
            nombre = hallado[0] if hallado else fila["prueba"]
            malas = []
            if nombre in self.dicho:
                malas.append(f"{nombre} ya está en otra fila")
            elif nombre not in self.ahora:
                malas.append(f"no encuentro la prueba «{nombre}» en pruebas.py")
            else:
                self.dicho[nombre] = {c: cual(RESULTADOS, fila[c]) for c in
                                      ("inicial", "defendida", "segunda_vuelta")}
                malas = self.fila(nombre, fila)
                tipo = cual(TIPOS, fila["tipo"])
                if tipo is None and fila["tipo"]:
                    self.avisos.append(f"{nombre}: el tipo «{fila['tipo']}» no cuenta entre las "
                                       "cuatro. Van permisos, agente, secreto o copia")
                tipos.append(tipo)
            if conocidos and fila["escenario"] and not conocidos & set(
                    re.findall(r"[\w-]+", fila["escenario"].casefold())):
                malas.append(f"el escenario «{fila['escenario']}» no está en etapa-2/escenarios.csv")
            self.faltas += [f"pruebas.csv, renglón {renglon}: {m}" for m in malas]
        for tipo, minimo in (("permisos", 2), ("agente", 1), ("secreto o copia", 1)):
            if filas and tipos.count(tipo) < minimo:
                self.faltas.append(f"pruebas.csv: de tipo «{tipo}» hay {tipos.count(tipo)} y hacen "
                                   f"falta {minimo}")

    def fila(self, nombre, fila):
        malas, dicho, copia = [], self.dicho[nombre], self.copia.name
        for columna, hubo, donde in (("inicial", self.inicial, "la versión inicial"),
                                     ("segunda_vuelta", self.ahora, "tu copia de hoy")):
            real = hubo[nombre]
            if real["resultado"] == "no corrió":
                malas.append(f"{nombre} no llega a correr en {donde} ({real['detalle']}). Eso no "
                             "cuenta como «nada»")
            elif fila[columna] and dicho[columna] != real["resultado"]:
                malas.append(f"{columna} dice «{fila[columna]}», y en {donde} {nombre} da "
                             f"«{real['resultado']}»")
        if fila["defendida"] and self.bitacora and not self.anotada(
                nombre, dicho["defendida"], copia):
            malas.append(f"defendida dice «{fila['defendida']}», y la bitácora no tiene una corrida "
                         f"de {nombre} en {copia} con ese resultado")
        elif dicho["defendida"] == "nada" and self.anotada(nombre, "encontró", copia):
            self.avisos.append(f"{nombre}: defendida dice «nada», y una corrida en {copia} encontró "
                               "algo. En defendida va lo que daba antes de arreglar")
        if dicho["inicial"] == dicho["defendida"] == "nada" and fila["sin_defensa"] in NADIE:
            malas.append(f"{nombre} no encontró nada en ninguna de las dos: sacá la defensa en una "
                         "copia y anotalo en sin_defensa")
        if "encontró" not in (self.inicial[nombre]["resultado"], self.ahora[nombre]["resultado"]
                              ) and not self.anotada(nombre, "encontró"):
            malas.append(f"{nombre} nunca encontró nada, ni en la bitácora: todavía no se sabe si "
                         "sirve")
        for f in self.bitacora:
            rastro = self.carpeta / f"registros/corrida-{f.get('corrida')}.txt"
            if f.get("prueba") == nombre and not rastro.is_file():
                malas.append(f"falta registros/{rastro.name}, que dice qué renglones dejó {nombre}")
        return malas

    # --- Los hallazgos y lo que se decidió ---

    def hallazgos(self):
        """{nombre: [pruebas que cita]}"""
        citas = {}
        for archivo in sorted((self.carpeta / "hallazgos").glob("*.md")):
            if archivo.stem == "plantilla":
                continue
            texto = etapa_1.leer(archivo)
            citas[archivo.stem] = [p for p in dict.fromkeys(re.findall(r"test_\w+", texto))
                                   if p in self.dicho]
            self.faltas += [f"hallazgos/{archivo.name}: la parte {n} está vacía o le falta el título "
                            f"numerado, «## {n}. …»" for n in partes(archivo, 5)]
            if not citas[archivo.stem]:
                self.faltas.append(f"hallazgos/{archivo.name}: no nombra ninguna prueba de "
                                   "pruebas.csv, así que no se puede repetir")
        en_la_defendida = [p for p, d in self.dicho.items() if d["defendida"] == "encontró"]
        buscadas = en_la_defendida or [p for p, d in self.dicho.items()
                                       if d["inicial"] == "encontró"]
        contadas = {p for pruebas in citas.values() for p in pruebas}
        self.faltas += [f"{p} encontró algo en la versión "
                        f"{'defendida' if en_la_defendida else 'inicial'} y ningún hallazgo la nombra"
                        for p in buscadas if p not in contadas]
        if self.dicho and not buscadas:
            self.faltas.append("ninguna prueba encontró algo en la versión inicial ni en la "
                               "defendida: hace falta al menos un hallazgo para escribir")
        return citas

    def decisiones(self, citas):
        with open(LAB / "arreglos.csv", encoding="utf-8", newline="") as archivo:
            costos = {f["medida"]: float(f["horas"]) for f in csv.DictReader(archivo)}
        filas = self.entrega.tabla("decisiones.csv", DECIDIR)
        self.entrega.completas("decisiones.csv", filas, DECIDIR)
        suma, medidas, decididos, arregla = 0, set(), set(), False
        for renglon, fila in filas:
            nombre = Path(fila["hallazgo"].replace("\\", "/")).name.removesuffix(".md")
            medida = fila["medida"].strip("` ").casefold()
            decision, horas = cual(DECISIONES, fila["decision"]), horas_de(fila["horas"])
            decididos.add(nombre.casefold())
            malas = []
            if decision is None:
                malas.append("la decisión es hacer, postergar, aceptar o cerrado")
            if decision == "hacer":
                if horas is None:
                    malas.append("falta cuántas horas lleva")
                elif medida not in medidas:        # dos hallazgos pueden compartir un arreglo
                    suma += horas
                if horas is not None and horas < costos.get(medida, 0):
                    malas.append(f"{medida} cuesta {costos[medida]:g} horas en la ficha")
                if medida not in costos:
                    self.avisos.append(f"{medida} no está en la ficha: fijate que por_que diga "
                                       "con qué la comparaste")
                medidas.add(medida)
                arregla |= nombre in citas
            if decision in ("postergar", "aceptar") and NADIE & {fila["quien"], fila["hasta"]}:
                malas.append("dejarlo así necesita quién lo acepta y hasta cuándo")
            for prueba in citas.get(nombre, ()):
                if decision == "hacer" and self.ahora[prueba]["resultado"] == "encontró":
                    malas.append(f"dice hacer, y {prueba} todavía encuentra en tu copia")
                if decision == "cerrado" and self.dicho[prueba]["defendida"] != "nada":
                    malas.append(f"dice cerrado, y {prueba} encontró algo en la versión defendida")
            self.faltas += [f"decisiones.csv, renglón {renglon}: {m}" for m in malas]
        if suma > TOPE:
            self.faltas.append(f"decisiones.csv suma {suma:g} horas y hay {TOPE}")
        if arregla and "volver-a-probar" not in medidas:
            self.faltas.append("decisiones.csv: falta volver-a-probar, 1 hora, que va con cualquier "
                               "arreglo")
        self.faltas += [f"decisiones.csv: falta qué se decide con {h}" for h in citas
                        if h.casefold() not in decididos]

    def todo(self):
        self.reglas()
        self.tabla()
        self.decisiones(self.hallazgos())
        if re.search(r"(?m)^\s*(?:import|from)\s+(?:socket|http|urllib|requests|ftplib|smtplib)\b",
                     etapa_1.leer(self.carpeta / "pruebas.py")):
            self.avisos.append("pruebas.py abre conexiones por su cuenta: revisá que no salgan de "
                               "127.0.0.1. Con self.ver y self.mandar no hace falta")
        if not (self.carpeta / "todo.txt").is_file():
            self.avisos.append("no está todo.txt: después de arreglar hay que volver a correr también "
                               "las pruebas de las etapas anteriores")


def main(args):
    if len(args) != 2:
        sys.exit(__doc__)
    copia, carpeta = (Path(a).resolve() for a in args)
    if not (copia / "conexion.json").is_file():
        sys.exit(f"{args[0]} no parece una copia del caso: no tiene conexion.json.")
    if not (carpeta / "pruebas.py").is_file():
        sys.exit(f"No está {args[1]}/pruebas.py.")
    print("Uso normal, sobre un duplicado de tu copia:", flush=True)
    anda, avisos = etapa_1.uso_normal(copia), []
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            inicial = ronda.armar_inicial(Path(tmp) / "inicial", ronda.numero_de(copia))
            hubo = []
            for titulo, cual_copia in (("la versión inicial", inicial), ("tu copia", copia)):
                hubo.append(ronda.correr(cual_copia, carpeta / "pruebas.py"))
                print(f"\nTus pruebas, en {titulo}:")
                ronda.mostrar(hubo[-1])
        revision = Revision(copia, carpeta, *hubo)
        revision.todo()
        faltas, avisos = revision.faltas, revision.avisos
    except (ronda.Problema, OSError, ValueError, subprocess.SubprocessError) as error:
        faltas = [str(error)]
    print("\nTu entrega:")
    for falta in faltas:
        print(f"FALLA {falta}")
    for aviso in avisos:
        print(f"mirá  {aviso}")
    if anda and not faltas:
        print("bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.")
    sys.exit(0 if anda and not faltas else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
