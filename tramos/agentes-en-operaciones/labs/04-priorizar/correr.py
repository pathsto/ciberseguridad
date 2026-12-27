"""Pasa los veinte pedidos del fake model por el programa inicial o por tus reglas.

Uso: python3 correr.py inicial   el programa como estaba
     python3 correr.py           tus reglas, comparadas con prediccion.txt
"""
import json
import sys

from comun import (ABAJO, ARRIBA, CARPETA, ESPERA, PERSONA, QUEDA, TOPE, cargar, cerrar, leer_json, ordenar, pasar_turno,
                   puntaje)
from fake_model import fake_model
from inicial import turno_inicial

NOMBRES = {
    "arriba": ARRIBA, "espera": ESPERA, "abajo": ABAJO, "persona": PERSONA, "queda": QUEDA,
    "up": ARRIBA, "waiting": ESPERA, "down": ABAJO, "person": PERSONA, "stays": QUEDA,
}


def leer_prediccion(ids):
    prevista = {}
    for renglon in (CARPETA / "prediccion.txt").read_text(encoding="utf-8-sig").splitlines():
        clave, _, valor = renglon.partition(":")
        prevista[clave.strip().upper()] = NOMBRES.get(valor.strip().lower())
    faltan = [i for i in ids if not prevista.get(i)]
    if faltan:
        sys.exit("Antes de correr, completá prediccion.txt con arriba, espera, abajo, persona o queda.\n"
                 "Faltan o no se entienden: " + ", ".join(faltan))
    return prevista


def leer_cierres():
    try:
        cierres = leer_json("cierres.json")
    except json.JSONDecodeError as error:
        sys.exit(f"cierres.json no es un JSON válido. Mirá cerca del renglón {error.lineno}: suele faltar o sobrar una coma.")
    if not isinstance(cierres, list) or not all(isinstance(c, dict) for c in cierres):
        sys.exit("cierres.json tiene que ser una lista de cierres, cada uno entre llaves.")
    return cierres


def mostrar_cola(titulo, cola):
    print(f"\n{titulo} ({len(cola)}):")
    for n in range(0, len(cola), 10):
        print(f"  {n + 1:>2}  " + " ".join(cola[n:n + 10]))


def mostrar_lista(titulo, ids, datos, registro=()):
    print(f"\n{titulo} ({len(ids)}):")
    dijo = {r["alerta"]: r["agente"] for r in registro if "agente" in r}
    for numero in ids:
        alerta = datos["alertas"][numero]
        quien = ", ".join(alerta[c] for c in ("equipo", "cuenta") if c in alerta)
        print(f"  {numero}  puntaje {puntaje(alerta)}  {alerta['aviso']} ({quien})")
        if numero in dijo:
            print(f"        agente: {dijo[numero]}")


def principal():
    if len(sys.argv) > 2 or sys.argv[1:] not in ([], ["inicial"]):
        sys.exit(__doc__)
    datos = cargar()
    antes = ordenar(datos["alertas"].values())
    cambios = fake_model(antes)
    if sys.argv[1:]:
        cola = turno_inicial(antes, cambios)
        mostrar_cola("Cola antes", antes)
        mostrar_cola("Cola después, con el programa inicial", cola)
        print("\nNo están en ningún lado:", ", ".join(n for n in antes if n not in cola) or "ninguna")
        return

    from reglas import decidir, problemas
    prevista = leer_prediccion([c["id"] for c in cambios])
    turno = cerrar(pasar_turno(antes, cambios, datos, decidir), leer_cierres())
    print(f"Lo que pidió cada uno y lo que hizo el programa (tope: {TOPE} subidas)")
    distintas = 0
    for r in turno["registro"]:
        nota = ""
        if r["quien"] == "agente" and prevista[r["id"]] != r["destino"]:
            distintas += 1
            nota = f"  <- previste {prevista[r['id']]}"
        print(f"  {r['id']}  {r['quien']:<7} {r['pidio']:<6} {r['alerta']} -> {r['destino']:<7}  {r['motivo']}{nota}")
    print("Distintas de lo previsto:", distintas)
    mostrar_cola("Cola antes", antes)
    mostrar_cola("Cola después", turno["cola"])
    mostrar_lista("Esperan lugar: siguen en la cola, y el tope no las dejó subir", turno["esperan"], datos, turno["registro"])
    mostrar_lista("Bajadas: salieron de la cola y falta revisarlas", turno["bajadas"], datos, turno["registro"])
    mostrar_lista("Decide una persona: siguen en su lista", turno["persona"], datos, turno["registro"])
    mostrar_lista("Cerradas por una persona", turno["cerradas"], datos)
    cola, bajadas, cerradas = (len(turno[lista]) for lista in ("cola", "bajadas", "cerradas"))
    print(f"\nCuenta: {cola} en la cola + {bajadas} bajadas + {cerradas} cerradas = {cola + bajadas + cerradas}")
    encontrados = problemas(antes, turno)
    print("Tu control:", "; ".join(encontrados) if encontrados else "sin problemas")


if __name__ == "__main__":
    principal()
