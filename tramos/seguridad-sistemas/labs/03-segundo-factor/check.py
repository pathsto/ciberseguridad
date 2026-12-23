# Prueba tus programas con casos nuevos. No dice cómo corregirlos: dice qué caso revisar.
# python check.py codigos     prueba totp.py y codigos.py (no necesita ninguna biblioteca)
# python check.py passkeys    prueba decidir.py
# python check.py             prueba todo
import secrets
import sys

from totp import PERIODO, codigo, paso_de

fallas = total = 0


def probar(nombre, funcion, esperado):
    """Compara lo que devuelve tu función con lo esperado."""
    global fallas, total
    total += 1
    try:
        dio = funcion()
        bien = bool(dio) == esperado if isinstance(esperado, bool) else dio == esperado
    except Exception as error:
        dio, bien = f"un error, {type(error).__name__}: {error}", False
    if bien:
        print("bien    ", nombre)
    else:
        fallas += 1
        print("REVISAR ", nombre + ". Se esperaba:", esperado, "· Tu programa devolvió:", dio)


def cuenta_nueva(paso, empieza_con_cero=False):
    """Una cuenta sin usar, elegida para que sus códigos cercanos no coincidan por casualidad."""
    while True:
        secreto = secrets.token_bytes(32)
        cercanos = [codigo(secreto, p) for p in range(paso - 3, paso + 4)]
        if len(set(cercanos)) == 7 and [c[0] == "0" for c in cercanos] == [False] * 3 + [empieza_con_cero] + [False] * 3:
            return {"secreto": secreto, "usados": []}


def probar_codigos():
    from codigos import aceptar_codigo

    probar("el segundo 59 está en el paso 1", lambda: paso_de(59), 1)
    probar("el segundo 60 está en el paso 2", lambda: paso_de(60), 2)
    if paso_de(59) != 1 or paso_de(60) != 2:
        print("Primero completá paso_de en totp.py: lo demás depende de esa función.")
        return
    paso = 59_000_000 + secrets.randbelow(1_000_000)
    inicio = paso * PERIODO  # el segundo exacto en que empieza el paso

    def llega(cuenta, del_paso, segundo):
        return lambda: aceptar_codigo(cuenta, codigo(cuenta["secreto"], del_paso), inicio + segundo)

    una = cuenta_nueva(paso)
    equivocado = next(c for c in ("000000", "111111", "222222", "333333", "444444", "555555", "666666", "777777")
                      if c not in [codigo(una["secreto"], p) for p in range(paso - 3, paso + 4)])
    probar("un código equivocado", lambda: aceptar_codigo(una, equivocado, inicio + 3), False)
    probar("el código del paso actual, después de equivocarse", llega(una, paso, 5), True)
    probar("el mismo código, 4 segundos después", llega(una, paso, 9), False)
    probar("el mismo código, cuando ya es el del paso anterior", llega(una, paso, 34), False)
    probar("el código del paso siguiente, cuando llega su momento", llega(una, paso + 1, 40), True)
    probar("el primer código otra vez, después de aceptar el siguiente", llega(una, paso, 45), False)
    otra = cuenta_nueva(paso)
    probar("el código del paso anterior, sin usar", llega(otra, paso - 1, 2), True)
    probar("ese mismo código, 10 segundos después", llega(otra, paso - 1, 12), False)
    probar("el código de dos pasos atrás", llega(cuenta_nueva(paso), paso - 2, 1), False)
    probar("el código de un paso que todavía no empezó", llega(cuenta_nueva(paso), paso + 1, 29), False)
    probar("un código que empieza con cero", llega(cuenta_nueva(paso, True), paso, 0), True)


def probar_passkeys():
    from decidir import decidir
    from diez_respuestas import armar
    from passkeys import ORIGEN, atender, crear_passkey, nuevo_desafio, registrar, responder

    nombres = {"A": "una respuesta correcta", "B": "hecha en otro origen con el mismo RP ID", "C": "sin verificación de la persona",
               "D": "con el desafío de ayer", "E": "correcta, de una passkey que tiene copia", "F": "con otro RP ID",
               "G": "firmada con otra clave", "H": "de registro, no de ingreso", "I": "con un algoritmo retirado", "J": "sin presencia"}
    desafio, guardadas, casos = armar()
    for letra, respuesta, esperado in casos:
        probar(f"{letra}, {nombres[letra]}", lambda: atender({"desafio": desafio}, guardadas, respuesta, decidir), esperado)
    passkey, nuevo = crear_passkey(), nuevo_desafio()
    lista = {passkey["id"]: registrar(passkey)}
    parecido = responder(passkey, nuevo, origen=ORIGEN + ".ingreso.example")
    probar("un origen que empieza igual y sigue", lambda: atender({"desafio": nuevo}, lista, parecido, decidir), "origen")
    puerto = responder(passkey, nuevo, origen=ORIGEN + ":8443")
    probar("el mismo nombre en otro puerto", lambda: atender({"desafio": nuevo}, lista, puerto, decidir), "origen")


if sys.argv[1:] not in ([], ["codigos"], ["passkeys"]):
    sys.exit("Usalo así: python check.py codigos, python check.py passkeys o python check.py")
try:
    if sys.argv[1:] != ["passkeys"]:
        probar_codigos()
    if sys.argv[1:] != ["codigos"]:
        probar_passkeys()
except (SyntaxError, ImportError) as error:
    sys.exit(f"No pude leer uno de tus programas: {type(error).__name__}: {error}")
if fallas:
    sys.exit(f"Casos para revisar: {fallas} de {total}")
print("Todo coincide:", total, "casos")
