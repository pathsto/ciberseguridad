"""Lo llama check.sh. Trae la regla de agrupación resuelta: abrilo al terminar la parte 4."""
import csv
import random
import sys
from itertools import product

from apoyo import ESCALA, FACTORES, TRABAJO, leer, minutos, resumir
from cargar import cargar, explicar


class Falta(Exception):
    pass


def agrupar(alertas):
    """La regla de la clase: misma identidad conocida, mismo equipo y hasta 30 minutos entre una y la siguiente."""
    casos = []
    for a in sorted(alertas, key=lambda a: (a["hora"], a["id"])):
        for caso in casos:
            b = caso[-1]
            if a["identidad"] and (a["identidad"], a["equipo"]) == (b["identidad"], b["equipo"]) and minutos(b, a) <= 30:
                caso.append(a)
                break
        else:
            casos.append([a])
    return casos


def grupos(casos):
    return {frozenset(a["id"] for a in caso) for caso in casos}


# ---- mano ----
def mano(alertas):
    archivo = TRABAJO / "mano.csv"
    if not archivo.exists():
        raise Falta("No hay trabajo/mano.csv: corré bash preparar.sh")
    texto = archivo.read_text(encoding="utf-8-sig").replace(";", ",")
    puesto = {}
    for n, fila in enumerate(csv.reader(texto.splitlines()), 1):
        fila = [c.strip().upper() for c in fila]
        if not any(fila) or fila[0] == "ALERTA":
            continue
        if len(fila) < 2 or not fila[1]:
            raise Falta(f"mano.csv, renglón {n}: a {fila[0]} le falta el caso")
        if len(fila) > 2 and any(fila[2:]):
            raise Falta(f"mano.csv, renglón {n}: {fila[0]} va en un solo caso")
        if fila[0] in puesto:
            raise Falta(f"mano.csv, renglón {n}: {fila[0]} está dos veces, y va en un solo caso")
        puesto[fila[0]] = fila[1]
    quince = alertas[:15]
    ids = [a["id"] for a in quince]
    for i in ids:
        if i not in puesto:
            raise Falta(f"mano.csv: no está {i}")
    for i in puesto:
        if i not in ids:
            raise Falta(f"mano.csv: {i} no es una de las primeras quince")
    revisar = []
    for caso in agrupar(quince):
        bien = {a["id"] for a in caso}
        for i in bien:
            suyo = {j for j in ids if puesto[j] == puesto[i]}
            if suyo - bien:
                revisar.append(f"{i}: en su caso hay alguna que no va con ella")
            elif bien - suyo:
                revisar.append(f"{i}: le falta alguna que va con ella")
    if revisar:
        raise Falta("\n".join(sorted(revisar)) + "\nVolvé a la regla: identidad conocida, equipo y minutos desde la anterior del mismo caso.")
    print(f"Bien: las quince están en {len(set(puesto.values()))} casos, cada una en uno solo.")


# ---- casos ----
def alerta(i, hora, identidad="ana", equipo="uno", dia=19):
    return dict(id=i, hora=f"2026-11-{dia}T{hora}Z", identidad=identidad, equipo=equipo, origen="10.4.1.99", regla="r",
                gravedad="media", importancia="media", evidencia="indicio", espera="igual", previsto="", detalle="")


SITUACIONES = (
    ("30 minutos justos", [alerta("X1", "10:00:00"), alerta("X2", "10:30:00")]),
    ("30 minutos y un segundo", [alerta("X1", "10:00:00"), alerta("X2", "10:30:01")]),
    ("tres seguidas, a 20 minutos una de otra", [alerta("X1", "10:00:00"), alerta("X2", "10:20:00"), alerta("X3", "10:40:00")]),
    ("dos identidades mezcladas en un equipo", [alerta("X1", "10:00:00"), alerta("X2", "10:01:00", "beto"), alerta("X3", "10:02:00")]),
    ("la misma identidad en dos equipos", [alerta("X1", "10:00:00"), alerta("X2", "10:01:00", equipo="dos")]),
    ("dos alertas sin identidad", [alerta("X1", "10:00:00", ""), alerta("X2", "10:01:00", "")]),
    ("la vuelta después de una pausa larga", [alerta("X1", "10:00:00"), alerta("X2", "11:00:00"), alerta("X3", "11:10:00")]),
    ("un caso que cruza la medianoche", [alerta("X1", "23:50:00"), alerta("X2", "00:10:00", dia=20)]),
)


def mezclas(lista, veces=20):
    azar = random.Random(10)
    for _ in range(veces):
        otra = list(lista)
        azar.shuffle(otra)
        yield otra


def casos(alertas):
    modulo = cargar()
    for nombre, lista in SITUACIONES:
        halla = modulo.agrupar([dict(a) for a in lista])
        if grupos(halla) != grupos(agrupar(lista)):
            quiere = " | ".join(" ".join(a["id"] for a in c) for c in agrupar(lista))
            salio = " | ".join(" ".join(a["id"] for a in c) for c in halla)
            raise Falta(f"Agrupar, «{nombre}»: salió {salio or 'nada'} y va {quiere}")
    for lista in [alertas, *mezclas(alertas)]:
        halla = modulo.agrupar(lista)
        vistas = sorted(a["id"] for c in halla for a in c)
        if vistas != sorted(a["id"] for a in alertas):
            raise Falta("Agrupar: hay alertas que faltan o que están en dos casos")
        if grupos(halla) != grupos(agrupar(alertas)):
            raise Falta("Agrupar: con las mismas alertas en otro orden salen otros casos")
    print(f"Bien: {len(alertas)} alertas en {len(agrupar(alertas))} casos, cada una en uno solo.")


# ---- cola ----
def un_caso(alertas, **cambios):
    caso = resumir([a for a in alertas if a["id"] == "A05"])
    caso.update(cambios)
    return caso


def cola(alertas):
    modulo = cargar()
    casos(alertas)
    pesos = getattr(modulo, "PESOS", {})
    if set(pesos) != set(FACTORES) or not all(isinstance(p, (int, float)) and p > 0 for p in pesos.values()):
        raise Falta("PESOS: cada factor lleva un número mayor que cero")
    clave = modulo.clave

    # 1. Más arriba en la escala nunca baja a un caso, y cada factor cambia algo alguna vez.
    for factor in FACTORES:
        otros = [f for f in FACTORES if f != factor]
        importa = pesa = False
        for valores in product(*(ESCALA[f] for f in otros)):
            fijo = dict(zip(otros, valores))
            alto, medio, bajo = (clave(un_caso(alertas, **fijo, **{factor: v})) for v in ESCALA[factor])
            if medio < alto or bajo < medio:
                raise Falta(f"Clave: un caso con {factor} más alta queda después de uno igual con {factor} más baja")
            importa = importa or alto < bajo
            # 2. Un dato que falta no es lo mismo que el valor más bajo.
            vacio = clave(un_caso(alertas, **fijo, **{factor: ""}))
            if vacio > bajo:
                raise Falta(f"Clave: sin {factor}, un caso baja más que con «{ESCALA[factor][-1]}»")
            pesa = pesa or vacio < bajo
        if not importa:
            raise Falta(f"Clave: {factor} no cambia nunca el orden")
        if not pesa:
            raise Falta(f"Clave: sin {factor}, un caso queda igual que con «{ESCALA[factor][-1]}». Que falte no quiere decir que sea poco")
        # 3. Lo que falta se ve.
        if list(modulo.falta(un_caso(alertas, **{factor: ""}))) != [factor]:
            raise Falta(f"Falta: un caso sin {factor} tiene que decir que falta {factor}, y nada más")
    if list(modulo.falta(un_caso(alertas))):
        raise Falta("Falta: un caso con todos los datos dice que le falta algo")

    # 4. Lo que el calendario explica entero va después que un caso igual sin explicar.
    if not clave(un_caso(alertas)) < clave(un_caso(alertas, previsto=True)):
        raise Falta("Clave: un caso previsto tiene que ir después de uno igual que nadie explica")

    # 5. Los mismos datos dan el mismo orden, lleguen como lleguen.
    orden = [c["id"] for c in modulo.cola(alertas)]
    if sorted(orden) != sorted(resumir(c)["id"] for c in agrupar(alertas)):
        raise Falta("Cola: faltan casos o hay casos repetidos")
    resumidos = [resumir(c) for c in agrupar(alertas)]
    for otras, otros_casos in zip(mezclas(alertas), mezclas(resumidos)):
        for otro in ([c["id"] for c in modulo.cola(otras)], [c["id"] for c in sorted(otros_casos, key=clave)]):
            if otro != orden:
                a, b = next((x, y) for x, y in zip(orden, otro) if x != y)
                raise Falta(f"Clave: con los mismos casos en otro orden, {a} y {b} cambian de lugar. Tienen la misma clave: falta algo que decida el empate")
    print("Bien: el mismo orden siempre, y lo que falta se ve.")
    con_huecos = [c["id"] for c in modulo.cola(alertas) if modulo.falta(c)]
    print("Casos con un dato que falta: " + ", ".join(con_huecos))
    print("El orden es tuyo: esto no dice si tus pesos son buenos.")


def main(que):
    alertas = leer()
    partes = {"mano": [mano], "casos": [casos], "cola": [cola], "todo": [mano, cola]}[que]
    bien = True
    for parte in partes:
        print(f"== {parte.__name__}")
        try:
            parte([dict(a) for a in alertas])
        except Falta as error:
            print(error)
            bien = False
        except Exception as error:
            print(explicar(error))
            bien = False
    return 0 if bien else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
