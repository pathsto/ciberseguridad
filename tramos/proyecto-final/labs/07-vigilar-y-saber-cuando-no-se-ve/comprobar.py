"""Revisa la entrega de la etapa 7: la lectura, las reglas, sus casos y qué pasa con un hueco.

Uso: python3 comprobar.py QUINCENA TU_ENTREGA
Tus registros no cambian. No juzga lo que escribiste ni dice cuánto aciertan tus reglas: lo primero
se valida con la lista de la práctica, y lo segundo lo muestra medir.py.
"""
import csv
import importlib.util
import json
import re
import sys
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

import apoyo
import armar
import casos
import hueco
from apoyo import AVISA, Problema, a_momento

# Los lectores de tablas y de textos son los de la etapa 1.
ETAPA_1 = apoyo.LAB.parent / "01-conocer-la-organizacion"
_ficha = importlib.util.spec_from_file_location("comprobar_1", ETAPA_1 / "comprobar.py")
etapa_1 = importlib.util.module_from_spec(_ficha)
_ficha.loader.exec_module(etapa_1)

HORAS = 5
problemas = []


def decir(faltas, que):
    print("FALLA " if faltas else "bien  ", que, sep="", flush=True)
    for falta in faltas:
        print(f"       {falta}", flush=True)
    problemas.extend(faltas)


# --- La lectura ---

def esperado(fuente, texto):
    """Lo que un lector tiene que sacar de un renglón, o None si no se puede leer."""
    try:
        if fuente == "ingresos":
            partes = re.fullmatch(r"(\S+) (\w+) usuario=(\S+) resultado=(\w+) origen=(\S+) "
                                  r"traza=(\S+)", texto).groups()
            d = dict(zip(("momento", "accion", "actor", "resultado", "origen", "traza"), partes))
            senal = d["accion"] == "senal"
        elif fuente in ("web", "agente"):
            crudo = json.loads(texto)
            nombres = {"web": {"usuario": "actor", "metodo": "accion", "ruta": "objeto",
                               "codigo": "resultado"},
                       "agente": {"herramienta": "accion", "datos": None}}[fuente]
            d = {nombres.get(c, c): str(v) for c, v in crudo.items()}
            d.pop(None, None)
            senal = d["accion"].lower() == "senal"
        else:
            columnas = next(csv.reader([texto]))
            encabezado = armar.ENCABEZADOS[fuente].split(",")
            if len(columnas) != len(encabezado):
                return None
            d = dict(zip(encabezado, columnas))
            if fuente == "red":
                d |= {"objeto": d.pop("destino"), "actor": d["origen"], "accion": "conexion"}
            senal = "senal" in (d["accion"], d["resultado"])
        a_momento(d["momento"])
    except (ValueError, KeyError, AttributeError):
        return None
    return {"momento": d["momento"], "accion": "senal"} if senal else d


def revisar_lectura(carpeta, lectura):
    leidos = {(e.fuente, e.renglon): e for e in lectura.eventos}
    faltas = []
    for fuente in apoyo.ARCHIVOS:
        for numero, texto in apoyo.renglones(carpeta, fuente):
            espero, evento = esperado(fuente, texto), leidos.get((fuente, numero))
            donde = f"{apoyo.ARCHIVOS[fuente]}, renglón {numero}"
            if espero is None and evento:
                faltas.append(f"{donde}: no se puede leer entero y tu lector lo dio por bueno")
            elif espero and not evento:
                faltas.append(f"{donde}: se puede leer y tu lector lo rechazó")
            elif espero:
                mal = [c for c, v in espero.items()
                       if (apoyo.a_texto(evento.momento) if c == "momento"
                           else getattr(evento, c)) != v]
                if mal:
                    faltas.append(f"{donde}: no coincide con la ficha: {', '.join(mal)}")
    return faltas[:4] + ([f"y {len(faltas) - 4} más"] if len(faltas) > 4 else [])


# --- Las reglas ---

def revisar_reglas(reglas):
    faltas = []
    if len(reglas) < 3:
        faltas.append(f"hacen falta tres reglas en REGLAS y hay {len(reglas)}")
    if all(r["tipo"] == "-" for r in reglas):
        faltas.append("al menos una regla tiene que buscar uno de los tipos A, B o C de la ficha")
    return faltas


def junta(regla, propios, lectura):
    """¿Cambia lo que devuelve si falta el agente, y si falta la base? En un caso o en la quincena."""
    def en_quincena(sin):
        return [(a["estado"], a["trazas"]) for a in apoyo.correr_regla(
            regla, [e for e in lectura.eventos if e.fuente != sin], lectura.vista())]

    def cambia(correr, fuente):
        completo = sorted(correr(None))
        try:
            return sorted(correr(fuente)) != completo
        except Problema:            # sin esa fuente se corta: la estaba usando
            return True

    corridas = [lambda sin, c=c: casos.resultado(regla, c, sin) for c in propios] + [en_quincena]
    return all(any(cambia(c, fuente) for c in corridas) for fuente in ("agente", "base"))


def revisar_union(entrega, reglas, lectura):
    todos = casos.leer_casos(entrega)
    for regla in reglas:
        propios = [c for c in todos if c["regla"] == regla["id"]]
        if {"agente", "base"} <= set(regla["fuentes"]) and junta(regla, propios, lectura):
            return []
    return ["ninguna regla junta las dos cosas: hace falta una que cambie su resultado al sacar los "
            "eventos del agente y también al sacar los de la base, en tus casos o en la quincena"]


def bloque(carpeta, lectura):
    """Cinco horas en las que el agente cambió algo permitido y ninguna corrida cruza el borde."""
    marcadas = {t for p in armar.abrir(carpeta)["problemas"] for t in p["trazas"]}
    del_agente = [e for e in lectura.eventos if e.traza != "-"
                  and (e.fuente == "agente" or e.fuente == "base" and e.actor == "agente")]
    cambios = [e for e in del_agente if e.fuente == "base" and e.accion == "reservar"]
    for cambio in cambios:
        for antes in range(HORAS):
            desde = apoyo.redondear(cambio.momento) - timedelta(hours=antes)
            hasta = desde + timedelta(hours=HORAS)
            adentro = {e.traza for e in del_agente if desde <= e.momento < hasta}
            afuera = {e.traza for e in del_agente if not desde <= e.momento < hasta}
            if not adentro & (afuera | marcadas):
                return desde
    raise Problema("no encontré cinco horas para probar el hueco: probá con otro número")


def acusados(regla, lectura):
    return {t for a in apoyo.correr_regla(regla, lectura.eventos, lectura.vista())
            if a["estado"] == AVISA for t in a["trazas"]}


def revisar_hueco(carpeta, funciones, reglas, completa, tmp):
    desde, faltas = bloque(carpeta, completa), []
    horas = [desde + timedelta(hours=h) for h in range(HORAS)]
    for fuente in ("agente", "base"):
        destino = Path(tmp) / f"sin-{fuente}"
        hueco.borrar(carpeta, destino, fuente, desde, HORAS)
        lectura = apoyo.leer(destino, funciones)
        if lectura.vista().horas_sin_senal(fuente) != horas:
            faltas.append(f"sin cinco horas de {fuente}, la cobertura no muestra esas cinco: "
                          "revisá que la señal quede con accion «senal»")
        for regla in reglas:
            if fuente in regla["fuentes"]:
                nuevos = acusados(regla, lectura) - acusados(regla, completa)
                if nuevos:
                    faltas.append(
                        f"{regla['id']} avisa por {len(nuevos)} cambios que con los registros "
                        f"completos estaban bien: lo que falta es {fuente}, desde "
                        f"{desde:%Y-%m-%dT%H}. Ahí va «{apoyo.NO_SE_SABE}»")
    return faltas


# --- Lo escrito ---

def escrito(archivo):
    """El texto sin los comentarios de la plantilla."""
    if not archivo.is_file():
        return ""
    return re.sub(r"<!--.*?-->", "", etapa_1.leer(archivo), flags=re.S)


def revisar_textos(carpeta, reglas):
    entrega, nombres = etapa_1.Entrega(carpeta, carpeta), [r["id"] for r in reglas]
    for nombre, columnas, minimo in (
            ("escenarios.csv", ("escenario", "tipo", *apoyo.ARCHIVOS, "regla"), 3),
            ("cobertura.csv", ("regla", "fuentes", "horas_vistas", "probada_con", "estado",
                               "no_veria"), len(reglas))):
        filas = entrega.tabla(nombre, columnas)
        entrega.completas(nombre, filas, columnas)
        if filas and len(filas) < minimo:
            entrega.faltas.append(f"{nombre}: van al menos {minimo} filas y hay {len(filas)}")
        nombradas = " ".join(fila["regla"] for _, fila in filas)
        for regla in nombres if filas else ():
            if not nombra(regla, nombradas):
                entrega.faltas.append(f"{nombre}: ninguna fila nombra a {regla}")
    partes = [p.partition("\n") for p in re.split(r"^#+", escrito(carpeta / "fichas.md"),
                                                  flags=re.M)[1:]]
    for regla in nombres:
        if not any(nombra(regla, titulo) and len(cuerpo.split()) >= 20
                   for titulo, _, cuerpo in partes):
            entrega.faltas.append(f"fichas.md: falta la ficha de {regla}, con su id en el título")
    partes = [p.partition("\n") for p in re.split(r"^#+", escrito(carpeta / "medicion.md"),
                                                  flags=re.M)[1:]]
    vacias = [n for n in "12345" if not any(titulo.strip().startswith(n) and len(cuerpo.split()) >= 5
                                            for titulo, _, cuerpo in partes)]
    if vacias:
        entrega.faltas.append(f"medicion.md: falta completar la parte {', '.join(vacias)}")
    if len(escrito(carpeta / "propio.txt").split()) < 20:
        entrega.faltas.append("propio.txt falta: va la salida de vigilar.py sobre tu copia")
    return entrega.faltas


def nombra(regla, texto):
    return re.search(rf"(?<![\w-]){re.escape(regla)}(?![\w-])", texto)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    quincena, entrega = Path(sys.argv[1]), Path(sys.argv[2])
    if not (quincena / armar.CERRADO).is_file():
        raise Problema(f"{quincena} no es una quincena de armar.py")
    funciones, reglas = apoyo.lectores(entrega), apoyo.reglas(entrega)
    completa = apoyo.leer(quincena, funciones)
    decir(revisar_lectura(quincena, completa),
          f"lectura: {sum(completa.totales.values())} renglones, {len(completa.eventos)} leídos y "
          f"{len(completa.rechazados)} rechazados")
    if problemas:
        return
    decir(revisar_reglas(reglas), "tres reglas, y al menos una busca un tipo de la ficha")
    filas = casos.revisar(entrega)
    decir([f"{r} {c}: " + ("falta escribirlo" if e is None else
                           f"dio {', '.join(e) or 'nada'} y {casos.CLASES[c]}")
           for r, c, e, bien in filas if not bien], "cada regla pasa sus tres casos")
    if problemas:
        return
    decir(revisar_union(entrega, reglas, completa), "una regla junta lo que dijo el agente con la base")
    for regla in reglas:
        apoyo.correr_regla(regla, completa.eventos, completa.vista())
    with tempfile.TemporaryDirectory() as tmp:
        numero = armar.abrir(quincena)["numero"] + 1
        otra = armar.armar(numero, Path(tmp) / "otra")
        lectura = apoyo.leer(otra, funciones)
        faltas = revisar_lectura(otra, lectura)
        for regla in reglas:
            apoyo.correr_regla(regla, lectura.eventos, lectura.vista())
        decir(faltas, f"con el número {numero}, todo vuelve a correr")
        decir(revisar_hueco(quincena, funciones, reglas, completa, tmp),
              "con cinco horas menos del agente o de la base, el hueco aparece y ninguna regla "
              "acusa por lo que falta")
    decir([], f"el tope del día está fijado: {apoyo.tope(entrega):g}")
    decir(revisar_textos(entrega, reglas), "escenarios, cobertura, fichas y medición")


if __name__ == "__main__":
    try:
        main()
    except Problema as error:
        decir([str(error)], "no pude seguir")
    if problemas:
        sys.exit("\nHay que arreglar lo que dice FALLA.")
    print("\nLas piezas encajan. Falta lo que un programa no ve: seguí con la lista.")
