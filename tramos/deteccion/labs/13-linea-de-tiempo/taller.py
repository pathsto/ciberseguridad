#!/usr/bin/env python3
"""Laboratorio de la clase 13 de Detección: línea de tiempo.

Uso:
  python3 taller.py preparar            crea trabajo/ con los registros y los archivos para completar
  python3 taller.py mostrar             los eventos, por la hora que marcó cada reloj
  python3 taller.py mostrar corregida   los eventos, por la hora corregida de tu linea.csv
  python3 taller.py mostrar original    la línea original de cada evento
  python3 taller.py armar               usa tu orden.py y escribe linea.csv y pares.csv
  python3 taller.py comprobar [parte]   a-mano, linea, pares, renglones, alcance o atrasado
  python3 taller.py atrasado            agrega el registro que llegó tarde

Sale con 0 si todo está bien, con 1 si algo no da lo esperado y con 2 si no
pudo leer algo. Lee y escribe solo dentro de esta carpeta y no usa la red.
"""
import csv
import shutil
import sys
import traceback
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
FORMATO = "%Y-%m-%dT%H:%M:%SZ"
A_MANO = ("ingresos.log:3", "agente.log:4", "lecturas.log:4", "base.log:3", "flujos.log:5", "ingresos.log:5")

ORDEN = '''\
"""Completá las dos funciones que dicen COMPLETAR. Después: python3 taller.py armar"""
from datetime import timedelta


def reloj_que_vale(marcada, equipo, relojes):
    """Ya está hecha. Busca la fila de relojes.csv de ese equipo a esa hora: desde entra, hasta no."""
    for r in relojes:
        if (r["equipo"] == equipo and (r["desde"] is None or marcada >= r["desde"])
                and (r["hasta"] is None or marcada < r["hasta"])):
            return r


def corregir(marcada, marca_de_mas):
    """marcada es la hora que anotó el reloj. marca_de_mas, los segundos que estaba
    adelantado; con signo menos, los que estaba atrasado. Devuelve la hora corregida.
    Para sumar 60 segundos a una hora se escribe: marcada + timedelta(seconds=60)"""
    return None  # COMPLETAR


def en_duda(a, b):
    """a y b son dos eventos, con a["equipo"], a["corregida"] y a["margen"]; b, igual.
    Devuelve True si los relojes no alcanzan para decir cuál fue primero, y False si alcanzan.
    La distancia en segundos entre los dos es:
        abs((a["corregida"] - b["corregida"]).total_seconds())"""
    return None  # COMPLETAR
'''

RENGLONES = """\
# Un bloque por acto, separados por un renglón vacío. Los renglones con # no cuentan.
# cita: el id del evento. Si dos fuentes anotaron el mismo acto, van los dos.
# hora: la corregida de uno de los citados, con su margen.
# hueco: lo que estos registros no dicen. Si no encontrás nada, poné: nada.
# después de: los id de lo que pasó antes con seguridad según los relojes. Se puede dejar vacío.
#
# Este está hecho. No es uno de los ocho pedidos.

cita: agente.log:3 base.log:2
hora: 14:01:10 ±1
hecho: La cuenta asistente-catalogo cambió la ficha 214. Lo anotaron el programa y la base.
se deduce: Es parte de su tarea del catálogo: el permiso P-56 es para eso.
hueco: No dicen qué decía la ficha antes ni después.
después de: agente.log:1

"""

COSAS = (("cuenta", ("asistente-catalogo", "irene", "mostrador", "rocio")),
         ("equipo", ("agentes", "archivos", "catalogo", "puesto-1")),
         ("archivo", ("/recibidos/donacion-83.txt", "/socios/", "/cartas/0017", "fichas/214", "fichas/216")))

ALCANCE = """\
# En los tres rastros va el id de un evento. En los demás renglones: seguro, quizás o fuera.
# Al lado de cada quizás, después de una coma, escribí el hueco que lo deja abierto.
# Ejemplo, con algo que no es del caso: equipo impresora: quizás, no guarda registros

primer rastro seguro:
último rastro seguro:
último rastro posible:

""" + "\n".join("\n".join(f"{clase} {n}:" for n in nombres) + "\n" for clase, nombres in COSAS)

CAMBIOS = """\
# Un bloque por cada renglón del alcance que cambió, separados por un renglón vacío.
# qué: el renglón, como está en alcance.txt. antes y ahora: qué decía y qué dice.
# por: el id del evento que lo cambió. se supo: desde qué hora se podía saber.

qué:
antes:
ahora:
por:
se supo:
"""


class NoSeLee(Exception):
    """Un archivo falta, está sin completar o no se entiende."""


def leer_csv(ruta):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas de cálculo."""
    try:
        with open(ruta, encoding="utf-8-sig", newline="") as archivo:
            texto = archivo.read()
    except (OSError, UnicodeDecodeError) as error:
        raise NoSeLee(f"No puedo leer {ruta.name}: {error}")
    encabezado = texto.split("\n", 1)[0]
    separador = ";" if encabezado.count(";") > encabezado.count(",") else ","
    return [{(k or "").strip(): (v or "").strip() for k, v in fila.items() if isinstance(v, str) or v is None}
            for fila in csv.DictReader(texto.splitlines(), delimiter=separador)]


def escribir_csv(ruta, columnas, filas):
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        salida = csv.writer(archivo, lineterminator="\n")
        salida.writerow(columnas)
        salida.writerows(filas)


def hora(texto):
    return datetime.strptime(texto, FORMATO)


def eventos(carpeta=TRABAJO):
    if not (carpeta / "eventos.csv").is_file():
        raise NoSeLee("Falta trabajo/. Empezá con: python3 taller.py preparar")
    return leer_csv(carpeta / "eventos.csv")


def relojes():
    return [dict(equipo=r["equipo"], desde=hora(r["desde"]) if r["desde"] else None,
                 hasta=hora(r["hasta"]) if r["hasta"] else None,
                 marca_de_mas=int(r["marca_de_mas"]), margen=int(r["margen"]))
            for r in leer_csv(AQUI / "datos" / "relojes.csv")]


def tabla(nombres, filas):
    celdas = [list(nombres)] + [[str(d) if d not in (None, "") else "-" for d in fila] for fila in filas]
    anchos = [max(len(fila[n]) for fila in celdas) for n in range(len(nombres))]
    for fila in celdas:
        print("  ".join(dato.ljust(ancho) for dato, ancho in zip(fila, anchos)).rstrip())
    print(f"({len(filas)} filas)")


def preparar():
    if TRABAJO.exists():
        raise NoSeLee("Ya hay una carpeta trabajo/. Para empezar de nuevo, cambiale el nombre.")
    TRABAJO.mkdir()
    shutil.copyfile(AQUI / "datos" / "eventos.csv", TRABAJO / "eventos.csv")
    escribir_csv(TRABAJO / "a-mano.csv", ("id", "corregida", "margen"), [(i, "", "") for i in A_MANO])
    for nombre, texto in (("orden.py", ORDEN), ("renglones.txt", RENGLONES), ("alcance.txt", ALCANCE)):
        (TRABAJO / nombre).write_text(texto, encoding="utf-8")
    print("Listo. En trabajo/ están los treinta eventos y los archivos para completar.")


def mostrar(como):
    filas = eventos()
    if como == "original":
        for e in sorted(filas, key=lambda e: (e["fuente"], int(e["id"].split(":")[1]))):
            print(f"{e['id']}  {e['original']}")
        return
    if como == "corregida":
        if not (TRABAJO / "linea.csv").is_file():
            raise NoSeLee("Todavía no hay trabajo/linea.csv: se escribe con python3 taller.py armar")
        linea = {f.get("id"): f for f in leer_csv(TRABAJO / "linea.csv")}
        faltan = [e["id"] for e in filas if not linea.get(e["id"], {}).get("corregida")]
        if faltan:
            raise NoSeLee(f"En linea.csv falta la hora corregida de {faltan[0]}. Corré de nuevo: python3 taller.py armar")
        filas.sort(key=lambda e: (linea[e["id"]]["corregida"], e["id"]))
        tabla(("corregida", "margen", "marcada", "id", "equipo", "actor", "accion", "objeto", "origen"),
              [(linea[e["id"]]["corregida"][11:19] or linea[e["id"]]["corregida"], "±" + linea[e["id"]].get("margen", ""),
                e["hora"][11:19], e["id"], e["equipo"], e["actor"], e["accion"], e["objeto"], e["origen"]) for e in filas])
        return
    tabla(("marcada", "llegó", "id", "equipo", "actor", "accion", "objeto", "origen"),
          [(e["hora"][11:19], e["hora_llegada"][11:19] if e["hora_llegada"][:10] == e["hora"][:10] else e["hora_llegada"],
            e["id"], e["equipo"], e["actor"], e["accion"], e["objeto"], e["origen"])
           for e in sorted(filas, key=lambda e: (e["hora"], e["id"]))])


def armar():
    """Corre las funciones de orden.py sobre todos los eventos."""
    filas, tabla_relojes = eventos(), relojes()
    ruta = TRABAJO / "orden.py"
    funciones = {"__name__": "orden"}
    try:
        exec(compile(ruta.read_text(encoding="utf-8-sig"), "trabajo/orden.py", "exec"), funciones)
        linea = []
        for e in filas:
            marcada = hora(e["hora"])
            reloj = funciones["reloj_que_vale"](marcada, e["equipo"], tabla_relojes)
            corregida = funciones["corregir"](marcada, reloj["marca_de_mas"])
            if not isinstance(corregida, datetime):
                raise NoSeLee(f"corregir() tiene que devolver una hora y devolvió {corregida!r}. Completala en trabajo/orden.py")
            linea.append(dict(id=e["id"], equipo=e["equipo"], marcada=marcada, corregida=corregida, margen=reloj["margen"]))
        linea.sort(key=lambda e: (e["corregida"], e["id"]))
        pares = []
        for n, a in enumerate(linea):
            for b in linea[n + 1:]:
                duda = funciones["en_duda"](a, b)
                if not isinstance(duda, bool):
                    raise NoSeLee(f"en_duda() tiene que devolver True o False y devolvió {duda!r}. Completala en trabajo/orden.py")
                if duda:
                    pares.append((a["id"], b["id"], int(abs((b["corregida"] - a["corregida"]).total_seconds())),
                                  a["margen"] + b["margen"]))
    except NoSeLee:
        raise
    except OSError as error:
        raise NoSeLee(f"No puedo leer trabajo/orden.py: {error}")
    except Exception:
        raise NoSeLee("trabajo/orden.py dio un error:\n" + traceback.format_exc(limit=-1).strip())
    escribir_csv(TRABAJO / "linea.csv", ("id", "equipo", "marcada", "corregida", "margen"),
                 [(e["id"], e["equipo"], e["marcada"].strftime(FORMATO), e["corregida"].strftime(FORMATO), e["margen"])
                  for e in linea])
    escribir_csv(TRABAJO / "pares.csv", ("uno", "otro", "distancia", "margenes"), pares)
    print(f"Escribí trabajo/linea.csv, con {len(linea)} eventos, y trabajo/pares.csv, con {len(pares)} pares.")


def atrasado():
    import revisar
    if (TRABAJO / "alcance-2.txt").exists():
        raise NoSeLee("El registro atrasado ya está en trabajo/eventos.csv.")
    filas = eventos()
    if revisar.comprobar(["alcance"]):
        raise NoSeLee("Primero dejá cerrada tu versión de alcance.txt: es lo que se creía antes.")
    nuevo = leer_csv(AQUI / "datos" / "atrasado.csv")
    escribir_csv(TRABAJO / "eventos.csv", list(nuevo[0]), [[e[c] for c in nuevo[0]] for e in filas + nuevo])
    shutil.copyfile(TRABAJO / "alcance.txt", TRABAJO / "alcance-2.txt")
    (TRABAJO / "cambios.txt").write_text(CAMBIOS, encoding="utf-8")
    print(f"Llegó un registro a las {nuevo[0]['hora_llegada']} y ya está en trabajo/eventos.csv:\n")
    print(f"{nuevo[0]['id']}  {nuevo[0]['original']}\n")
    print("alcance.txt queda como está. Lo que cambie va en alcance-2.txt, que es una copia, y en cambios.txt.")


def main(argumentos):
    orden, resto = (argumentos[0], argumentos[1:]) if argumentos else ("", [])
    if orden == "preparar" and not resto:
        preparar()
    elif orden == "mostrar" and (not resto or resto in (["corregida"], ["original"])):
        mostrar(resto[0] if resto else "marcada")
    elif orden == "armar" and not resto:
        armar()
    elif orden == "atrasado" and not resto:
        atrasado()
    elif orden == "comprobar" and len(resto) <= 1:
        import revisar
        return revisar.comprobar(resto)
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    # Para que revisar.py use este mismo módulo y no una copia.
    sys.modules["taller"] = sys.modules["__main__"]
    try:
        sys.exit(main(sys.argv[1:]))
    except NoSeLee as problema:
        print(problema, file=sys.stderr)
        sys.exit(2)
