# Compara tu tabla con las fichas del caso y con el orden de la clase.
# Uso: python3 revisar.py datos         solo lo que copiaste de las fichas
#      python3 revisar.py               todo
#      python3 revisar.py subir T-01    qué pasa si comprobar esa tarea lleva más minutos
import json
import math
import re
import sys

from comun import CON, DATOS, DECISIONES, MINUTOS, TAREAS, huella, leer_tabla, leer_umbral, leer_valor, limpiar
from decidir import decidir

# Lo que podés elegir, con tu motivo, cuando el orden da otra cosa: siempre dejar menos suelto al modelo.
MAS_PRUDENTE = {"regla": ("persona",), "hace": ("propone", "persona"), "propone": ("persona",), "persona": ()}


def escribir(numero):
    return f"{numero:g}".replace(".", ",")


def leer_datos(clave, textos, revisar):
    """Los ocho datos de una tarea, ya leídos; anota en revisar los que no se entienden."""
    datos = {}
    for campo in DATOS:
        try:
            datos[campo] = leer_valor(campo, textos.get(campo, ""))
        except ValueError as falla:
            revisar.append(f"{clave}, {campo}: {falla}")
    return datos


def comparar_con_fichas(clave, datos, huellas, revisar):
    for campo, valor in datos.items():
        if campo == "nota":
            valor = "nadie" if valor == "nadie" else "alguien"
        elif campo in MINUTOS:
            valor = escribir(valor)
        # Lo que no está en huellas.json no cambia ninguna decisión del caso, y no se revisa.
        esperada = huellas.get(f"{clave}/{campo}")
        if esperada and esperada != huella(clave, campo, valor):
            revisar.append(f"{clave}, {campo}: no es lo que dice la ficha. Volvé a leerla")


def revisar_vuelta(clave, texto, datos, umbral, revisar):
    """Cambia el dato que escribiste y mira si el orden decide otra cosa."""
    partes = re.fullmatch(r"([^=]+?)\s*=\s*(.+)", texto)
    campo = limpiar(partes[1]) if partes else ""
    if campo not in DATOS:
        revisar.append(f"{clave}, vuelta: va un dato de la ficha y su valor nuevo, por ejemplo «hacer = 90»")
        return
    try:
        nuevo = leer_valor(campo, partes[2])
    except ValueError as falla:
        revisar.append(f"{clave}, vuelta: en {campo} {falla}")
        return
    if decidir({**datos, campo: nuevo}, umbral)[:2] == decidir(datos, umbral)[:2]:
        revisar.append(f"{clave}, vuelta: con {campo} = {partes[2]}, el orden decide lo mismo")


def subir(clave, datos, umbral):
    decision, con, _ = decidir(datos, umbral)
    if decision not in ("hace", "propone"):
        sys.exit(f"{clave}: con tus datos el orden da «{decision}». Elegí una que un modelo haga o proponga")
    limite = math.ceil(umbral * datos["hacer"] / 100)
    print(f"{clave}: hacerla lleva {escribir(datos['hacer'])} minutos y tu umbral es {umbral} %")
    print("comprobar  parte  decisión")
    for minutos in sorted({datos["comprobar"], max(datos["comprobar"], limite - 1), limite}):
        nueva = decidir({**datos, "comprobar": minutos}, umbral)
        print(f"{escribir(minutos):>5} min  {minutos * 100 / datos['hacer']:4.0f} %  {nueva[0]}" + (f", con {nueva[1]}" if nueva[1] != "-" else ""))


def main(argumentos):
    texto_umbral, tabla = leer_tabla()
    umbral = leer_umbral(texto_umbral)
    with open("huellas.json", encoding="utf-8") as archivo:
        huellas = json.load(archivo)
    revisar = []

    if argumentos[:1] == ["subir"]:
        clave = argumentos[1].upper()
        datos = leer_datos(clave, tabla[clave], revisar)
        if revisar:
            sys.exit("\n".join(revisar))
        return subir(clave, datos, umbral)

    solo_datos = argumentos == ["datos"]
    if not solo_datos:
        print(f"Umbral: {umbral} %")
        print("tarea  comprobar/hacer  el orden             vos                  pregunta que decide")
    for clave in TAREAS:
        textos, antes = tabla[clave], len(revisar)
        datos = leer_datos(clave, textos, revisar)
        entendidos = len(revisar) == antes
        comparar_con_fichas(clave, datos, huellas, revisar)
        if solo_datos:
            continue
        if not entendidos:
            print(f"{clave}   faltan datos")
            continue

        decision, con, pregunta = decidir(datos, umbral)
        tuya = DECISIONES.get(limpiar(textos.get("decision", "")))
        tu_con = CON.get(limpiar(textos.get("con", "")))
        parte = datos["comprobar"] * 100 / datos["hacer"]
        orden = decision + (f", con {con}" if con != "-" else "")
        vos = (tuya or "?") + (f", con {tu_con or '?'}" if tu_con != "-" else "")
        print(f"{clave}   {parte:9.0f} %      {orden:<21}{vos:<21} {pregunta}")

        if tuya is None:
            revisar.append(f"{clave}, decisión: va regla, persona, hace o propone")
        elif tuya != decision:
            if tuya not in MAS_PRUDENTE[decision]:
                revisar.append(f"{clave}, decisión: decidiste otra cosa que el orden. Mirá la última columna")
            elif not limpiar(textos.get("me aparto", "")):
                revisar.append(f"{clave}, decisión: es más prudente que el orden. Vale si agregás un renglón «me aparto:» con el motivo")
        if tu_con is None:
            revisar.append(f"{clave}, con: va llamada, agente o -")
        elif tuya in ("regla", "persona") and tu_con != "-":
            revisar.append(f"{clave}, con: si no trabaja un modelo, va -")
        elif tuya in ("hace", "propone") and tu_con != ("agente" if datos["recorrido"] == "depende" else "llamada"):
            revisar.append(f"{clave}, con: no sale de lo que anotaste en recorrido")
        revisar_vuelta(clave, textos.get("vuelta", ""), datos, umbral, revisar)
        if not limpiar(textos.get("como", "")):
            revisar.append(f"{clave}, cómo: está vacío")

    for renglon in revisar:
        print("REVISAR ", renglon)
    if revisar:
        sys.exit(f"Para revisar: {len(revisar)}")
    if solo_datos:
        print("Los datos coinciden con las fichas.")
    else:
        print("Todo coincide. Lo que escribiste en «cómo» y en «me aparto» no lo juzga un programa: comparalo con la solución.")


if __name__ == "__main__":
    args = sys.argv[1:]
    subir_bien = len(args) == 2 and args[0] == "subir" and args[1].upper() in TAREAS
    if args not in ([], ["datos"]) and not subir_bien:
        sys.exit("Uso: python3 revisar.py   |   python3 revisar.py datos   |   python3 revisar.py subir T-01")
    main(args)
