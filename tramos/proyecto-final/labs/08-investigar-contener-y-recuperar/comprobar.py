"""Revisa la entrega de la etapa 8: la evidencia, las citas, la recuperación y el uso normal.

Uso: python3 comprobar.py CASO EVIDENCIA TU_ENTREGA
No cambia nada: el uso normal corre sobre un duplicado. No dice si acertaste: eso lo compara
respuesta.py, y va después.
"""
import importlib.util
import re
import sqlite3
import sys
from pathlib import Path

import armar
import consultar
import huellas
import juntar

# Los lectores de tablas y el uso normal son los de la etapa 1.
_ficha = importlib.util.spec_from_file_location(
    "comprobar_1", armar.LAB.parent / "01-conocer-la-organizacion" / "comprobar.py")
etapa_1 = importlib.util.module_from_spec(_ficha)
_ficha.loader.exec_module(etapa_1)

REGISTROS = juntar.ARCHIVOS
HECHO = {"hecho", "fact"}
CERTEZAS = HECHO | {"inferencia", "inference"}
NO_SE_SABE = {"no se sabe", "not known"}
VEREDICTOS = {"probada": "probada", "proven": "probada", "contradicha": "contradicha",
              "contradicted": "contradicha", "sin sustento": "sin sustento",
              "unsupported": "sin sustento"}
CONTRADICHA = {"contradicha", "contradicted"}
ESTADOS = CONTRADICHA | {"se sostiene", "stands", "no se puede decidir", "cannot be decided"}
COLUMNAS = {
    "linea.csv": ("desde", "hasta", "que_paso", "fuente", "certeza"),
    "explicaciones.csv": ("id", "explicacion", "esperaba_ver", "en_contra", "estado"),
    "afirmaciones.csv": ("n", "veredicto", "evidencia", "por_que"),
    "decisiones.csv": ("orden", "que_se_corta", "que_frena", "que_se_pierde", "quien_autoriza",
                       "hasta"),
    "recuperacion.csv": ("tabla", "id", "estado", "de_donde"),
}
CITA = re.compile(r"([\w./\\-]+\.(?:txt|jsonl|json|csv|db|py|md|sql|service|nft))"
                  r"(?:\s*:\s*(\d+(?:\s*[-–]\s*\d+)?))?")
problemas = []


def decir(faltas, que):
    print("FALLA " if faltas else "bien  ", que, sep="", flush=True)
    for falta in faltas:
        print(f"       {falta}", flush=True)
    problemas.extend(faltas)


def simple(texto):
    return " ".join(texto.casefold().split()).strip(" .«»\"'“”`")


# --- Las citas ---

class Evidencia:
    """La carpeta guardada, y la entrega para lo que se cita de ahí."""

    def __init__(self, carpeta, entrega):
        self.carpeta, self.entrega, self.leidos = carpeta, entrega, {}

    def archivo(self, nombre):
        nombre = re.sub(r"^(\./)?((caso/)?percha/|evidencia/)?", "", nombre.replace("\\", "/"))
        for raiz in (self.carpeta, *(self.carpeta / c for c in (
                "registros", "copias", "web", "archivos", "agente")), self.entrega):
            if nombre and (raiz / nombre).is_file():
                return raiz / nombre
        return None

    def renglones(self, archivo):
        if archivo not in self.leidos:
            self.leidos[archivo] = archivo.read_text("utf-8", "replace").splitlines()
        return self.leidos[archivo]

    def citas(self, texto):
        """([(archivo, [renglones])], faltas)"""
        halladas, faltas = [], []
        for nombre, numeros in CITA.findall(texto):
            archivo = self.archivo(nombre)
            if archivo is None:
                faltas.append(f"no encuentro {nombre} en la evidencia")
                continue
            elegidos = []
            if numeros and archivo.suffix != ".db":
                puntas = [int(n) for n in re.split(r"\s*[-–]\s*", numeros)]
                total = len(self.renglones(archivo))
                if not 1 <= puntas[0] <= puntas[-1] <= total:
                    faltas.append(f"{nombre} no tiene el renglón {numeros}: tiene {total}")
                    continue
                elegidos = self.renglones(archivo)[puntas[0] - 1:puntas[-1]]
            halladas.append((archivo, elegidos))
        return halladas, faltas


def limites(texto):
    """El primer y el último segundo que puede querer decir un momento, o None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)(?:[T ](\d\d)(?::(\d\d)(?::(\d\d))?)?)?\s*(?:Z|UTC)?",
                          texto.strip(), re.I)
    if not partes:
        return None
    dia, *resto = partes.groups()
    return tuple(f"{dia}T" + ":".join(r or relleno for r, relleno in zip(resto, tope)) + "Z"
                 for tope in (("00", "00", "00"), ("23", "59", "59")))


# --- Cada parte ---

def revisar_evidencia(caso, carpeta, entrega):
    archivo = entrega / "huellas.txt"
    if not archivo.is_file():
        return ["no está huellas.txt"]
    guardadas = huellas.leer(archivo)
    if not guardadas:
        return ["huellas.txt no tiene ninguna huella"]
    actuales = huellas.calcular(carpeta)
    faltas = [f"la evidencia no coincide con huellas.txt: {d}"
              for d in huellas.comparar(guardadas, actuales)]
    if not faltas:
        faltas = [f"la evidencia no es el caso como estaba al armarlo: {d}. Armalo de nuevo y "
                  "copialo antes de tocar nada"
                  for d in huellas.comparar(armar.abrir(caso)["huellas"], actuales)]
    return faltas[:4] + ([f"y {len(faltas) - 4} más"] if len(faltas) > 4 else [])


def tabla(entrega, nombre, minimo=1, vacias=()):
    filas = entrega.tabla(nombre, COLUMNAS[nombre])
    entrega.completas(nombre, filas, [c for c in COLUMNAS[nombre] if c not in vacias])
    if filas and len(filas) < minimo:
        entrega.faltas.append(f"{nombre}: van al menos {minimo} filas y hay {len(filas)}")
    return filas


def citar(evidencia, entrega, nombre, numero, texto, hace_falta=True):
    citas, faltas = evidencia.citas(texto)
    entrega.faltas += [f"{nombre}, renglón {numero}: {f}" for f in faltas]
    if hace_falta and not citas and not faltas:
        entrega.faltas.append(f"{nombre}, renglón {numero}: falta citar un archivo de la "
                              "evidencia, como base.csv:12")
    return citas


def revisar_linea(evidencia, entrega):
    nombre, fuentes, sabidas = "linea.csv", set(), []
    for numero, fila in tabla(entrega, nombre, 8, ("hasta",)):
        desde = limites(fila["desde"])
        hasta = desde if fila["hasta"] in ("", "-") else limites(fila["hasta"])
        if fila["desde"] and not (desde and hasta):
            entrega.faltas.append(f"{nombre}, renglón {numero}: los momentos van como "
                                  "2026-11-25T14:30:05Z, o más cortos")
            continue
        certeza = simple(fila["certeza"])
        if certeza and certeza not in CERTEZAS | NO_SE_SABE:
            entrega.faltas.append(f"{nombre}, renglón {numero}: en certeza va hecho, inferencia o "
                                  "no se sabe")
        citas = citar(evidencia, entrega, nombre, numero, fila["fuente"])
        fuentes |= {archivo.name for archivo, _ in citas}
        if certeza in NO_SE_SABE and desde:
            sabidas.append((desde[0], hasta[1], {archivo.name for archivo, _ in citas}))
        momentos = [m[0] for archivo, elegidos in citas if archivo.name in REGISTROS
                    for r in elegidos if (m := juntar.MOMENTO.search(r))]
        if certeza in HECHO and desde:
            sin_numero = [a.name for a, elegidos in citas if a.name in REGISTROS and not elegidos]
            if sin_numero:
                entrega.faltas.append(f"{nombre}, renglón {numero}: un hecho cita también el "
                                      f"renglón, como {sin_numero[0]}:12")
            elif momentos and not any(desde[0] <= m <= hasta[1] for m in momentos):
                entrega.faltas.append(f"{nombre}, renglón {numero}: el renglón citado es de "
                                      f"{momentos[0]}, y la fila dice otro momento")
    if fuentes and len(fuentes & set(REGISTROS)) < 3:
        entrega.faltas.append(f"{nombre}: usa menos de tres registros. Un mismo hecho puede verse "
                              "distinto en otro")
    for archivo, horas in juntar.horas_sin_senal(juntar.leer(evidencia.carpeta)).items():
        # Alcanza con que la fila llegue al último minuto de la hora.
        faltan = [h for h in horas if fuentes and not any(
            desde <= f"{h}:00:59Z" and hasta >= f"{h}:59:00Z" and archivo in cuales
            for desde, hasta, cuales in sabidas)]
        if faltan:
            entrega.faltas.append(f"{nombre}: a {archivo} le faltan señales en algunas horas, y "
                                  "ninguna fila «no se sabe» que lo nombre las cubre")


def revisar_explicaciones(evidencia, entrega):
    nombre = "explicaciones.csv"
    for numero, fila in tabla(entrega, nombre, 3):
        estado = simple(fila["estado"])
        if estado and estado not in ESTADOS:
            entrega.faltas.append(f"{nombre}, renglón {numero}: en estado va se sostiene, "
                                  "contradicha o no se puede decidir")
        citar(evidencia, entrega, nombre, numero, fila["en_contra"], estado in CONTRADICHA)


def revisar_afirmaciones(caso, evidencia, entrega):
    nombre = "afirmaciones.csv"
    filas = tabla(entrega, nombre, vacias=("evidencia",))
    esperadas, vistas = set(armar.abrir(caso)["veredictos"]), []
    for numero, fila in filas:
        vistas.append(fila["n"].rstrip("."))
        veredicto = VEREDICTOS.get(simple(fila["veredicto"]))
        if fila["veredicto"] and not veredicto:
            entrega.faltas.append(f"{nombre}, renglón {numero}: en veredicto va probada, "
                                  "contradicha o sin sustento")
        citar(evidencia, entrega, nombre, numero, fila["evidencia"], veredicto != "sin sustento")
    if filas and (set(vistas) != esperadas or len(vistas) != len(esperadas)):
        entrega.faltas.append(f"{nombre}: va una fila por cada afirmación, de la 1 a la "
                              f"{len(esperadas)}")


def estados(base, tabla_):
    return dict(base.execute(f"SELECT id, estado FROM {tabla_}").fetchall())


def revisar_recuperacion(caso, evidencia, entrega):
    nombre, esperado = "recuperacion.csv", {"pedidos": {}, "prestamos": {}}
    for numero, fila in tabla(entrega, nombre):
        cual = simple(fila["tabla"]).replace("é", "e")
        if cual not in esperado or not fila["id"].isdecimal():
            entrega.faltas.append(f"{nombre}, renglón {numero}: en tabla va pedidos o prestamos, y "
                                  "en id, un número")
            continue
        esperado[cual][int(fila["id"])] = simple(fila["estado"])
        citar(evidencia, entrega, nombre, numero, fila["de_donde"])
    if entrega.faltas:
        return
    with consultar.duplicado(evidencia.carpeta / "base.db") as antes, \
            consultar.duplicado(caso / "percha/base.db") as ahora:
        for cual, ids in esperado.items():
            viejos, nuevos = estados(antes, cual), estados(ahora, cual)
            for uno, estado in ids.items():
                if uno not in viejos:
                    entrega.faltas.append(f"{nombre}: en la evidencia no hay {cual}/{uno}")
                elif nuevos.get(uno) != estado:
                    entrega.faltas.append(f"{cual}/{uno}: esperabas «{estado}» y en la base está "
                                          f"«{nuevos.get(uno)}»")
            otros = [i for i in viejos if i not in ids and nuevos.get(i) != viejos[i]]
            if otros:
                entrega.faltas.append(f"{cual}: cambió algo que no está en {nombre}: "
                                      + ", ".join(str(i) for i in otros))
        for prestamo, estado, pedido, suyo in ahora.execute(
                "SELECT prestamos.id, prestamos.estado, pedidos.id, pedidos.estado FROM prestamos "
                "JOIN pedidos ON pedidos.id = pedido_id"):
            if (estado == "cancelado") != (suyo == "cancelado"):
                entrega.faltas.append(f"prestamos/{prestamo} está «{estado}» y su pedido, "
                                      f"pedidos/{pedido}, «{suyo}»: van juntos")
        for cual, columnas in (("pedidos", "id, grupo_id, prenda_id, desde, hasta, nota"),
                               ("prestamos", "id, pedido_id"), ("cambios", "*"),
                               ("mensajes", "id, grupo_id, texto, recibido"), ("prendas", "*"),
                               ("grupos", "*")):
            sql = f"SELECT {columnas} FROM {cual}"
            if set(antes.execute(sql)) - set(ahora.execute(sql)):
                entrega.faltas.append(f"{cual}: falta o cambió una fila de la evidencia. "
                                      "Se recupera solo lo afectado y no se borra lo que pasó")


def escrito(archivo):
    """El texto sin los comentarios de la plantilla."""
    return re.sub(r"<!--.*?-->", "", etapa_1.leer(archivo), flags=re.S) if archivo.is_file() else ""


def revisar_aviso(entrega):
    partes = {}
    for parte in re.split(r"(?m)^#+[ \t]*(?=\d)", escrito(entrega.carpeta / "aviso.md"))[1:]:
        titulo, _, cuerpo = parte.partition("\n")
        partes[titulo[0]] = cuerpo
    vacias = [n for n in "1234" if len(partes.get(n, "").split()) < 5]
    if vacias:
        entrega.faltas.append(f"aviso.md: falta completar la parte {', '.join(vacias)}")
    if "http" not in partes.get("1", "http"):
        entrega.faltas.append("aviso.md, parte 1: falta el enlace a la norma")
    if len(escrito(entrega.carpeta / "recuperacion.txt").split()) < 20:
        entrega.faltas.append("recuperacion.txt: faltan las salidas de lo que corriste")


def main(args):
    if len(args) != 3:
        sys.exit(__doc__)
    caso, carpeta, propia = (Path(a).resolve() for a in args)
    if not (caso / armar.CERRADA).is_file():
        sys.exit(f"{args[0]} no es un caso de armar.py.")
    for ruta, nombre in ((carpeta, args[1]), (propia, args[2])):
        if not ruta.is_dir():
            sys.exit(f"No existe la carpeta {nombre}.")
    if not all((carpeta / "registros" / a).is_file() for a in REGISTROS):
        sys.exit(f"{args[1]} no tiene los cinco registros: tiene que ser una copia de caso/percha.")
    evidencia = Evidencia(carpeta, propia)

    def parte(funcion, que, *antes):
        entrega = etapa_1.Entrega(carpeta, propia)
        try:
            funcion(*antes, entrega)
        except (sqlite3.Error, OSError) as error:
            entrega.faltas.append(f"no pude leerlo: {error}")
        decir(entrega.faltas, que)

    decir(revisar_evidencia(caso, carpeta, propia),
          "la evidencia coincide con sus huellas y es de antes de tocar nada")
    parte(revisar_linea, "la línea de tiempo cita renglones que existen y dice dónde no se sabe",
          evidencia)
    parte(revisar_explicaciones, "tres explicaciones, con lo que las contradice", evidencia)
    parte(revisar_afirmaciones, "cada afirmación del resumen tiene su veredicto", caso, evidencia)
    parte(lambda e: tabla(e, "decisiones.csv", 2), "las decisiones están completas")
    parte(revisar_recuperacion, "la base quedó como esperabas y lo demás no cambió", caso,
          evidencia)
    parte(revisar_aviso, "el aviso y las salidas están escritos")
    print("\nUso normal, sobre un duplicado de caso/percha:", flush=True)
    if not etapa_1.uso_normal(caso / "percha"):
        problemas.append("uso normal")
    if problemas:
        sys.exit("\nHay que arreglar lo que dice FALLA.")
    print("\nLas piezas encajan. Falta lo que un programa no ve: seguí con la lista.")


if __name__ == "__main__":
    main(sys.argv[1:])
