#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh: python3 probar.py COPIA CLASE PARTE

Cada parte (publicado, programas, arreglos, tablas) usa su propia copia: corren a la vez.
"""
import csv
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
parte = sys.argv[3]
trabajo = copia / "trabajo"
hechas = 0


def correr(*args, codigo=0, dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    hechas += 1
    return salida


def leer(ruta):
    return (copia / ruta).read_text(encoding="utf-8")


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def de_nuevo(lengua="es", con_solucion=True):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("evaluar.py", "preparar", *(["en"] if lengua == "en" else []))
    if con_solucion:
        for programa in ("publico.py", "enlaces.py"):
            poner(programa, leer(f"solucion/{programa}"))
        for tabla in ("ocho", "enlaces", "teatro"):
            poner(f"{tabla}.csv", leer(f"solucion/{tabla}{'.en' if lengua == 'en' else ''}.csv"))
        for archivo in (copia / "solucion/depositos").glob("*.json"):
            shutil.copy(archivo, trabajo / "depositos")


# 1. Lo publicado, en los dos idiomas: antes de completar, con la solución, y cada bloque de la clase.
if parte == "publicado":
    bloques = 0
    for lengua, sufijo in (("es", ""), ("en", ".en")):
        es = lengua == "es"
        de_nuevo(lengua, con_solucion=False)
        correr("revisar.py", "publico", codigo=1, dice=["hueco 1, 2, 3" if es else "Gap 1, 2, 3"])
        correr("revisar.py", "enlaces", codigo=1, dice=["hueco 4, 5" if es else "Gap 4, 5"])
        correr("revisar.py", "arreglo", codigo=1, dice=["Quedan 10" if es else "10 left"])
        correr("evaluar.py", "preparar", codigo=1)
        de_nuevo(lengua)
        salidas = [correr("revisar.py", dice=["no falta nada" if es else "nothing is missing"])]
        salidas += [correr("revisar.py", p) for p in ("publico", "arreglo", "enlaces", "tablas")]
        salidas += [correr("evaluar.py", "tabla", n) for n in ("ocho", "enlaces", "teatro")]
        # La parte 5, en el orden de la consigna.
        salidas.append(correr("evaluar.py", "armar", "tallerista", "red-calafate-planillas/turnos/2027-03.csv", "2027-03-15T10:15:00Z"))
        salidas.append(correr("evaluar.py", "abrir", "tallerista", "2027-03-15T10:05:00Z", dice=["entra" if es else "gets in"]))
        enlace = (trabajo / "enlaces/tallerista.txt").read_text(encoding="utf-8")
        rechaza = "se rechaza: " if es else "rejected: "
        for cambiado, motivo in ((enlace.replace("2027-03.csv", "2027-02.csv"), ("firma", "signature")), (enlace.replace("T10:15", "T11:15"), ("firma", "signature")),
                                 (enlace.replace("firma=", "firma=0"), ("firma", "signature")), (enlace.replace("marzo", "abril"), ("firma", "signature")), (enlace.replace("marzo", "mayo"), ("clave", "key"))):
            assert cambiado != enlace
            (trabajo / "enlaces/alterado.txt").write_text(cambiado, encoding="utf-8")
            salidas.append(correr("evaluar.py", "abrir", "alterado", "2027-03-15T10:05:00Z", dice=[rechaza + motivo[not es]]))
        correr("evaluar.py", "abrir", "tallerista", "2027-03-15T10:30:00Z", dice=[rechaza + ("vencido" if es else "expired")])
        correr("evaluar.py", "retirar", "enlaces-marzo")
        salidas.append(correr("evaluar.py", "abrir", "tallerista", "2027-03-15T10:05:00Z", dice=[rechaza + ("clave" if es else "key")]))
        correr("evaluar.py", "armar", "otro", "red-calafate-planillas/turnos/2027-03.csv", "2027-03-15T10:15:00Z", dice=["enlaces-abril"])
        correr("evaluar.py", "abrir", "otro", "2027-03-15T10:05:00Z", dice=["entra" if es else "gets in"])
        codigo = leer("solucion/publico.py") + leer("solucion/enlaces.py")
        arreglos = " ".join("".join(a.read_text(encoding="utf-8") for a in (copia / "solucion/depositos").glob("*.json")).split())
        for archivo in sorted(clase.glob("*.en.md" if not es else "*.md")):
            if es and archivo.name.endswith(".en.md"):
                continue
            contenido = archivo.read_text(encoding="utf-8")
            salidas += [correr(*o.split()[1:]) for o in re.findall(r"^ *(python3 evaluar\.py mirar .*)$", contenido, re.M)]
            for tipo, bloque in re.findall(r"^ *```(json|text|python)\n(.*?)^ *```", contenido, re.M | re.S):
                bloque = bloque.rstrip()
                if tipo == "json":
                    json.loads("{" + bloque + "}")
                    assert archivo.name.startswith("lectura") or " ".join(bloque.split()) in arreglos, f"{archivo.name}: no es lo del laboratorio\n{bloque}"
                elif tipo == "python":
                    assert bloque in codigo, f"{archivo.name}: este código no es el de la solución\n{bloque}"
                else:
                    assert any(bloque in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{bloque}"
                bloques += 1
    print(f"lo publicado: bien, en los dos idiomas. {bloques} bloques de la clase, iguales a los archivos o a la salida")

    # 2. Las afirmaciones del error plantado que se pueden correr.
    de_nuevo()
    R = "radio-ejemplo-"
    for nombre, opciones, esperado in [
        ("programas", [], "cualquiera: LoEmitido"), ("musica", [], "nadie de afuera: SoloLibre"), ("notas", [], "cualquiera con cuenta: lista"),
        ("oyentes", ["--sin-bloqueo"], "cualquiera: lista"), ("facturas", ["--sin-bloqueo"], "nadie de afuera: ninguna regla lo abre"),
        ("programas", ["--sin-etiqueta"], "nadie de afuera: ninguna regla lo abre"), ("oyentes", [], "nadie de afuera: bloqueo"),
        ("musica", ["--etiqueta", "tipo=libre"], "cualquiera: Escuchar"),
    ]:
        assert correr("evaluar.py", "mirar", "radio", R + nombre, *opciones) == esperado, nombre
    print("error plantado: bien")

    # 3. Los ejemplos de la primera lectura, con la misma función.
    sentencias = json.loads("{" + re.search(r"```json\n(.*?)```", (clase / "lectura-1.md").read_text(encoding="utf-8"), re.S).group(1) + "}")["Statement"]
    sys.path[:0] = [str(copia), str(copia / "solucion")]
    import publico  # noqa: E402
    from piezas import BLOQUEO, CUALQUIERA, GRUPO_TODOS, LISTA, NADIE  # noqa: E402

    for archivo, grupos, esperado in [("carreras/marzo.pdf", [], (CUALQUIERA, "Calendario")), ("carreras/actas/marzo.pdf", [], (NADIE, "ActasNo")), ("inscripciones.csv", [GRUPO_TODOS], (CUALQUIERA, LISTA))]:
        remo = {"nombre": "remo-ejemplo-club", "archivo": archivo, "etiquetas": {}, "politica": {"Statement": sentencias}, "lista": {"Grants": [{"Grantee": {"URI": g}, "Permission": "READ"} for g in grupos]}}
        assert publico.decidir(remo, False) == esperado, archivo
        assert publico.decidir(remo, True) == ((NADIE, "ActasNo") if "actas" in archivo else (NADIE, BLOQUEO)), archivo
    print("primera lectura: bien")

# 4. Otros programas: los correctos pasan y los que se equivocan se notan.
if parte == "programas":
    P, E = leer("solucion/publico.py"), leer("solucion/enlaces.py")

    def cambio(texto, *pares):
        for viejo, nuevo in pares:
            assert viejo in texto, viejo
            texto = texto.replace(viejo, nuevo, 1)
        return texto

    fin = P[P.index("    if prohibe:\n"):]
    hueco1 = P[P.index('    principal = sentencia["Principal"]'):P.index("\n\n\ndef grupo_de_la_lista")]
    hueco2 = P[P.index("    grupo = None\n"):P.index("\n\n\ndef regla_de_politica")]
    de_nuevo()
    buenos = {
        "bloqueo con «o» y al final": cambio(P, (fin, "    if prohibe:\n        return [NADIE, prohibe]\n    quien, regla = (CUALQUIERA, abre) if abre else (grupo, LISTA) if grupo else (NADIE, None)\n    if bloqueo and (abre or grupo):\n        return NADIE, BLOQUEO\n    return quien, regla\n")),
        "sin diccionarios, con texto": cambio(P, (hueco1, '    p = sentencia["Principal"]\n    if p == "*":\n        return True\n    if isinstance(p, str):\n        return False\n    for quien in como_lista(p["AWS"]):\n        if quien == "*":\n            return True\n    return False')),
        "con un conjunto de grupos": cambio(P, (hueco2, '    grupos = {q for q, p in permisos_de_lista(deposito) if p == "READ" or p == "FULL_CONTROL"}\n    if GRUPO_TODOS in grupos:\n        return CUALQUIERA\n    return CON_CUENTA if GRUPO_CON_CUENTA in grupos else None')),
        "nada abre primero": cambio(P, (fin, "    if not abre and not grupo:\n        return NADIE, None\n    if prohibe:\n        return NADIE, prohibe\n    if bloqueo:\n        return NADIE, BLOQUEO\n    return (CUALQUIERA, abre) if abre else (grupo, LISTA)\n")),
    }
    for nombre, texto in buenos.items():
        poner("publico.py", texto)
        correr("revisar.py", dice=["Listo"])
    malos = {
        "pregunta primero por el bloqueo": cambio(P, ("    if prohibe:\n        return NADIE, prohibe\n", "    if bloqueo:\n        return NADIE, BLOQUEO\n    if prohibe:\n        return NADIE, prohibe\n")),
        "no mira el Deny": cambio(P, ("    if prohibe:\n        return NADIE, prohibe\n", "")),
        "no mira el bloqueo": cambio(P, ("    if bloqueo:\n        return NADIE, BLOQUEO\n", "")),
        "no mira la lista": cambio(P, (hueco2, "    return None")),
        "los dos grupos son lo mismo": cambio(P, ("grupo = CON_CUENTA", "grupo = CUALQUIERA")),
        "la lista gana sobre la política": cambio(P, ("    if abre:\n        return CUALQUIERA, abre\n    return grupo, LISTA", "    if grupo:\n        return grupo, LISTA\n    return CUALQUIERA, abre")),
        "el último grupo gana": cambio(P, ("                return CUALQUIERA\n", "                grupo = CUALQUIERA\n")),
        "no mira el permiso": cambio(P, ('permiso in ("READ", "FULL_CONTROL")', "permiso")),
        "solo READ": cambio(P, ('permiso in ("READ", "FULL_CONTROL")', 'permiso == "READ"')),
        "solo el asterisco suelto": cambio(P, (hueco1, '    return sentencia["Principal"] == "*"')),
        "asterisco en cualquier parte": cambio(P, (hueco1, "    return True")),
        "devuelve una sola cosa": cambio(P, ("        return NADIE, prohibe\n", "        return NADIE\n")),
    }
    for nombre, texto in malos.items():
        poner("publico.py", texto)
        assert "FALLA" in correr("revisar.py", "publico", codigo=1), nombre
    poner("publico.py", P)
    poner("enlaces.py", cambio(E, ('    if pedido["clave"] not in claves:\n        return CLAVE\n    esperada = firmar(claves[pedido["clave"]], pedido)\n', '    secreto = claves.get(pedido["clave"])\n    if secreto is None:\n        return CLAVE\n    esperada = firmar(secreto, pedido)\n'), ('hmac.new(secreto.encode(), texto_a_firmar(pedido).encode(), "sha256").hexdigest()', 'hmac.new(bytes(secreto, "utf-8"), msg=texto_a_firmar(pedido).encode("utf-8"), digestmod="sha256").digest().hex()')))
    correr("revisar.py", dice=["Listo"])
    vence = '    if ahora >= pedido["vence"]:\n        return VENCIDO\n'
    poner("enlaces.py", cambio(E, (vence, ""), ("    esperada =", '    if pedido["clave"] in claves and False:\n        return CLAVE\n    esperada ='), ("    return ENTRA", '    return VENCIDO if pedido["vence"] <= ahora else ENTRA')))
    correr("revisar.py", dice=["Listo"])
    for nombre, texto in {
        "no mira el vencimiento": cambio(E, (vence, "")),
        "no mira la firma": cambio(E, ("    if not hmac.compare_digest(esperada, pedido[\"firma\"]):\n        return FIRMA\n", "")),
        "mira el vencimiento antes de la firma y acepta": cambio(E, ('    if pedido["clave"]', '    if ahora < pedido["vence"]:\n        return ENTRA\n    if pedido["clave"]')),
        "firma solo la ruta": cambio(E, ("texto_a_firmar(pedido).encode()", 'pedido["ruta"].encode()')),
        "vencimiento al revés": cambio(E, ("ahora >= ", "ahora < ")),
        "no mira la clave": cambio(E, ('    if pedido["clave"] not in claves:\n        return CLAVE\n', "")),
        "firma sin secreto": cambio(E, ("hmac.new(secreto.encode()", 'hmac.new(b"fija"')),
        "sha1": cambio(E, ('"sha256"', '"sha1"')),
    }.items():
        poner("enlaces.py", texto)
        correr("revisar.py", "enlaces", codigo=1)
    print(f"programas: {len(buenos) + 2} correctos pasan y {len(malos) + 8} con errores se notan")

# 5. Arreglos: distintas maneras de cerrar pasan; dejar algo abierto o cortar de más, no.
if parte == "arreglos":
    ORG, TAG = "o-ejemplo2027", "s3:ExistingObjectTag/estado"

    def con(nombre, funcion):
        de_nuevo()
        ruta = trabajo / "depositos" / f"red-calafate-{nombre}.json"
        deposito = json.loads(leer(f"red/red-calafate-{nombre}.json"))
        funcion(deposito, deposito["politica"]["Statement"], deposito["lista"]["Grants"])
        ruta.write_text(json.dumps(deposito), encoding="utf-8")

    def niega(cond, recurso):
        return {"Sid": "No", "Effect": "Deny", "Principal": "*", "Action": "s3:GetObject", "Resource": recurso, "Condition": {"StringNotEquals": cond}}

    def principal(sentencia, valor, **mas):
        sentencia.update(Principal=valor, **mas)

    valen = [
        ("fotos", lambda d, s, g: s.append(niega({TAG: "publicado"}, s[0]["Resource"]))),
        ("fotos", lambda d, s, g: s[0].update(Condition={"StringLike": {TAG: ["publicado"]}})),
        ("fotos", lambda d, s, g: s[0].update(Condition={"StringEquals": {TAG: "publicado"}, "StringNotEquals": {TAG: "borrador"}})),
        ("actas", lambda d, s, g: g.clear()),
        ("actas", lambda d, s, g: g[1].update(Permission="READ_ACP")),
        ("talleres", lambda d, s, g: (g.pop(), s.append(niega({"aws:PrincipalOrgID": ORG}, s[0]["Resource"])))),
        ("socios", lambda d, s, g: g.pop()),
        ("socios", lambda d, s, g: (g.pop(), s.pop())),
        ("planillas", lambda d, s, g: principal(s[2], {"AWS": "arn:aws:iam::111122223333:user/celia"})),
        ("planillas", lambda d, s, g: d["politica"].update(Statement=s[0])),
    ]
    for nombre, funcion in valen:
        con(nombre, funcion)
        correr("revisar.py", dice=["Listo"])
    no_valen = [
        ("actas", lambda d, s, g: s.append(niega({"aws:PrincipalOrgID": ORG}, s[0]["Resource"]))),
        ("planillas", lambda d, s, g: s[2].update(Condition={"StringEquals": {"aws:PrincipalOrgID": ORG}})),
        ("socios", lambda d, s, g: None),
        ("fotos", lambda d, s, g: d.update(etiquetas={"estado": "borrador"})),
        ("fotos", lambda d, s, g: s.clear()),
        ("fotos", lambda d, s, g: s[0].update(Condition={"StringNotEquals": {TAG: ["borrador", "privado"]}})),
        ("actas", lambda d, s, g: g[1]["Grantee"].update(URI="http://acs.amazonaws.com/groups/global/AllUsers")),
        ("actas", lambda d, s, g: s.append({"Sid": "Nadie", "Effect": "Deny", "Principal": "*", "Action": "s3:GetObject", "Resource": s[0]["Resource"]})),
        ("actas", lambda d, s, g: d.update(cuenta="interna")),
        ("talleres", lambda d, s, g: s.clear()),
        ("socios", lambda d, s, g: s.pop()),
        ("planillas", lambda d, s, g: s[2].update(Action="s3:*")),
        ("planillas", lambda d, s, g: s[2].update(Resource="arn:aws:s3:::red-calafate-planillas/turnos/*")),
        ("planillas", lambda d, s, g: s.pop(0)),
        ("planillas", lambda d, s, g: s[2].update(Condition={"IpAddress": {"aws:SourceIp": "203.0.113.0/24"}})),
        ("pagina", lambda d, s, g: d.update(cuenta="interna")),
        ("pagina", lambda d, s, g: s[0].pop("Condition")),
        ("copias", lambda d, s, g: s.clear()),
    ]
    for nombre, funcion in no_valen:
        con(nombre, funcion)
        assert "FALLA" in correr("revisar.py", "arreglo", codigo=1), nombre
    print(f"arreglos: {len(valen)} maneras correctas pasan y {len(no_valen)} que no cierran o cortan de más se notan")

# 6. Tablas escritas de otra manera, en los dos idiomas, y lo que no vale.
if parte == "tablas":
    de_nuevo()

    def celda(tabla, fila, columna, valor, lengua="es"):
        filas = list(csv.reader(io.StringIO(leer(f"solucion/{tabla}{'.en' if lengua == 'en' else ''}.csv"))))
        for f in filas[1:]:
            if f[0].endswith(fila):
                f[columna] = valor
        salida = io.StringIO()
        csv.writer(salida, lineterminator="\n").writerows(filas)
        return salida.getvalue()

    iguales = [
        ("ocho", "actas", 1, "Cualquiera con una cuenta del proveedor"), ("ocho", "actas", 1, "cualquiera que tenga cuenta"), ("ocho", "actas", 1, "cualquiera con cuenta de AWS"), ("ocho", "actas", 2, "la lista de acceso"), ("ocho", "actas", 2, "ACL (AuthenticatedUsers)"),
        ("ocho", "actas", 3, "cualquiera con cuenta"), ("ocho", "pagina", 1, "«cualquiera»"), ("ocho", "pagina", 1, "anyone"), ("ocho", "pagina", 3, "Cualquiera"), ("ocho", "copias", 1, "nadie"),
        ("ocho", "copias", 2, ""), ("ocho", "copias", 2, "Ninguna: solo nombra a GuardarCopias"), ("ocho", "copias", 2, "nada lo abre"), ("ocho", "planillas", 2, "el bloqueo general"), ("ocho", "planillas", 2, "bloqueo, tapa a PruebaDeLectura"),
        ("ocho", "socios", 2, "AfueraNo, le gana a la lista"), ("ocho", "copias", 3, "nadie de afuera"), ("teatro", "prensa", 2, ""), ("teatro", "prensa", 1, "No se puede evaluar"), ("teatro", "elenco", 2, "Bloqueo (tapa la lista)"),
        ("enlaces", "3", 1, "rechazado"), ("enlaces", "3", 2, "la firma no coincide"), ("enlaces", "5", 2, "venció"), ("enlaces", "6", 2, "clave retirada"), ("enlaces", "1", 1, "sí"),
    ]
    for tabla, fila, columna, valor in iguales:
        poner(f"{tabla}.csv", celda(tabla, fila, columna, valor))
        correr("evaluar.py", "tabla", tabla, dice=["Coinciden " + {"ocho": "8 de 8", "teatro": "4 de 4", "enlaces": "7 de 7"}[tabla]])
        poner(f"{tabla}.csv", leer(f"solucion/{tabla}.csv"))
    for tabla, fila, columna, valor in [
        ("ocho", "actas", 1, "cualquiera"), ("ocho", "actas", 1, "nadie de afuera"), ("ocho", "talleres", 2, "Coordinacion"), ("ocho", "copias", 2, "bloqueo"), ("ocho", "planillas", 2, "ninguna"),
        ("ocho", "planillas", 3, "igual"), ("ocho", "socios", 2, "lista"), ("ocho", "socios", 2, "bloqueo"), ("ocho", "fotos", 2, "lista"), ("teatro", "prensa", 1, "nadie de afuera"), ("teatro", "afiches", 2, "bloqueo"),
        ("enlaces", "4", 2, "vencido"), ("enlaces", "2", 1, "se rechaza"), ("enlaces", "6", 1, "entra"), ("enlaces", "3", 2, ""), ("enlaces", "3", 2, "firma o clave"),
    ]:
        texto = celda(tabla, fila, columna, valor)
        poner(f"{tabla}.csv", texto)
        correr("revisar.py", "tablas", codigo=1, dice=["falta explicar"])
        explicado = "\n".join(r + ('"Me apuré, y no miré la otra regla"' if r.split(",")[0].endswith(fila) else "") for r in texto.rstrip().split("\n"))
        poner(f"{tabla}.csv", explicado + "\n")
        correr("revisar.py", "tablas", dice=["con explicación"])
        poner(f"{tabla}.csv", leer(f"solucion/{tabla}.csv"))
    poner("ocho.csv", leer("solucion/ocho.csv").replace(",", ";"))
    correr("evaluar.py", "tabla", "ocho", dice=["8 de 8"])
    poner("ocho.csv", "\ufeff" + leer("solucion/ocho.csv"))
    correr("evaluar.py", "tabla", "ocho", dice=["8 de 8"])
    for tabla, fila, columna, valor in [("ocho", "actas", 1, "la gente de la Red"), ("ocho", "actas", 3, ""), ("ocho", "actas", 1, "")]:
        poner(f"{tabla}.csv", celda(tabla, fila, columna, valor))
        correr("evaluar.py", "tabla", tabla, codigo=1)
    de_nuevo("en")
    for tabla, fila, columna, valor in [("ocho", "actas", 1, "Anyone with a provider account"), ("ocho", "actas", 1, "anyone who has an account"), ("ocho", "actas", 1, "anyone with an AWS account"), ("ocho", "actas", 2, "the access list"), ("ocho", "planillas", 2, "the general block"), ("ocho", "copias", 1, "no one outside"), ("ocho", "copias", 2, "no rule"),
                                        ("ocho", "copias", 3, "no change"), ("teatro", "prensa", 1, "I can’t evaluate it"), ("enlaces", "3", 1, "it is rejected"), ("enlaces", "6", 2, "key retired"), ("enlaces", "5", 2, "it expired")]:
        poner(f"{tabla}.csv", celda(tabla, fila, columna, valor, "en"))
        correr("evaluar.py", "tabla", tabla, dice=[{"ocho": "8 of 8", "teatro": "4 of 4", "enlaces": "7 of 7"}[tabla]])
        poner(f"{tabla}.csv", leer(f"solucion/{tabla}.en.csv"))
    print("tablas: bien")

print(f"{parte}: {hechas} corridas")
