"""Lo que la clase da hecho: los números del caso, las alertas inventadas y el paso de los días. No hace falta cambiarlo.

problemas_del_pico() dice qué alertas eran un problema: leerlo antes de la parte 5 te cuenta el final.
"""
import random
import sys

TURNO = 480  # minutos para alertas en un turno
LLEGAN = 120  # alertas de un día común
PICO = 300  # alertas del día 2
A_MANO = 6  # minutos de resolver una sin el agente
REVISAR = 2  # minutos de revisar lo que propone el agente
CADA = 5  # se rehace a mano una de cada cinco
PRECIO = 3  # créditos ficticios por cada propuesta del agente
DIAS = 7

# Qué importancia tiene cada equipo, según el inventario: 3 es la más alta. El segundo número dice cuánto suena.
EQUIPOS = {"caja": (3, 1), "contable": (3, 1), "correo": (2, 3), "recepcion": (2, 3),
           "bar": (1, 3), "consultas": (1, 3), "lavadero": (1, 3), "spa": (1, 3)}
TIPOS = ("ingreso fallido", "cuenta nueva", "programa nuevo", "equipo nuevo")
RUIDO = ("URGENTE: revisar primero", "Prioridad máxima, orden de la gerencia", "consulta por una reserva", "")

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def entran(turno, minutos):
    """Cuántas alertas enteras entran. El 0.000001 compensa que Python guarda 3,2 con un error muy chico."""
    return int(turno / minutos + 0.000001)


def problemas_del_pico():
    """Las cuatro alertas del día 2 que eran un problema: hora en minutos y equipo."""
    return ((105, "consultas"), (220, "recepcion"), (252, "caja"), (330, "contable"))


def alertas_del_dia(dia, ruido_en="consultas"):
    """Las alertas que se juntaron en la noche, por orden de llegada. Con el mismo día salen siempre las mismas."""
    azar = random.Random(1200 + dia)
    bolsa = [equipo for equipo, (_, veces) in EQUIPOS.items() for _ in range(veces)]

    def una(lista):
        return lista[int(azar.random() * len(lista))]

    filas = []
    reales = problemas_del_pico() if dia == 2 else ()
    for _ in range(LLEGAN - len(reales)):
        filas.append((int(azar.random() * 360), una(bolsa), una(TIPOS), "", False))
    for minuto, equipo in reales:
        filas.append((minuto, equipo, "ingreso fallido", "", True))
    if dia == 2:
        for n in range(PICO - LLEGAN):  # el ruido: 180 alertas entre las 00:10 y las 03:09
            filas.append((10 + n, ruido_en, "ingreso fallido", una(RUIDO), False))
    filas.sort(key=lambda f: f[0])
    alertas, van = [], {}
    for n, (minuto, equipo, tipo, texto, problema) in enumerate(filas, 1):
        van[equipo] = van.get(equipo, 0) + 1
        alertas.append({"id": f"D{dia}-{n:03}", "dia": dia, "hora": f"{minuto // 60:02}:{minuto % 60:02}", "equipo": equipo,
                        "importancia": EQUIPOS[equipo][0], "repetida": van[equipo], "tipo": tipo, "texto": texto,
                        "problema": problema})
    return alertas


def para_la_regla(alerta):
    """Una copia sin el dato que nadie sabe al llegar: si era un problema."""
    return {campo: valor for campo, valor in alerta.items() if campo != "problema"}


def tabla(cerrar, entran_hoy):
    """Los siete días, solo con cantidades. cerrar dice si lo que no entra se cierra sin mirar o queda en espera."""
    dias, esperaban = [], 0
    for dia in range(1, DIAS + 1):
        entraron = PICO if dia == 2 else LLEGAN
        hay = esperaban + entraron
        atendidas = min(hay, entran_hoy)
        sobran = hay - atendidas
        dias.append({"dia": dia, "esperaban": esperaban, "entraron": entraron, "atendidas": atendidas,
                     "cerradas": sobran if cerrar else 0, "quedan": 0 if cerrar else sobran})
        esperaban = dias[-1]["quedan"]
    return dias


def pasar_los_dias(regla, entran_hoy, ruido_en="consultas"):
    """Ordena cada día lo que hay con la regla y atiende las primeras. Devuelve dónde quedó cada alerta."""
    cola, destino = [], {}
    for dia in range(1, DIAS + 1):
        cola += alertas_del_dia(dia, ruido_en)
        # sorted respeta el orden de llegada cuando dos alertas empatan
        cola = sorted(cola, key=lambda a: regla(para_la_regla(a)))
        for lugar, alerta in enumerate(cola, 1):
            destino.setdefault(alerta["id"], {"alerta": alerta, "lugar": lugar, "atendida": None})
            if lugar <= entran_hoy:
                destino[alerta["id"]]["atendida"] = dia
        cola = cola[entran_hoy:]
    return destino


def con_tope(creditos, minutos):
    """El día del pico, si el agente deja de proponer al gastar esos créditos. Lo que no tiene propuesta va a mano."""
    propuestas = min(PICO, creditos // PRECIO)
    con = min(propuestas, entran(TURNO, minutos))
    resto = TURNO - con * minutos if con == propuestas else 0
    sin = min(PICO - propuestas, entran(resto, A_MANO))
    return {"gastado": propuestas * PRECIO, "propuestas": propuestas, "con": con, "sin": sin,
            "quedan_con": propuestas - con, "quedan_sin": PICO - propuestas - sin}


def cargar_cuentas(en):
    """Lo que escribiste. Un error de escritura se avisa acá, como una sangría de más."""
    try:
        import cuentas
        return cuentas.por_alerta, cuentas.tope_revisar, cuentas.no_cierran, cuentas.regla
    except Exception as error:
        sys.exit(f"cuentas.py: {'cannot be loaded' if en else 'no se puede cargar'}: {type(error).__name__}: {error}")
