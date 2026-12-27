#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh: python3 probar.py COPIA CLASE"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"


def correr(*args, codigo=0, dice=(), calla=()):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in calla:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    return salida


def leer(ruta):
    return (copia / ruta).read_text(encoding="utf-8")


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def de_nuevo(lengua="es", con_solucion=True):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("registro.py", "preparar", *(["en"] if lengua == "en" else []))
    if con_solucion:
        poner("busquedas.py", leer("solucion/busquedas.py"))
        for tabla in ("linea", "ocho", "casos", "museo"):
            poner(f"{tabla}.csv", leer(f"solucion/{tabla}{'.en' if lengua == 'en' else ''}.csv"))


def cambio(texto, *pares):
    for viejo, nuevo in pares:
        assert viejo in texto, viejo
        texto = texto.replace(viejo, nuevo, 1)
    return texto


# 1. Lo publicado, en los dos idiomas: sin completar, con la solución, y cada bloque de la clase.
bloques = 0
for lengua in ("es", "en"):
    es = lengua == "es"
    de_nuevo(lengua, con_solucion=False)
    correr("revisar.py", "busquedas", codigo=1, dice=["hueco 1, 2, 3" if es else "Gap 1, 2, 3"])
    correr("registro.py", "buscar", "red", codigo=1, dice=["hueco 1, 2, 3" if es else "Gap 1, 2, 3"])
    correr("revisar.py", "ocho", codigo=1, dice=["1, 2, 3, 4, 5, 6, 7, 8"])
    correr("revisar.py", "linea", codigo=1, dice=["14"])
    correr("revisar.py", "museo", codigo=1)
    correr("registro.py", "preparar", codigo=1)
    de_nuevo(lengua)
    salidas = [correr("revisar.py", dice=["no falta nada" if es else "nothing is missing"], calla=["aviso", "note "])]
    salidas += [correr("revisar.py", p) for p in ("linea", "ocho", "busquedas", "casos", "museo")]
    codigo = leer("solucion/busquedas.py")
    for archivo in sorted(clase.glob("*.md" if es else "*.en.md")):
        if es and archivo.name.endswith(".en.md"):
            continue
        contenido = archivo.read_text(encoding="utf-8")
        ordenes = set(re.findall(r"python3 (registro\.py (?:lista|ver|buscar) [a-z][^`\n]*)", contenido))
        salidas += [correr(*o.split()) for o in sorted(ordenes)]
        for tipo, bloque in re.findall(r"^ *```(json|text|python)\n(.*?)^ *```", contenido, re.M | re.S):
            bloque = bloque.rstrip()
            if tipo == "json":
                json.loads(bloque)
            elif tipo == "python":
                assert bloque in codigo, f"{archivo.name}: este código no es el de la solución\n{bloque}"
            else:
                assert any(bloque in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{bloque}"
            bloques += 1
print(f"lo publicado: bien, en los dos idiomas. {bloques} bloques")

# 2. Lo que la clase afirma sobre los registros.
registros = {c: {e["eventID"]: e for e in json.loads(leer(f"{c}/registro.json"))["Records"]} for c in ("red", "museo", "taller")}
for eventos in registros.values():
    assert [e["eventTime"] for e in eventos.values()] != sorted(e["eventTime"] for e in eventos.values())
assert len(registros["red"]) == 18
r, m, tt = registros["red"], registros["museo"], registros["taller"]
assert r["r-10"]["requestParameters"] == r["r-06"]["requestParameters"] and "errorCode" in r["r-10"] and "errorCode" not in r["r-06"]
apagado, encendido = r["r-01"]["eventTime"], r["r-08"]["eventTime"]
assert apagado < r["r-06"]["eventTime"] < r["r-04"]["eventTime"] < encendido
assert all(e["eventTime"] < apagado for e in r.values() if e["eventCategory"] == "Data")
tomas = [e for e in r.values() if e["eventName"] == "AssumeRole" and "errorCode" not in e and e["eventTime"] < r["r-06"]["eventTime"]]
assert sorted(e["requestParameters"]["roleSessionName"] for e in tomas) == ["asistente-consultas", "copias", "nahuel"]
assert {m[i]["requestParameters"]["roleSessionName"] for i in ("m-02", "m-04")} == {"web"} and len({m[i]["sourceIPAddress"] for i in ("m-02", "m-04", "m-05")}) == 1
assert max(m.values(), key=lambda e: e["eventTime"])["eventName"] == "StopLogging"
for nombre in ("error.md", "error.en.md"):
    filas = re.findall(r"^\| (t-\d\d) \| (\S+) \| .*? \| (\S+) \| `(\w+)`.*\| (`AccessDenied`)? ?\|$", (clase / nombre).read_text(encoding="utf-8"), re.M)
    assert {f[0] for f in filas} == set(tt), filas
    for nombre_evento, hora, ip, pedido, error in filas:
        e = tt[nombre_evento]
        assert (hora, ip, pedido, bool(error)) == (e["eventTime"][11:19], e["sourceIPAddress"], e["eventName"], "errorCode" in e), nombre_evento
tapado = correr("registro.py", "ver", "red", "r-10", "--sin-sesion") + correr("registro.py", "lista", "red", "--sin-sesion")
assert "mantenimiento/asistente" not in tapado and "???" in tapado
print("los registros dicen lo que la clase afirma: bien")

# 3. Otras entregas que cumplen, en los dos idiomas.
B = leer("solucion/busquedas.py")
buenas = {
    "programa con bucles": ("busquedas.py", 'def salio_bien(evento):\n    return not evento.get("errorCode")\n\n\ndef cambios_de_politica(eventos):\n    lista = []\n    for evento in eventos:\n        if evento["eventName"] == "PutBucketPolicy" or evento["eventName"] == "DeleteBucketPolicy":\n            if salio_bien(evento):\n                lista.append(evento)\n    return lista\n\n\ndef registros_apagados(eventos):\n    from piezas import archivos_elegidos\n    return (e for e in eventos if salio_bien(e) and (e["eventName"] in {"StopLogging", "DeleteTrail"} or e["eventName"] == "PutEventSelectors" and len(archivos_elegidos(e)) == 0))\n'),
    "línea de siete, con punto y coma": ("linea.csv", "evento;hora;quien;desde;que;resultado;campo\nr-01;12:38;Nahuel;203.0.113.24;apaga las lecturas;Hecho;requestParameters\nR-05;14:02;el agente asistente-consultas;198.51.100.40 (servidor);toma el rol;hecho;eventName\nr-10;14:06;asistente-consultas;198.51.100.40;pide abrir;rechazado (AccessDenied);errorMessage\nr-2;14:09;mantenimiento/asistente-consultas;198.51.100.40;apaga el bloqueo;aceptado;BlockPublicPolicy\nr-06;14:11;mantenimiento/asistente-consultas;198.51.100.40;abre;hecho;errorCode (no está)\nr-04;17:02;mantenimiento/nahuel;203.0.113.24;prende el bloqueo;hecho;PublicAccessBlockConfiguration\nr-14;17:06;mantenimiento/nahuel;203.0.113.24;saca la línea;hecho;bucketPolicy\n"),
    "ocho, con otras palabras": ("ocho.csv", "afirmacion,veredicto,evento,campo,falta,explicacion\n8,La muestra un campo,r-11,userIdentity.accountId y errorCode,,\n1,Muestra,r-06,arn,,\n2,La contradice un campo,r-06,sourceIPAddress,,\n3,No se puede saber con esto,r-01,dataResources,las lecturas de esas horas,había puesto que la contradice\n4,no se sabe,,,el chat,\n5,contradice,r-10,errorMessage,,\n6,la muestra,r-01 y r-06,eventTime,,\n7,No se puede saber,,,preguntarle,\n"),
    "museo, con otras palabras": ("museo.csv", "afirmacion,veredicto,evento,campo,falta,explicacion\n1,no se puede saber,m-05,arn,quién abrió cada sesión,\n2,la muestra,m-05,userIdentity.arn,,\n3,la contradice,m-01,errorMessage,,\n4,no se puede saber,m-03,eventName,lo de después,\n5,no se puede saber,,,la política anterior,\n"),
    "casos que alcanzan": ("casos.csv", "busqueda,evento,previsto,porque,explicacion\ncambios de política,r-16,si,cambió copias,\npolítica,r-12,no,es otro pedido,\nregistros apagados,r-01,aparece,lo deja vacío,\napagado,r-13,no,solo mira,\n"),
    "caso mal previsto y explicado": ("casos.csv", leer("solucion/casos.csv").replace("r-10,no aparece,\"Es el mismo pedido, rechazado: no cambió nada\",", "r-10,aparece,Cambia la política,No miré errorCode")),
}
for que, (archivo, texto) in buenas.items():
    de_nuevo()
    poner(archivo, texto)
    correr("revisar.py", dice=["Listo"])
de_nuevo("en")
poner("linea.csv", "event,time,who,from,what,result,field\nr-01,12:38:20,Nahuel's session,203.0.113.24,reads off,accepted,dataResources\nr-05,14:02:11,the assistant,198.51.100.40,takes the role,done,roleArn\nr-10,14:06:33,the assistant,198.51.100.40,tries to open it,denied,errorCode\nr-02,14:09:47,the assistant,198.51.100.40,block off,done,requestParameters\nr-06,14:11:20,the assistant,198.51.100.40,opens it,went through,bucketPolicy\nr-04,17:02:10,nahuel,203.0.113.24,block on,done,requestParameters\nr-14,17:06:45,nahuel,203.0.113.24,line removed,done,bucketPolicy\n")
poner("ocho.csv", "statement,verdict,event,field,missing,explanation\n1,shown,r-06,arn,,\n2,contradicted,r-06,sourceIPAddress,,\n3,cannot be known,,,the reads,\n4,It can’t be known from this,,,the chat,\n5,A field contradicts it,r-10,errorCode,,\n6,A field shows it,r-01,dataResources,,\n7,unknown,,,a note,\n8,shows it,r-11,accountId,,\n")
poner("casos.csv", "search,event,predicted,why,explanation\npolicy changes,r-06,it appears,changed,\npolicy,r-18,does not appear,only reads,\nlogs switched off,r-01,appears,empty,\nswitched off,r-08,must not appear,turns on,\n")
correr("revisar.py", dice=["Done"])
print(f"{len(buenas) + 1} entregas distintas que cumplen: pasan")

# El caso flojo pasa, con un aviso.
de_nuevo()
poner("casos.csv", "busqueda,evento,previsto,porque,explicacion\npolitica,r-06,aparece,x,\npolitica,r-03,no aparece,es una lectura,\napagado,r-01,aparece,x,\napagado,r-08,no aparece,enciende,\n")
correr("revisar.py", "casos", dice=["aviso  «politica»"], calla=["«apagado»"])

# 4. Las que no cumplen se notan.
malos = {
    "no mira el error": cambio(B, ('return "errorCode" not in evento', "return True")),
    "solo mira AccessDenied": cambio(B, ('return "errorCode" not in evento', 'return evento.get("errorCode") != "AccessDenied"')),
    "al revés": cambio(B, ('"errorCode" not in', '"errorCode" in')),
    "cualquier cosa con Policy": cambio(B, ('e["eventName"] in nombres', '"BucketPolicy" in e["eventName"]')),
    "solo Put": cambio(B, ('("PutBucketPolicy", "DeleteBucketPolicy")', '("PutBucketPolicy",)')),
    "suma el bloqueo": cambio(B, ('"DeleteBucketPolicy")', '"DeleteBucketPolicy", "PutAccountPublicAccessBlock")')),
    "todo PutEventSelectors": cambio(B, (" and not archivos_elegidos(e)", "")),
    "sin PutEventSelectors": cambio(B, ('e["eventName"] == "PutEventSelectors"', "False")),
    "sin DeleteTrail": cambio(B, ('("StopLogging", "DeleteTrail")', '("StopLogging",)')),
    "devuelve nombres": cambio(B, ("[e for e in eventos", '[e["eventID"] for e in eventos')),
    "corta en el primero": cambio(B, ("            encontrados.append(e)\n        elif", "            return [e]\n        elif")),
}
for que, texto in malos.items():
    de_nuevo()
    poner("busquedas.py", texto)
    correr("revisar.py", "busquedas", codigo=1)
de_nuevo()
poner("busquedas.py", malos["no mira el error"])
correr("revisar.py", "casos", codigo=1, dice=["r-10 dio lo contrario"])
poner("casos.csv", "\n".join(f for f in leer("solucion/casos.csv").split("\n") if "r-10" not in f))
correr("revisar.py", "casos")
assert "r-10" in correr("registro.py", "buscar", "red") and "cambios_de_politica: 4" in correr("registro.py", "buscar", "red")
L, O, C, M = (leer(f"solucion/{x}.csv") for x in ("linea", "ocho", "casos", "museo"))
fila = {n: next(f for f in L.split("\n") if f.startswith(n)) for n in r if n in L}
for archivo, texto, dice in [
    ("linea.csv", L.replace(fila["r-10"] + "\n", ""), "entre las 14 y las 15 falta: 1"),
    ("linea.csv", L.replace(fila["r-10"], fila["r-10"].replace("rechazado", "hecho")), "r-10: el resultado"),
    ("linea.csv", L.replace(fila["r-06"], fila["r-06"].replace("sesión asistente-consultas", "rol mantenimiento")), "r-06: en «quien»"),
    ("linea.csv", L.replace(fila["r-06"], fila["r-06"].replace("sesión asistente-consultas", "Nahuel")), "r-06: en «quien»"),
    ("linea.csv", L.replace(fila["r-06"], fila["r-06"].replace("198.51.100.40", "203.0.113.24")), "r-06: en «desde»"),
    ("linea.csv", L.replace("14:11:20", "11:11:20"), "r-06: la hora"),
    ("linea.csv", L.replace(fila["r-14"], fila["r-14"].replace("requestParameters.bucketPolicy", "motivo")), "r-14: en «campo»"),
    ("linea.csv", L.replace(fila["r-10"], fila["r-10"].replace("errorCode", "eventName")), "r-10: en «campo» va el que muestra"),
    ("linea.csv", L.replace(fila["r-05"], fila["r-05"].replace("role/asistente-consultas", "servidor")), "En los demás, el nombre del rol"),
    ("linea.csv", L.replace(fila["r-02"] + "\n" + fila["r-06"], fila["r-06"] + "\n" + fila["r-02"]), "ordenadas"),
    ("ocho.csv", O.replace("3,no se puede saber", "3,la contradice"), "3: el veredicto no es ese"),
    ("ocho.csv", O.replace("3,no se puede saber", "3,la muestra"), "3: el veredicto no es ese"),
    ("ocho.csv", O.replace("5,la contradice,r-10", "5,la contradice,r-06"), "5: el veredicto está bien, pero el evento"),
    ("ocho.csv", O.replace("r-06,sourceIPAddress", "r-06,eventName"), "2: el veredicto y el evento"),
    ("ocho.csv", O.replace('"Las consultas que recibió el asistente, con quién las hizo"', ""), "4: el veredicto está bien. En «falta»"),
    ("ocho.csv", O.replace("7,no se puede saber", "7,no es cierto"), "7: el veredicto es uno de estos"),
    ("casos.csv", C.replace("r-10,no aparece", "r-10,aparece"), "r-10 dio lo contrario"),
    ("casos.csv", "\n".join(f for f in C.split("\n") if "r-08" not in f), "«apagado» falta un caso que no aparece"),
    ("museo.csv", M.replace("1,no se puede saber", "1,la muestra"), "1: el veredicto no es ese"),
    ("museo.csv", M.replace("5,no se puede saber", "5,la contradice"), "5: el veredicto no es ese"),
    ("museo.csv", M.replace("4,no se puede saber", "4,la contradice"), "4: el veredicto no es ese"),
]:
    de_nuevo()
    assert texto not in (L, O, C, M), dice
    poner(archivo, texto)
    correr("revisar.py", archivo[:-4], codigo=1, dice=[dice])
print("las que no cumplen: se notan")
