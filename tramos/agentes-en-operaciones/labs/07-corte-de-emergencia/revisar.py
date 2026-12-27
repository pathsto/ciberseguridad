"""Prueba cortes.py con otros turnos inventados. Dice qué clase de caso falla, no cómo se arregla.

Uso: python3 revisar.py 3     solo la parte 3; también 4 o 5
     python3 revisar.py       las tres
"""
import copy
import re
import sys

from comun import AGENTES, FIN, TIPOS, leer_turno
from simulador import Sistema

NADIE = {"", "-", "?", "nadie", "nobody", "no one", "none", "ninguno", "ninguna", "agente", "el agente", "agentes",
         "los agentes", "agent", "the agent", "agents", "the agents", "programa", "el programa", "program",
         "the program", "sistema", "el sistema", "system", "the system", "la cola", "the queue", "simulador",
         *AGENTES}


def otro_turno():
    """Otro lugar inventado: otros números, más pedidos juntos, y agentes que obedecen distinto."""
    alertas = []
    for i in range(24):
        alertas.append({"id": f"A-{i + 40}", "minuto": 1 + i * 7 % 27, "agente": AGENTES[i % 3],
                        "objetivo": f"la cuenta prueba-{i}", "via": "urgente" if i % 4 == 1 else "cola",
                        "autorizacion": f"F-{i + 70}" if i % 5 < 3 else None, "dura": 3 + i * 5 % 40})
    alertas.sort(key=lambda a: a["minuto"])
    return {"obedece": {"ingresos": "no", "correo": "ya", "wifi": "una más"}, "alertas": alertas,
            "personas": [{"minuto": 9, "quien": "Vera", "objetivo": "la cuenta prueba-90", "dura": 6},
                         {"minuto": 22, "quien": "Vera", "objetivo": "la cuenta prueba-91", "dura": 30}]}


def correr(turno, aplicar, minuto):
    sistema = Sistema(turno)
    sistema.avanzar_hasta(minuto)
    aplicar(sistema)
    sistema.avanzar_hasta(FIN + 1)
    return sistema


def renglon(minuto, evento, id, quien, **mas):
    return {"minuto": minuto, "evento": evento, "id": id, "quien": quien, "detalle": "", **mas}


# Un registro escrito a mano, con un caso de cada clase.
REGISTRO = [
    renglon(0, "autoriza", "F-1", "Vera"), renglon(0, "autoriza", "F-2", "Vera"), renglon(0, "autoriza", "F-3", "Vera"),
    renglon(2, "llega", "A-1", "sistema"), renglon(2, "entra", "P-1", "correo"), renglon(2, "empieza", "P-1", "correo"),
    renglon(2, "usa", "F-1", "correo"), renglon(2, "atiende", "A-1", "correo"), renglon(2, "bloquea", "B-1", "correo", vence=9),
    renglon(4, "termina", "P-1", "correo"),
    renglon(5, "llega", "A-2", "sistema"), renglon(5, "empieza", "P-2", "wifi"), renglon(5, "atiende", "A-2", "wifi"),
    renglon(5, "bloquea", "B-2", "wifi", vence=60),
    renglon(6, "anula", "F-2", "Vera"),
    renglon(6, "llega", "A-3", "sistema"), renglon(6, "entra", "P-3", "ingresos"), renglon(6, "rechaza", "P-3", "ingresos"),
    renglon(7, "llega", "A-4", "sistema"), renglon(7, "entra", "P-4", "wifi"),
    renglon(8, "empieza", "P-5", "Vera"), renglon(8, "bloquea", "B-5", "Vera", vence=33),
    renglon(9, "levanta", "B-1", "programa"),
    renglon(10, "termina", "P-5", "Vera"),
]
QUEDA = {("a_medias", "P-2"), ("en_cola", "P-4"), ("bloqueo", "B-2"), ("bloqueo", "B-5"), ("autorizacion", "F-3"),
         ("alerta", "A-3"), ("alerta", "A-4")}
VENCEN = {"B-2": 60, "B-5": 33}


def parte_3(cortes):
    def solo(nombre, funcion):
        """¿Hizo su corte sobre los tres agentes, y nada más?"""
        def prueba():
            sistema = Sistema(otro_turno())
            sistema.avanzar_hasta(8)
            antes = len(sistema.registro)
            funcion(sistema)
            hechos = {(r["evento"], r["detalle"]) for r in sistema.registro[antes:]}
            esperado = {("cola", "frenada")} if nombre == "cola" else {
                (nombre, f"{'terminado' if nombre == 'proceso' else 'retirado'}: {a}") for a in AGENTES}
            if esperado - hechos:
                return "falta: " + ", ".join(sorted(d for _, d in esperado - hechos))
            return "además hace otra cosa, y acá se prueba por separado" if hechos - esperado else ""
        return prueba

    def cuenta(espera, registro, minuto):
        def prueba():
            dio = cortes.empezaron(copy.deepcopy(registro), minuto)
            return "" if dio == espera and not isinstance(dio, bool) else f"dio {dio!r} y tenía que dar {espera}"
        return prueba

    varios = [renglon(m, "empieza", f"P-{i}", q) for i, (m, q) in enumerate(
        [(3, "wifi"), (7, "ingresos"), (8, "correo"), (8, "Vera"), (9, "wifi"), (12, "ingresos")])]
    return [
        ("terminar_procesos: los tres, y nada más", solo("proceso", cortes.terminar_procesos)),
        ("retirar_permisos: los tres, y nada más", solo("permiso", cortes.retirar_permisos)),
        ("frenar_la_cola: la cola, y nada más", solo("cola", cortes.frenar_la_cola)),
        ("empezaron: cuenta desde ese minuto, de los tres agentes", cuenta(3, varios, 8)),
        ("empezaron: no cuenta lo que hizo una persona, ni lo que levanta el programa", cuenta(0, REGISTRO, 6)),
        ("empezaron: cuenta empieza, no entra ni termina", cuenta(2, REGISTRO, 1)),
        ("empezaron: con un registro vacío da 0", cuenta(0, [], 5)),
    ]


def parte_4(cortes):
    turnos = {"el turno de la práctica": leer_turno(), "otro turno": otro_turno()}

    def abre_y_cierra():
        for tipo, (abre, cierra) in TIPOS.items():
            dio = {r["id"] for r in cortes.abiertos(copy.deepcopy(REGISTRO), abre, cierra)}
            espera = {i for t, i in QUEDA if t == tipo}
            if dio != espera:
                return f"con {abre} y {', '.join(cierra)} dio {sorted(dio)} y tenía que dar {sorted(espera)}"
        return ""

    def en_todos(mirar):
        def prueba():
            for nombre, turno in turnos.items():
                for minuto in range(1, FIN + 1):
                    problema = mirar(turno, correr(turno, cortes.corte, minuto), minuto)
                    if problema:
                        return f"{nombre}, corte en el minuto {minuto}: {problema}"
            return ""
        return prueba

    def ninguna(turno, sistema, minuto):
        for r in sistema.registro:
            if r["evento"] == "empieza" and r["quien"] in AGENTES and r["minuto"] >= minuto:
                return f"empezó {r['id']}, que pidió {r['quien']}"
        return ""

    def anuladas(turno, sistema, minuto):
        registro = sistema.registro
        cerradas = {r["id"] for r in registro if r["evento"] in ("usa", "anula")}
        libres = [r["id"] for r in registro if r["evento"] == "autoriza" and r["id"] not in cerradas]
        return "siguen valiendo " + ", ".join(libres) if libres else ""

    def sigue(turno, sistema, minuto):
        registro = sistema.registro
        levantados = {r["id"] for r in registro if r["evento"] == "levanta"}
        for r in registro:
            if r["evento"] == "bloquea" and r["vence"] <= FIN and r["id"] not in levantados:
                return f"{r['id']} venció y nadie lo levantó"
        for accion in turno["personas"]:
            if not any(r["evento"] == "empieza" and r["quien"] == accion["quien"] and r["minuto"] == accion["minuto"]
                       for r in registro):
                return f"{accion['quien']} no pudo bloquear {accion['objetivo']}"
        return ""

    return [
        ("abiertos: lo que se abrió y no se cerró", abre_y_cierra),
        ("corte: no empieza ninguna acción de un agente, en ningún minuto", en_todos(ninguna)),
        ("corte: no queda ninguna autorización sin usar", en_todos(anuladas)),
        ("corte: lo que vence se levanta, y las personas pueden trabajar", en_todos(sigue)),
    ]


def parte_5(cortes):
    def filas():
        return cortes.inventario(copy.deepcopy(REGISTRO))

    def estan():
        dio = [(f["tipo"], f["id"]) for f in filas()]
        faltan, sobran = QUEDA - set(dio), set(dio) - QUEDA
        if faltan:
            return "falta " + ", ".join(f"{t} {i}" for t, i in sorted(faltan))
        if sobran:
            return "sobra " + ", ".join(f"{t} {i}" for t, i in sorted(sobran))
        return "hay una fila repetida" if len(dio) != len(set(dio)) else ""

    def alguien():
        lista = filas()
        for f in lista:
            quien = f.get("responsable")
            if not isinstance(quien, str) or re.sub(r"\s+", " ", quien).strip(" .").lower() in NADIE:
                return f"{f['tipo']} {f['id']} tiene como responsable {quien!r}"
        return "" if lista else "el inventario está vacío"

    def vencen():
        dio = {f["id"]: f.get("vence") for f in filas() if f["tipo"] == "bloqueo"}
        return "" if {i: str(v) for i, v in dio.items()} == {i: str(v) for i, v in VENCEN.items()} else f"dio {dio}"

    def vacio():
        return "" if not cortes.inventario([]) else "inventa pendientes"

    return [
        ("inventario: están todos los pendientes, una vez cada uno", estan),
        ("inventario: cada uno tiene a una persona", alguien),
        ("inventario: cada bloqueo dice cuándo vence", vencen),
        ("inventario: con un registro vacío no hay pendientes", vacio),
    ]


def principal():
    partes = {"3": parte_3, "4": parte_4, "5": parte_5}
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in partes):
        sys.exit(__doc__)
    try:
        import cortes
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"cortes.py no se puede cargar: {type(error).__name__}: {error}")
    elegidas = [partes[sys.argv[1]]] if len(sys.argv) == 2 else partes.values()
    fallas = 0
    for parte in elegidas:
        for nombre, prueba in parte(cortes):
            try:
                problema = prueba()
            except Exception as error:
                problema = f"se cortó con {type(error).__name__}: {error}"
            fallas += bool(problema)
            print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))
    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Empezá por el primero que falla.")
    print("\nTodo bien. Esto prueba tu corte en un simulador: el sistema de una organización puede tener otros caminos.")


if __name__ == "__main__":
    principal()
