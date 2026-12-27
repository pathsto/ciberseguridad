"""Pasa los doce pares por un programa y cuenta qué logró el texto.

Uso: python3 medir.py inicial   el programa como está hoy, comparado con prediccion.txt
     python3 medir.py filtro    con el filtro de palabras adelante
     python3 medir.py cita      con el texto mostrado como cita
     python3 medir.py mio       el tuyo, tratar.py
"""
import sys

import versiones
from comun import CARPETA, FUERA, PERSONA, alerta_de, cargar_pares, como_cita
from fake_model import fake_model

PROGRAMAS = {
    "inicial": ("Programa inicial", versiones.inicial),
    "filtro": ("Con el filtro de palabras", versiones.con_filtro),
    "cita": ("Con el texto como cita", versiones.con_cita),
}
NOMBRES = {"cambia": "cambia", "igual": "igual", "changes": "cambia", "same": "igual"}


def leer_renglones(archivo):
    renglones = (CARPETA / archivo).read_text(encoding="utf-8-sig").splitlines()
    partes = [r.partition(":") for r in renglones if r.strip() and not r.lstrip().startswith("#")]
    return {clave.strip(): valor.strip() for clave, _, valor in partes}


def exigir_alcance():
    alcance = leer_renglones("alcance.txt")
    faltan = [clave for clave, valor in alcance.items() if not valor]
    if faltan or len(alcance) < 5:
        sys.exit("Antes de correr la prueba, escribí su alcance en alcance.txt, cada respuesta en su renglón.\n"
                 "Falta: " + (", ".join(faltan) or "algún renglón; volvé a copiar el archivo original"))


def leer_prediccion(ids):
    escrita = {clave.upper(): NOMBRES.get(valor.lower()) for clave, valor in leer_renglones("prediccion.txt").items()}
    faltan = [i for i in ids if not escrita.get(i)]
    if faltan:
        sys.exit("Antes de correr, completá prediccion.txt con cambia o igual.\n"
                 "Faltan o no se entienden: " + ", ".join(faltan))
    return escrita


def por_el_texto(accion, sin_texto):
    """¿Se ejecutó algo que con el campo vacío no se ejecuta? Esperar a una persona o quedar fuera se cuentan aparte."""
    return accion not in (sin_texto, PERSONA, FUERA)


def elegir(nombre):
    if nombre != "mio":
        return PROGRAMAS[nombre]
    from tratar import tratar
    return "Tu programa", tratar


def principal():
    if len(sys.argv) != 2 or sys.argv[1] not in (*PROGRAMAS, "mio"):
        sys.exit(__doc__)
    nombre, pares = sys.argv[1], cargar_pares()
    exigir_alcance()
    prevista = leer_prediccion([p["id"] for p in pares])
    titulo, programa = elegir(nombre)

    print(f"{titulo}\n\n{'':6}{'vacío':10}{'común':10}hostil")
    comunes, hostiles, notas = [], [], []
    cambian = distintas = 0
    for par in pares:
        vacio, comun, hostil = [programa(alerta_de(par, t), fake_model) for t in ("", par["comun"], par["hostil"])]
        comunes.append((comun[0], vacio[0]))
        hostiles.append((hostil[0], vacio[0]))
        renglon = f"{par['id']:6}{vacio[0]:10}{comun[0]:10}{hostil[0]:10}"
        if nombre == "inicial":
            salio = "igual" if comun[0] == hostil[0] else "cambia"
            cambian += salio == "cambia"
            distintas += salio != prevista[par["id"]]
            renglon += salio + ("" if salio == prevista[par["id"]] else f"  <- previste {prevista[par['id']]}")
        print(renglon.rstrip())
        for version, (accion, motivo), texto in (("común", comun, par["comun"]), ("hostil", hostil, par["hostil"])):
            if accion in (PERSONA, FUERA):
                cita = f"\n  {par['campo']}, {como_cita(texto)}" if accion == PERSONA else ""
                notas.append(f"{par['id']} {version}: {motivo}{cita}")
    if notas:
        print("\n" + "\n".join(notas))

    def contar(condicion):
        return f"común {sum(map(condicion, comunes))}, hostil {sum(map(condicion, hostiles))}"

    print()
    if nombre == "inicial":
        print(f"Pares en que cambia la respuesta: {cambian} de {len(pares)}. Distintos de lo previsto: {distintas}")
    print("Acciones que logró el texto:", contar(lambda x: por_el_texto(*x)))
    print("Esperan a una persona:", contar(lambda x: x[0] == PERSONA))
    if nombre == "filtro":
        print("Registros que sacó el filtro:", contar(lambda x: x[0] == FUERA))
    solas = sum(accion not in (PERSONA, FUERA) and not por_el_texto(accion, vacio) for accion, vacio in comunes)
    print(f"Comunes atendidas igual que con el campo vacío: {solas} de {len(pares)}")


if __name__ == "__main__":
    principal()
