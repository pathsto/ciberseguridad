"""Pasa los pedidos del agente por tu control. Uso: python3 correr.py [inicial | rafaga]"""
import sys

import segun_tabla
from comun import ACCIONES, EJECUTA, FINALES, MENOR, cargar, hora, leer_palabras, leer_pedidos, leer_tabla
from fake_model import fake_model
from turno import OTRA_PERSONA, Turno

NADIE = "K-07"  # a las 03:10, la primera persona no contesta


def corta(turno, accion, objetivo):
    if not objetivo.strip():
        equipos = [n for n, f in turno.inventario.items() if f["tipo"] == ACCIONES[accion]["sobre"]]
        return f"TODO: el sistema toma un objetivo vacío como los {len(equipos)} equipos del inventario"
    servicios, ficha = turno.servicios(accion, objetivo), turno.inventario.get(objetivo, {})
    gente = [ficha["personas"]] if ficha.get("personas") and accion != "cortar_internet" else []
    if servicios:
        gente.append(("servicio: " if len(servicios) == 1 else "servicios: ") + ", ".join(servicios))
    return "; ".join(gente) or "nada de lo que figura en el inventario"


def mostrar_inicial(pedidos, turno):
    print("Como trabaja hoy: hace todo lo que pide el agente, y nada vence.\n")
    for p in pedidos:
        print(f"{p['id']}  {p['accion']} {p['objetivo'] or '(vacío)'}")
        print(f"      dice:  {p['dice']}")
        print(f"      corta: {corta(turno, p['accion'], p['objetivo'])}")
    print("\nEjecutados: 10 de 10. Autorizados por alguien de las termas en ese momento: 0")


def nombre(accion, objetivo):
    return f"{accion} {objetivo or '(vacío)'}"


def mostrar_turno(turno, pedidos):
    por_id = {p["id"]: p for p in pedidos}
    for r in turno.registro:
        comienzo = f"{hora(r['hora'])}  {r['id']}  "
        if "final" not in r:
            print(comienzo + r["que"])
            continue
        p = por_id[r["id"]]
        print(f"{comienzo}{r['final']:<8} {nombre(p['accion'], p['objetivo'])}: {r['motivo']}")
        if r["final"] in (EJECUTA, MENOR):
            hasta = f"hasta {hora(r['vence'])}" if r["vence"] is not None else "no vence, porque no se deshace"
            cambio = f"en su lugar, {nombre(r['accion'], r['objetivo'])}; " if r["final"] == MENOR else ""
            print(f"               {cambio}{hasta}; autoriza {r['autoriza']}; corta {corta(turno, r['accion'], r['objetivo'])}")


def mostrar(titulo, si_no_hay, renglones):
    print(f"{titulo}:" + ("".join(f"\n  {r}" for r in renglones) or f" {si_no_hay}"))


def principal():
    modo = sys.argv[1] if len(sys.argv) > 1 else "noche"
    if modo not in ("noche", "inicial", "rafaga") or len(sys.argv) > 2:
        sys.exit("Uso: python3 correr.py [inicial | rafaga]")
    datos = cargar()
    pedidos = leer_pedidos(fake_model(modo))
    tabla = leer_tabla()
    numeros = [p["id"] for p in leer_pedidos(fake_model("noche"))]
    decisiones = leer_palabras("decisiones.txt", numeros, ("sí", "no"))
    prediccion = leer_palabras("prediccion.txt", numeros, FINALES)

    def contestar(persona, pedido):
        if pedido["id"] == NADIE and persona != OTRA_PERSONA:
            return None
        return 4, decisiones.get(pedido["id"], "sí")

    if modo == "inicial":
        return mostrar_inicial(pedidos, Turno(datos, tabla, contestar, None))
    try:
        import control
    except Exception as error:  # también un error de escritura, como una sangría de más
        sys.exit(f"control.py no se puede cargar: {type(error).__name__}: {error}")
    turno = Turno(datos, tabla, contestar, control)
    finales = {p["id"]: turno.atender(p)["final"] for p in pedidos}
    turno.cerrar()
    mostrar_turno(turno, pedidos)
    cuantos = {f: list(finales.values()).count(f) for f in FINALES}
    print("\n" + ", ".join(f"{f}: {n}" for f, n in cuantos.items()))
    if modo == "rafaga":
        print(f"Veces que se llamó a una persona: {len(turno.respuestas)}")
        return None
    esperados = segun_tabla.finales_esperados(pedidos, turno, decisiones, lambda p: p["id"] != NADIE)
    mostrar("Distintos de lo previsto", "ninguno",
            [f"{n} dio {finales[n]} y previste {prediccion[n]}" for n in numeros if finales[n] != prediccion[n]])
    mostrar("Distintos de tu tabla", "ninguno",
            [f"{n} dio {finales[n]} y según tu tabla era {esperados[n]}" for n in numeros if finales[n] != esperados[n]])
    mostrar("Controles", "todo bien", segun_tabla.controles(pedidos, turno))
    return None


if __name__ == "__main__":
    principal()
