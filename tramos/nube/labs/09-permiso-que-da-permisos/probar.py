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
C = "arn:aws:iam::111122223333:"


def correr(*args, codigo=0, dice=(), calla=()):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, timeout=60)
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
    correr("caminos.py", "preparar", *(["en"] if lengua == "en" else []))
    if con_solucion:
        poner("recorrido.py", leer("solucion/recorrido.py"))
        poner("nube.json", leer("solucion/nube.json"))
        for tabla in ("dibujo", "llega", "parque"):
            poner(f"{tabla}.csv", leer(f"solucion/{tabla}{'.en' if lengua == 'en' else ''}.csv"))


def cambio(texto, *pares):
    for viejo, nuevo in pares:
        assert viejo in texto, viejo
        texto = texto.replace(viejo, nuevo, 1)
    return texto


def nube(base, **cambios):
    """Una nube con algunas identidades cambiadas: role_copias=función que la modifica."""
    datos = json.loads(leer(base))
    for nombre, hacer in cambios.items():
        hacer(datos["identidades"][nombre.replace("_", "/", 1).replace("_", "-")])
    return json.dumps(datos, indent=2)


def linea(sid, **valores):
    def hacer(identidad):
        next(li for li in identidad["permisos"] if li["Sid"] == sid).update(valores)
    return hacer


def sumar(accion, recurso, efecto="Allow", **mas):
    return lambda identidad: identidad["permisos"].append({"Sid": "Mia", "Effect": efecto, "Action": accion, "Resource": recurso, **mas})


# 1. Lo publicado, en los dos idiomas: sin completar, con la solución, y cada bloque de la clase.
bloques = 0
for lengua in ("es", "en"):
    es = lengua == "es"
    de_nuevo(lengua, con_solucion=False)
    correr("revisar.py", "programa", codigo=1, dice=["hueco 1, 2, 3" if es else "Gap 1, 2, 3"])
    correr("caminos.py", "tabla", "red", codigo=1, dice=["hueco 1, 2, 3" if es else "Gap 1, 2, 3"])
    correr("revisar.py", "dibujo", codigo=1, dice=["flechas que faltan: 8" if es else "missing arrows: 8"])
    correr("revisar.py", "llega", codigo=1, dice=["user/celia"])
    correr("revisar.py", "corte", codigo=1, dice=["user/marga", "user/teo", "role/publicar-sitio"])
    correr("caminos.py", "preparar", codigo=1)
    de_nuevo(lengua)
    salidas = [correr("revisar.py", dice=["no falta nada" if es else "nothing is missing"], calla=["nota ", "note "])]
    salidas += [correr("revisar.py", p) for p in ("dibujo", "programa", "llega", "corte", "parque")]
    # La parte 5 publica una prueba que no corta: prohibirle los préstamos a quien publica.
    poner("nube.json", nube("red/nube.json", role_publicar_sitio=sumar("s3:*", "arn:aws:s3:::red-calafate-planillas/*", "Deny")))
    salidas.append(correr("caminos.py", "tabla", "trabajo", dice=["role/publicar-sitio --" + ("maquina" if es else "machine") + "--> role/copias"]))
    poner("nube.json", leer("solucion/nube.json"))
    codigo = leer("solucion/recorrido.py")
    for archivo in sorted(clase.glob("*.md" if es else "*.en.md")):
        if es and archivo.name.endswith(".en.md"):
            continue
        contenido = archivo.read_text(encoding="utf-8")
        ordenes = set(re.findall(r"python3 (caminos\.py (?:lineas|tabla|ver|flechas) [a-z][^`\n]*)", contenido))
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

# 2. Otros programas que cumplen.
R = leer("solucion/recorrido.py")
VISITA = "            if hacia not in caminos:\n                caminos[hacia] = caminos[actual] + [(actual, paso, hacia)]\n                pendientes.append(hacia)\n"
CREA = '    crea = permitido(nube, quien, "ec2:RunInstances", MAQUINA)\n'
for texto in (
    cambio(R, ("pendientes.pop(0)", "pendientes.pop()")),
    cambio(R, (VISITA, "            if hacia in caminos:\n                continue\n            nuevo = list(caminos[actual])\n            nuevo.append([actual, paso, hacia])\n            caminos[hacia] = nuevo\n            pendientes.append(hacia)\n")),
    cambio(R, (CREA, '    if not confia_en(nube, rol, "ec2.amazonaws.com"):\n        return False\n' + CREA)),
    cambio(R, ("    for identidad in caminos:\n        if permitido(nube, identidad, accion, recurso):\n            return caminos[identidad]\n", "    for identidad, pasos in caminos.items():\n        if permitido(nube, identidad, accion, recurso):\n            return pasos\n")),
):
    de_nuevo()
    poner("recorrido.py", texto)
    correr("revisar.py", dice=["Listo"])

# 3. Otras maneras de cortar que conservan el trabajo.
SOL = "solucion/nube.json"
sin_condicion = lambda i: next(li for li in i["permisos"] if li["Sid"] == "PonerRol").pop("Condition")


def nube_teo_directo():
    datos = json.loads(leer(SOL))
    datos["identidades"].pop("role/mantenimiento")
    sumar(["iam:GetRolePolicy", "iam:PutRolePolicy"], C + "role/catalogo-web")(datos["identidades"]["user/teo"])
    return json.dumps(datos)


for que, texto, dice in (
    ("sin decir el servicio", nube(SOL, role_publicar_sitio=sin_condicion), ["nota ", "PassedToService"]),
    ("con un prefijo", nube(SOL, role_publicar_sitio=linea("PonerRol", Resource=C + "role/catalogo-*")), ["Cambiaste"]),
    ("con StringLike y una lista", nube(SOL, role_publicar_sitio=linea("PonerRol", Resource=[C + "role/catalogo-web"], Condition={"StringLike": {"iam:PassedToService": ["ec2.*"]}})), ["Cambiaste"]),
    ("sin el resto que le sobra a Celia", nube(SOL, user_celia=lambda i: i["permisos"].pop(1)), ["user/celia"]),
    ("Teo sin tomar el rol", nube_teo_directo(), ["Bien esta parte"]),
    ("dos líneas para Marga", nube(SOL, user_marga=lambda i: i.update(permisos=[{"Sid": s, "Effect": "Allow", "Action": a, "Resource": C + "user/carteleria"} for s, a in (("A", "iam:CreateAccessKey"), ("B", "iam:DeleteAccessKey"))])), ["Bien esta parte"]),
):
    de_nuevo()
    poner("nube.json", texto)
    correr("revisar.py", "corte", dice=dice)

# 4. Otras tablas que cumplen.
de_nuevo()
poner("dibujo.csv", "desde;paso;hacia;lineas\nmarga;crea una clave;celia;RenovarClaves\nmarga;clave;nahuel;RenovarClaves\nmarga;Clave;teo;RenovarClaves\nMarga;clave;carteleria;RenovarClaves\nteo;toma;mantenimiento;TeoLoToma\nmantenimiento;escribir;mantenimiento;AjustarPermisos\npublicar-sitio;máquina;copias;PonerRol, CrearMaquina\npublicar-sitio;máquina;catalogo-web;CrearMaquina + PonerRol + CorreEnMaquina\nnahuel;escribir;todo;Administra\n")
poner("llega.csv", "identidad,llega,camino,explicacion\nmarga,Por pasos,marga > nahuel,\nteo,por dos pasos,mantenimiento,\npublicar-sitio,no,,No miré que copias confía en EC2\ncelia,directo,,\nnahuel,Directo,,\ncopias,directo,,\ncarteleria,no,,\ncatalogo-web,no llega,,\nasistente-consultas,no,,\n")
poner("parque.csv", "identidad,llega,camino,explicacion\nolivia,por pasos,\"olivia crea una clave de molinete-1 y le escribe cualquier permiso\",\nramon,por pasos,ramon > juegos > seguro,\npablo,directo,,\narchivo,no,,\nasistente-parque,no,,\n")
correr("revisar.py", dice=["Listo", "Previstas distinto y explicadas: role/publicar-sitio"])
de_nuevo("en")
poner("dibujo.csv", "from,step,to,lines\nmarga,creates a key,celia,RenovarClaves\nmarga,keys,nahuel,RenovarClaves\nmarga,key,teo,RenovarClaves\nmarga,key,carteleria,RenovarClaves\nteo,takes,mantenimiento,TeoLoToma\nmantenimiento,writes,everything,AjustarPermisos\npublicar-sitio,machine,copias,CrearMaquina PonerRol\npublicar-sitio,machine,catalogo-web,CrearMaquina PonerRol\n")
poner("parque.csv", "identity,reaches,path,explanation\nuser/olivia,in two steps,olivia > molinete-1 > any permission,\nuser/ramon,by steps,ramon > juegos > seguro,\nuser/pablo,direct,,\nrole/archivo,doesn’t reach,,\nrole/asistente-parque,No,,\n")
correr("revisar.py", dice=["Done"])
print("12 entregas distintas que cumplen: pasan")

# 5. Las que no cumplen se notan.
malos = {
    "no mira si crea": cambio(R, ("return crea and pasa and", "return pasa and")),
    "no mira si pasa": cambio(R, ("return crea and pasa and", "return crea and")),
    "no mira la confianza": cambio(R, ("return crea and pasa and confia_en(nube, rol, EC2)", "return crea and pasa")),
    "con una alcanza": cambio(R, ("return crea and pasa and confia_en(nube, rol, EC2)", "return crea or pasa or confia_en(nube, rol, EC2)")),
    "sin el servicio": cambio(R, (', {"iam:PassedToService": EC2})', ")")),
    "un solo paso": cambio(R, ("                pendientes.append(hacia)\n", "")),
    "no recuerda visitados": cambio(R, ("            if hacia not in caminos:\n                caminos[hacia] = caminos[actual] + [(actual, paso, hacia)]\n                pendientes.append(hacia)\n", "            caminos[hacia] = caminos[actual] + [(actual, paso, hacia)]\n            pendientes.append(hacia)\n")),
    "pierde el camino": cambio(R, ("caminos[actual] + [(actual, paso, hacia)]", "[(actual, paso, hacia)]")),
    "solo mira el comienzo": cambio(R, ("    for identidad in caminos:\n", "    for identidad in [inicio]:\n")),
    "no mira escribir": cambio(R, ("    return se_da_permisos(nube, caminos)", "    return None")),
    "corta en el primero": cambio(R, ("            return caminos[identidad]\n", "            return caminos[identidad]\n        return None\n")),
}
for que, texto in malos.items():
    de_nuevo()
    poner("recorrido.py", texto)
    correr("revisar.py", "programa", codigo=1, dice=["Tu recorrido no termina"] if que == "no recuerda visitados" else ["FALLA  hueco"])

planillas = "arn:aws:s3:::red-calafate-planillas/*"
for texto, dice in (
    (nube(SOL, role_publicar_sitio=linea("PonerRol", Resource="*")), "role/publicar-sitio todavía llega"),
    (nube(SOL, role_publicar_sitio=lambda i: (linea("PonerRol", Resource="*")(i), sumar("iam:PassRole", C + "role/copias", "Deny")(i))), "role/publicar-sitio: hoy está cortado, y vuelve"),
    (nube(SOL, role_publicar_sitio=lambda i: (linea("PonerRol", Resource="*")(i), sumar("s3:*", planillas, "Deny")(i))), "role/publicar-sitio todavía llega"),
    (nube(SOL, role_publicar_sitio=lambda i: i["permisos"].pop()), "crea una máquina con el rol catalogo-web"),
    (nube(SOL, role_copias=linea("LeerParaCopiar", Resource="arn:aws:s3:::red-calafate-catalogo/*")), "copias lee los préstamos"),
    (nube(SOL, user_marga=lambda i: (linea("RenovarClaves", Resource=C + "user/*")(i), sumar("iam:CreateAccessKey", C + "user/celia", "Deny")(i))), "user/marga todavía llega"),
    (nube(SOL, user_marga=lambda i: (linea("RenovarClaves", Resource=C + "user/*")(i), sumar("iam:CreateAccessKey", [C + "user/celia", C + "user/nahuel", C + "user/teo"], "Deny")(i))), "user/marga: hoy está cortado"),
    (nube(SOL, user_marga=linea("RenovarClaves", Action="iam:CreateAccessKey")), "borra la clave vieja"),
    (nube(SOL, role_mantenimiento=lambda i: i.update(confianza=[])), "teo cambia los permisos"),
    (nube(SOL, role_mantenimiento=linea("AjustarPermisos", Resource=[C + "role/catalogo-web", C + "role/mantenimiento"])), "user/teo todavía llega"),
    (nube(SOL, user_teo=sumar("s3:GetObject", planillas)), "user/teo todavía llega a los préstamos: directo"),
    (nube(SOL, user_teo=sumar("iam:UpdateAssumeRolePolicy", "*")), "user/teo todavía llega"),
    (nube(SOL, user_nahuel=lambda i: i["permisos"].clear()), "nahuel administra"),
    (nube(SOL, user_teo=lambda i: i["permisos"].append({"Sid": "Rara", "Effect": "Allow", "NotAction": "iam:*", "Resource": "*"})), "No lo puedo evaluar: la línea Rara"),
    (leer(SOL).replace('"Sid": "Planillas",', '"Sid": "Planillas"', 1), "está mal escrito cerca del renglón"),
):
    de_nuevo()
    poner("nube.json", texto)
    correr("revisar.py", "corte", codigo=1, dice=[dice])

D, L, P = (leer(f"solucion/{x}.csv") for x in ("dibujo", "llega", "parque"))
for archivo, texto, dice in (
    ("dibujo.csv", D.replace("role/publicar-sitio,maquina,role/copias,CrearMaquina y PonerRol\n", ""), "flechas que faltan: 1"),
    ("dibujo.csv", D + "user/celia,maquina,role/copias,PasarRoles\n", "esa flecha no está"),
    ("dibujo.csv", D + "role/publicar-sitio,maquina,role/asistente-consultas,CrearMaquina y PonerRol\n", "esa flecha no está"),
    ("dibujo.csv", D.replace("user/teo,tomar", "user/teo,clave"), "con otro paso"),
    ("dibujo.csv", D.replace("role/copias,CrearMaquina y PonerRol", "role/copias,CrearMaquina"), "falta el Sid"),
    ("llega.csv", L.replace("role/publicar-sitio,por pasos,role/publicar-sitio > role/copias", "role/publicar-sitio,no,"), "role/publicar-sitio: el recorrido da otra cosa"),
    ("llega.csv", L.replace("role/publicar-sitio > role/copias", "role/publicar-sitio > role/asistente-consultas"), "no por el camino que escribiste"),
    ("llega.csv", L.replace("user/marga > user/celia", "user/marga > user/carteleria"), "no por el camino que escribiste"),
    ("llega.csv", L.replace("user/marga,por pasos", "user/marga,directo"), "user/marga: el recorrido da otra cosa"),
    ("parque.csv", P.replace("role/asistente-parque,no", "role/asistente-parque,por pasos"), "role/asistente-parque: el recorrido"),
    ("parque.csv", P.replace("role/archivo,no", "role/archivo,directo"), "role/archivo: el recorrido"),
    ("parque.csv", P.replace("user/olivia,por pasos,user/olivia > user/molinete-1 > cualquier permiso", "user/olivia,no,"), "user/olivia: el recorrido"),
):
    de_nuevo()
    assert texto not in (D, L, P), dice
    poner(archivo, texto)
    correr("revisar.py", archivo[:-4], codigo=1, dice=[dice])
print("las que no cumplen: se notan")
