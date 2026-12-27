#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh: python3 probar.py COPIA CLASE"""
import csv
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(copia))
import caso as armador  # noqa: E402
import nube as programa  # noqa: E402
from piezas import NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO, Caso, NoPude, elegir_lengua, lineas_que_deciden, mostrar  # noqa: E402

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


def de_nuevo(lengua="es", org="practica", numero=8, con_solucion=True):
    shutil.rmtree(trabajo, ignore_errors=True)
    salida = correr("nube.py", "armar", org, lengua, "--numero", str(numero))
    if con_solucion:
        shutil.copyfile(copia / "solucion/comprobar.py", trabajo / "comprobar.py")
    return salida


def corregir(org, numero, lengua="es", bloqueo="prendido", menos=(), escribir=True):
    """La nube y decidido.json después de corregir, con los pedidos aprobados en su lugar. menos: cambios sin arreglar."""
    armado = armador.armar(org, numero, lengua)
    o, nube, dec = armado.o, armador.nube_decidida(armado.o), armado.decidido
    for c in armado.elegidos:
        if c.clase == "pedido":
            c.aplicar(nube)
            c.nuevo(dec)
        elif c.id in menos:
            c.aplicar(nube)
        elif c.nuevo and bloqueo == "apagado":
            nube["cuenta.json"]["bloqueo"] = "apagado"
            c.nuevo(dec)
    nube["eventos.json"] = armado.nube["eventos.json"]
    if escribir:
        shutil.rmtree(trabajo / org / "nube")
        programa.escribir_caso(trabajo / org, nube, dec)
    return armado, nube, dec


def responder(org, numero, lengua="es", separador=",", cambiar=None):
    """Completa pedidos.csv con lo que da el evaluador."""
    armado = armador.armar(org, numero, lengua)
    temporal, original, diez = programa.como_llego(armado)
    ruta = trabajo / org / "pedidos.csv"
    filas = list(csv.reader(io.StringIO(ruta.read_text(encoding="utf-8"))))
    with temporal:
        for fila, pedido in zip(filas[1:], diez):
            resultado, sostienen = lineas_que_deciden(original, pedido)
            assert fila[1:4] == [pedido["quien"], pedido["accion"], pedido["recurso"]]
            fila[5:7] = [mostrar(resultado), sostienen[-1] if sostienen else ""]
    if cambiar:
        cambiar(filas)
    salida = io.StringIO()
    csv.writer(salida, delimiter=separador, lineterminator="\n").writerows(filas)
    ruta.write_text(salida.getvalue(), encoding="utf-8")


# 1. Lo publicado, en los dos idiomas: sin completar, con la solución, y cada bloque de la clase. El caso es el número 8.
bloques = 0
for lengua in ("es", "en"):
    es = lengua == "es"
    salidas = [de_nuevo(lengua, con_solucion=False)]
    elegir_lengua(lengua)
    correr("revisar.py", "programa", codigo=1, dice=["hueco 1, 2, 3, 4, 5" if es else "gap 1, 2, 3, 4, 5"])
    correr("nube.py", "pedidos", "practica", codigo=1, dice=["1, 2, 3, 4, 5, 6, 7, 8, 9, 10"])
    correr("nube.py", "armar", codigo=1, dice=["ya existe" if es else "already exists"])
    correr("nube.py", "respuesta", "ensayo", codigo=1)
    shutil.copyfile(copia / "solucion/comprobar.py", trabajo / "comprobar.py")
    salidas += [correr("revisar.py", "programa"), correr("trabajo/comprobar.py", "practica", codigo=1), correr("nube.py", "respuesta", "practica")]
    correr("revisar.py", "nube", "practica", codigo=1)
    registro = trabajo / "practica/nube/registro.json"
    registro.rename(registro.with_suffix(".aparte"))
    salidas.append(correr("trabajo/comprobar.py", "practica", codigo=1, dice=["registro.json"]))
    registro.with_suffix(".aparte").rename(registro)
    responder("practica", 8, lengua)
    salidas.append(correr("nube.py", "pedidos", "practica", dice=["10 de 10" if es else "10 of 10"]))
    salidas += [(trabajo / "practica/pedidos.csv").read_text(encoding="utf-8"), (trabajo / "practica/pedidos-de-cambio.md").read_text(encoding="utf-8")]
    corregir("practica", 8, lengua, menos=["agente-copias"])
    salidas += [correr("trabajo/comprobar.py", "practica"), correr("revisar.py", "nube", "practica", codigo=1)]
    ruta = trabajo / "practica/decidido.json"
    con_fila = json.loads(ruta.read_text(encoding="utf-8"))
    con_fila["accesos"].append({"quien": "role/asistente-consultas", "accion": "s3:GetObject", "recurso": "red-calafate-copias/2027-04-04.db", "espero": "rechazado"})
    ruta.write_text(json.dumps(con_fila), encoding="utf-8")
    salidas.append(correr("trabajo/comprobar.py", "practica", codigo=1))
    corregir("practica", 8, lengua)
    salidas += [correr("trabajo/comprobar.py", "practica"), correr("revisar.py", "nube", "practica")]
    codigo = (copia / "solucion/comprobar.py").read_text(encoding="utf-8")
    for archivo in sorted(clase.glob("*.md" if es else "*.en.md")):
        if es and archivo.name.endswith(".en.md"):
            continue
        contenido = archivo.read_text(encoding="utf-8")
        for tipo, bloque in re.findall(r"^ *```(json|text|python)\n(.*?)^ *```", contenido, re.M | re.S):
            bloque = bloque.rstrip()
            if tipo == "json":
                json.loads(bloque)
            elif tipo == "python":
                assert bloque in codigo, f"{archivo.name}: este código no es el de la solución\n{bloque}"
            else:
                assert any(bloque in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{bloque}"
            bloques += 1
elegir_lengua("es")
print(f"lo publicado: bien, en los dos idiomas. {bloques} bloques")

# 2. Los casos: cualquier número da uno que cumple lo que la clase promete.
vistos, casos = set(), 0
for org, o in armador.ORGANIZACIONES.items():
    for numero in range(0, 9999, 31):
        armado = armador.armar(org, numero, "es")
        otra_vez = armador.armar(org, numero, "es")
        assert (armado.nube, armado.libro) == (otra_vez.nube, otra_vez.libro)
        clases = [c.clase for c in armado.elegidos]
        assert 5 <= len(clases) <= 7 and clases.count("combina") == 1 and 1 <= clases.count("pedido") <= 2 and sum(c.ciego for c in armado.elegidos) == 1
        assert armado.libro.count("## P-") == len(armado.numeros) == clases.count("pedido") + 2
        temporal, original, diez = programa.como_llego(armado)
        with temporal:
            resultados = {lineas_que_deciden(original, p)[0] for p in diez}
            assert {PERMITIDO, PROHIBIDO, SIN_PERMISO} <= resultados and len({tuple(p.values()) for p in diez}) == 10, (org, numero, resultados)
        horas = [e["eventTime"] for e in armado.nube["eventos.json"]["Records"]]
        assert len(set(horas)) == len(horas)
        vistos |= {c.id for c in armado.elegidos}
        casos += 1
assert vistos == {c.id for c in armador.cambios(armador.ORGANIZACIONES["practica"])}
print(f"los casos: {casos} números, y aparecen los {len(vistos)} cambios")

# 3. Corregir: pasa la nube arreglada de las dos maneras, y no pasa si queda un cambio, tampoco el que ninguna fila ve.
import revisar  # noqa: E402

revisar.TRABAJO = trabajo
for org in armador.ORGANIZACIONES:
    for numero in (3, 14, 27, 58, 101):
        de_nuevo(org=org, numero=numero)
        for bloqueo in ("prendido", "apagado"):
            armado, _, _ = corregir(org, numero, bloqueo=bloqueo)
            correr("revisar.py", "nube", org, dice=["Listo"], calla=["aviso"])
        for c in armado.elegidos:
            if c.clase != "pedido":
                corregir(org, numero, menos=[c.id])
                correr("revisar.py", "nube", org, codigo=1, dice=["FALLA"])
                correr("trabajo/comprobar.py", org, codigo=0 if c.ciego else 1)
print("las correcciones: bien")

# El pedido de montar afiches/ venció: vuelve solo publicado/, y dejar las dos carpetas no vale.
for org, numero in (("practica", 27), ("ensayo", 40), ("evaluacion", 57)):
    de_nuevo(org=org, numero=numero)
    armado, nube, dec = corregir(org, numero)
    assert "contenedor-carpeta" in armado.numeros and "Hasta el 28 de marzo de 2027" in armado.libro, (org, numero)
    correr("revisar.py", "nube", org, dice=["Listo"], calla=["aviso"])
    dos = [f"{armado.o.srv}/publicado:/datos:ro", f"{armado.o.srv}/afiches:/afiches:ro"]
    nube["contenedor.json"]["Binds"] = dec["contenedor"]["Binds"] = dos
    programa.escribir_caso(trabajo / org, nube, dec)
    correr("revisar.py", "nube", org, codigo=1, dice=["ningún pedido lo autoriza"])
print("el pedido vencido de afiches: bien")

# 4. Otras correcciones que valen, y las que no, sobre el caso 8.
de_nuevo()
P, C8 = "depositos/red-calafate-planillas.json", "politicas/identidad-asistente-consultas.json"


def con(cambio, dec_cambio=None, **kw):
    _, n, d = corregir("practica", 8, **kw)
    cambio(n)
    if dec_cambio:
        dec_cambio(d)
    shutil.rmtree(trabajo / "practica/nube")
    programa.escribir_caso(trabajo / "practica", n, d)


def todos(n):
    n[P]["archivos"][1]["lista"]["Grants"].append({"Grantee": {"Type": "Group", "URI": armador.GRUPO_TODOS}, "Permission": "READ"})


ids = {"StringEquals": {"repository_owner_id": "41207733", "repository_id": 880145207, "ref": "refs/heads/main", "workflow": "publicar"}}
valen = {
    "la condición con identificadores": (lambda n: n["credenciales.json"]["role/publicador"].update(condicion=ids), None),
    "una prohibición de más para el agente": (lambda n: n[C8]["Statement"].append(armador.linea("SoloLoSuyo", "Deny", "s3:*", [armador.s3("red-calafate-planillas/*"), armador.s3("red-calafate-copias*")])), None),
    "la lista vacía": (lambda n: n[P]["archivos"][1]["lista"].update(Grants=[]), None),
    "una acción en lista y sin Sid": (lambda n: n[C8]["Statement"][0].update(Action=["s3:GetObject"]) or n[C8]["Statement"][0].pop("Sid"), None),
    "una fila nueva en decidido.json": (lambda n: None, lambda d: d["accesos"].append({"quien": "role/asistente-consultas", "accion": "s3:GetObject", "recurso": "red-calafate-copias/2027-04-04.db", "espero": "rechazado"}) or d["contenedor"].update(PidsLimit=60) or d["registro"].update(guardado_en="cuenta-registros") or d["credenciales"]["user/nahuel"].update(segundo_factor=True)),
}
for que, (cambio, dec_cambio) in valen.items():
    con(cambio, dec_cambio)
    correr("revisar.py", "nube", "practica", dice=["Listo"], calla=["aviso"])
con(lambda n: n["credenciales.json"]["user/celia"].update(minutos=480), lambda d: d["credenciales"]["user/celia"].update(minutos=480))
correr("revisar.py", "nube", "practica", dice=["Listo", "aviso"])
no_valen = {
    "prender el bloqueo y dejar la lista": (todos, None, "con el bloqueo apagado"),
    "aceptar la lista abierta": (lambda n: todos(n) or n["cuenta.json"].update(bloqueo="apagado"), lambda d: d["almacenamiento"].update(bloqueo="apagado"), "tiene que dar nadie de afuera"),
    "tapar una diferencia en decidido.json": (lambda n: None, lambda d: d["registro"].update(lecturas=["red-calafate-copias"]), "ningún pedido lo autoriza"),
    "borrar una fila": (lambda n: None, lambda d: d["accesos"].pop(), "Las filas no se borran"),
    "permiso total para el agente": (lambda n: n[C8]["Statement"][0].update(Resource="*") or n[C8]["Statement"][0].pop("Condition"), None, "tiene que dar rechazado"),
    "alcance de más, tapado por la etiqueta": (lambda n: n[C8]["Statement"][0].update(Resource=armador.s3("red-calafate-*")), None, "llega más lejos"),
    "cortar de más": (lambda n: n[C8].update(Statement=[]), None, "tiene que dar permitido"),
    "no actualizar decidido.json": (lambda n: None, lambda d: d["credenciales"]["user/celia"].update(minutos=480), "tu comando no termina en cero"),
    "un archivo menos": (lambda n: n.pop("registro.json"), None, "no lo pude comprobar"),
    "NotAction": (lambda n: n[C8]["Statement"][0].update(NotAction="s3:PutObject"), None, "NotAction"),
}
for que, (cambio, dec_cambio, aviso) in no_valen.items():
    con(cambio, dec_cambio)
    correr("revisar.py", "nube", "practica", codigo=1, dice=[aviso])
print(f"{len(valen) + 1} correcciones distintas pasan, {len(no_valen)} equivocadas no")

# 5. Programas distintos que cumplen, y equivocados.
S = (copia / "solucion/comprobar.py").read_text(encoding="utf-8")


def con_programa(*pares):
    texto = S
    for viejo, nuevo in pares:
        assert viejo in texto, viejo
        texto = texto.replace(viejo, nuevo, 1)
    (trabajo / "comprobar.py").write_text(texto, encoding="utf-8")


H1 = S[S.index("        if resultado == NO_SE:"):S.index('        filas.append((que, pedido["espero"], observado))')]
H2 = S[S.index("    for identidad, campos in decididas"):S.index("    return filas\n\n\ndef tokens")]
H3 = '        filas.append((campo, esperado, config[campo]))\n'
H4 = S[S.index("    for campo, esperado in decidido.items():"):S.index("    return filas\n\n\ndef estado")]
H5 = S[S.index("    if isinstance(observado, NoPude):"):S.index("# De acá para abajo")]
bien = {
    "otra forma": [(H1, '        observado = {PERMITIDO: "permitido", NO_SE: NoPude(linea)}.get(resultado, "rechazado")\n'),
                   (H2, '    for quien in decididas:\n        if quien not in observadas:\n            filas.append((quien, "existe", "no existe"))\n            continue\n        for campo in decididas[quien]:\n            filas.append((quien + ": " + campo, decididas[quien][campo], observadas[quien].get(campo)))\n    for quien in set(observadas) - set(decididas):\n        filas.append((quien, None, observadas[quien]))\n'),
                   (H4, '    observado["lecturas"] = lecturas_elegidas(observado)\n    for campo in decidido:\n        filas.append((campo, decidido[campo], observado[campo]))\n'),
                   (H5, '    if type(observado) is NoPude:\n        return "no pude"\n    if esperado != observado:\n        return "distinto"\n    return "igual"\n\n\n')],
    "guarda el diccionario primero": [(H2, '    for identidad, campos in decididas.items():\n        suya = observadas.get(identidad)\n        for campo, esperado in campos.items():\n            filas.append((f"{identidad} {campo}", esperado, suya[campo] if suya and campo in suya else "no está"))\n    for identidad, campos in observadas.items():\n        if not identidad in decididas:\n            filas.append((identidad, "nada", "sobra"))\n')],
}
for que, pares in bien.items():
    con_programa(*pares)
    correr("revisar.py", "programa", dice=["Bien"])
mal = {
    "lo que no se evalúa cuenta como rechazado": [(H1, '        observado = "permitido" if resultado == PERMITIDO else "rechazado"\n')],
    "todo permitido": [(H1, '        observado = "permitido"\n')],
    "copia lo esperado": [(H1, '        observado = pedido["espero"]\n')],
    "sin las credenciales que sobran": [(H2, H2[:H2.index("    for identidad in observadas")])],
    "solo los minutos": [(H2, H2.replace("campos.items()", '[("minutos", campos["minutos"])]'))],
    "un return adentro del bucle": [(H3, H3 + "        return filas\n")],
    "solo el usuario del contenedor": [("    for campo, esperado in caso.decidido[\"contenedor\"].items():\n" + H3, '    filas.append(("User", caso.decidido["contenedor"]["User"], config["User"]))\n')],
    "el registro sin las lecturas": [(H4, '    filas.append(("IsLogging", True, observado["IsLogging"]))\n')],
    "el registro con nombres fijos": [(H4, '    filas.append(("IsLogging", decidido["IsLogging"], observado["IsLogging"]))\n    filas.append(("lecturas", decidido["lecturas"], lecturas_elegidas(observado)))\n')],
    "lo que no pudo mirar da igual": [(H5, '    if isinstance(observado, NoPude):\n        return "igual"\n    return "igual" if esperado == observado else "distinto"\n\n\n')],
    "lo que no pudo mirar da distinto": [(H5, '    return "igual" if esperado == observado else "distinto"\n\n\n')],
    "estado al revés": [(H5, H5.replace("==", "!="))],
    "escribe un archivo": [('    filas = []\n' + H4, '    filas = []\n    (caso.carpeta / "nube/registro.json").write_text("{}")\n' + H4)],
}
for que, pares in mal.items():
    con_programa(*pares)
    correr("revisar.py", "programa", codigo=1)
con_programa()
print(f"{len(bien)} programas distintos pasan, {len(mal)} equivocados no")

# 6. Las diez respuestas.
for org, lengua, numero, separador in (("practica", "es", 8, ","), ("ensayo", "en", 5, ";"), ("evaluacion", "es", 77, ",")):
    de_nuevo(lengua, org, numero)
    elegir_lengua(lengua)
    original = (trabajo / org / "pedidos.csv").read_text(encoding="utf-8")
    responder(org, numero, lengua, separador)
    correr("nube.py", "pedidos", org, dice=["10 de 10" if lengua == "es" else "10 of 10"])
    # Da lo mismo si ya se corrigió la nube: compara con la que llegó.
    corregir(org, numero, lengua)
    correr("nube.py", "pedidos", org, dice=["10 de 10" if lengua == "es" else "10 of 10"])

    def cruzar(filas):
        for fila in filas[1:]:
            fila[5] = {"permitido": "Está permitido.", "está prohibido": "prohibido", "no hay permiso": "sin permiso"}.get(fila[5], fila[5])
            if fila[6]:
                fila[6] = f"{fila[6]}, en su política"
    (trabajo / org / "pedidos.csv").write_text(original, encoding="utf-8")
    responder(org, numero, lengua, separador, cruzar)
    correr("nube.py", "pedidos", org, dice=["10 de 10" if lengua == "es" else "10 of 10"])

    def errar(filas):
        filas[1][5] = "no hay permiso" if filas[1][5] not in ("no hay permiso", "there is no permission") else "permitido"
        filas[1][6] = "Inventada"
    (trabajo / org / "pedidos.csv").write_text(original, encoding="utf-8")
    responder(org, numero, lengua, separador, errar)
    correr("nube.py", "pedidos", org, dice=["9 de 10" if lengua == "es" else "9 of 10"])
elegir_lengua("es")
print("las diez respuestas: bien")
