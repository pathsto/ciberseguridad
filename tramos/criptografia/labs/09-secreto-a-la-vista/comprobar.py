"""Prueba las tres funciones de tu copia de camino.py, con números distintos en cada corrida.

No muestra la solución: dice qué prueba no pasó.

Uso: comprobar.py [ARCHIVO]    si no decís cuál, trabajo/camino.py
"""
import os
import random
import runpy
import sys


def intentar(funcion, *datos):
    """Llama a la función. Si falla, devuelve el error en lugar de cortar."""
    try:
        return funcion(*datos)
    except Exception as error:
        return error


def con_error(resultados, pista):
    """Si la función se cortó, muestra ese error, que ayuda más que la pista."""
    for uno in resultados:
        if isinstance(uno, Exception):
            return f"La función se cortó con {type(uno).__name__}: {uno}"
    return pista


def revisar(codigo):
    """Devuelve la lista de pruebas: (nombre, si pasó, qué mirar)."""
    p, publica, huella = codigo["P"], codigo["publica"], codigo["huella"]
    acordar, camino, misma_clave = codigo["acordar"], codigo["camino"], codigo["misma_clave"]
    claves = [publica(numero) for numero in random.sample(range(20, 5000), 4)]
    pruebas = []

    numeros = [random.randrange(20, 3000) for _ in claves]
    dieron = [intentar(acordar, numero, clave) for numero, clave in zip(numeros, claves)]
    bien = dieron == [pow(clave, numero, p) for numero, clave in zip(numeros, claves)]
    pruebas.append(("acordar calcula el secreto con la clave que llegó", bien,
                    con_error(dieron, "Es la misma cuenta que hiciste a mano: la clave que llegó, elevada a tu número, y el resto al dividir por P.")))

    de_la_repetidora = publica(codigo["NUMERO_REPETIDORA"])
    propias = [publica(codigo["NUMERO_BASE"]), publica(codigo["NUMERO_BARCO"])]
    llegan = [intentar(camino, clave) for clave in propias + claves]
    if llegan == propias + claves:
        pista = "Las claves llegan sin cambios. Dejá puesta la sustitución y volvé a correr."
    else:
        pista = "En los dos sentidos tiene que llegar la clave pública que corresponde a NUMERO_REPETIDORA."
    pruebas.append(("camino sustituye las dos claves", all(una == de_la_repetidora for una in llegan), con_error(llegan, pista)))

    buenas = [intentar(misma_clave, huella(clave), clave) for clave in claves]
    pruebas.append(("misma_clave acepta la huella que corresponde", all(una is True for una in buenas),
                    con_error(buenas, "Con la huella de la misma clave tiene que devolver True.")))

    malas = [intentar(misma_clave, huella(claves[0]), claves[1])]
    dictada = huella(claves[2])
    for lugar in (0, 6, len(dictada) - 1):
        otra = "0" if dictada[lugar] != "0" else "1"
        malas.append(intentar(misma_clave, dictada[:lugar] + otra + dictada[lugar + 1:], claves[2]))
    malas.append(intentar(misma_clave, dictada[:4], claves[2]))
    pruebas.append(("misma_clave rechaza una huella distinta", all(una is False for una in malas),
                    con_error(malas, "Tiene que devolver False aunque la diferencia esté en un solo carácter. ¿Compara la huella completa?")))
    return pruebas


if __name__ == "__main__":
    archivo = sys.argv[1] if len(sys.argv) > 1 else os.path.join("trabajo", "camino.py")
    if not os.path.exists(archivo):
        sys.exit(f"No encuentro {archivo}. Copiá camino.py a la carpeta trabajo.")
    fallas = 0
    for nombre, paso, pista in revisar(runpy.run_path(archivo)):
        print("bien   " if paso else "REVISAR", nombre)
        if not paso:
            fallas += 1
            print("        ", pista)
    if fallas:
        sys.exit(1)
    print("Todo pasa.")
