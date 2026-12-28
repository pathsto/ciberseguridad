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
    correr("redes.py", "preparar", *(["en"] if lengua == "en" else []))
    if con_solucion:
        for archivo in ("alcance.py", "reglas.json"):
            poner(archivo, leer(f"solucion/{archivo}"))
        for tabla in ("predicciones", "casos", "astillero"):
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
    huecos = ["hueco 1, 2, 3, 4" if es else "Gap 1, 2, 3, 4"]
    correr("revisar.py", "programa", codigo=1, dice=huecos)
    correr("redes.py", "correr", "calafate", codigo=1, dice=huecos)
    correr("revisar.py", "predicciones", codigo=1, dice=["c-01, c-02"])
    correr("revisar.py", "casos", codigo=1, dice=["1, 2, 3, 4, 5, 6"])
    correr("revisar.py", "astillero", codigo=1, dice=["x-1, x-2"])
    correr("revisar.py", "reglas", codigo=1, dice=["r-6", "203.0.113.24 → sitio-nuevo:22"])
    correr("redes.py", "preparar", codigo=1)
    de_nuevo(lengua)
    salidas = [correr("revisar.py", dice=["Listo" if es else "Done"], calla=["FALLA", "FAIL"])]
    codigo = leer("solucion/alcance.py")
    comandos = set()
    for archivo in sorted(clase.glob("*.md")) + [copia / "README.md", copia / "README.en.md"]:
        if archivo.name.endswith(".en.md") != es:
            comandos |= set(re.findall(r"^ *python3 (redes\.py (?:ver|correr|probar) .*|revisar\.py.*)$", archivo.read_text(encoding="utf-8"), re.M))
    salidas += [correr(*c.split()) for c in sorted(comandos)]
    for archivo in sorted(clase.glob("*.md")):
        if archivo.name.endswith(".en.md") == es:
            continue
        for tipo, bloque in re.findall(r"^ *```(json|text|python)\n(.*?)^ *```", archivo.read_text(encoding="utf-8"), re.M | re.S):
            bloque = bloque.rstrip()
            if tipo == "json":
                assert json.loads(bloque) in json.loads(leer("solucion/reglas.json")), bloque
            elif tipo == "python":
                assert bloque in codigo, f"{archivo.name}: este código no es el de la solución\n{bloque}"
            else:
                assert any(bloque in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{bloque}"
            bloques += 1
assert bloques >= 24, bloques
print(f"lo publicado: bien, en los dos idiomas. {bloques} bloques")

# 2. Lo que la clase afirma sobre las redes.
de_nuevo()
r = json.loads(leer("calafate/red.json"))
assert [len(r[k]) for k in ("subredes", "maquinas", "reglas", "conexiones")] == [3, 5, 9, 12]


def tabla(*args):
    return {f[:4]: " ".join(f.split()[4:]) for f in correr("redes.py", "correr", *args).split("\n")}


def difieren(a, b):
    return {k for k in a if a[k] != b[k]}


S = leer("solucion/alcance.py")
base = tabla("calafate")
assert difieren(base, tabla("calafate", "--corregidas")) == {"c-05", "c-09"}
poner("alcance.py", cambio(S, ('["prioridad"] < elegida', '["prioridad"] > elegida')))
al_reves = tabla("calafate")
assert difieren(base, al_reves) == {"c-05", "c-09"} and al_reves["c-09"].startswith("llega")
poner("alcance.py", S)
poner("reglas.json", json.dumps([x for x in r["reglas"] if x["id"] != "r-4"]))
for destino in ("sitio", "sitio-nuevo"):
    correr("redes.py", "probar", "calafate", "203.0.113.24", destino, "22", "--corregidas", dice=["falta permiso", "r-5"])
correr("redes.py", "probar", "calafate", "sitio-nuevo", "sitio", "22", dice=["llega", "r-4"])
for maquina, puerto in (("clientes", 0), ("sitio", 70000)):
    correr("redes.py", "probar", "calafate", maquina, "base", str(puerto), codigo=1)
# Con una ruta a internet en datos, copias sale y a base la frenan la dirección pública y r-8.
original = leer("calafate/red.json")
(copia / "calafate/red.json").write_text(json.dumps({**r, "rutas": r["rutas"] + [{"destino": "0.0.0.0/0", "sale_por": "internet", "subredes": ["datos"]}]}), encoding="utf-8")
correr("redes.py", "probar", "calafate", "copias", "192.0.2.200", "443", "--publica", "copias=198.51.100.99", dice=["llega"])
correr("redes.py", "probar", "calafate", "base", "192.0.2.200", "443", dice=["falta dirección pública"])
correr("redes.py", "probar", "calafate", "base", "192.0.2.200", "443", "--publica", "base=198.51.100.98", dice=["falta permiso", "r-8"])
(copia / "calafate/red.json").write_text(original, encoding="utf-8")
for maquina in ("copias", "asistente", "sitio-nuevo"):
    correr("redes.py", "probar", "calafate", maquina, "sitio", "22", dice=["llega", "r-4"])
correr("redes.py", "probar", "calafate", "base", "sitio", "22", dice=["falta permiso", "r-8"])
# Con los valores por defecto de la Red, en el astillero cambia solo x-3.
astillero = json.loads(leer("astillero/red.json"))
antes = tabla("astillero")
(copia / "astillero/red.json").write_text(json.dumps({**astillero, "por_defecto": r["por_defecto"]}), encoding="utf-8")
assert difieren(antes, tabla("astillero")) == {"x-3 "}
(copia / "astillero/red.json").write_text(json.dumps(astillero), encoding="utf-8")
# Las tablas del error plantado son las del archivo, y cada afirmación da lo que dice la solución.
club = json.loads(leer("club/red.json"))
for nombre in ("error.md", "error.en.md"):
    texto = (clase / nombre).read_text(encoding="utf-8")
    filas = re.findall(r"^\| (k-\d) \| (\w+) \| (\d+) \| (\w+) \| (.*?) \| `?(.*?)`?(?:, .*?)? \| (\w+) \|$", texto, re.M)
    assert len(filas) == len(club["reglas"]) == 6
    voces = {"in": "entrada", "out": "salida", "allow": "permitir", "reject": "rechazar", "all": "todos"}
    for (id_, sentido, prioridad, accion, aplica, otra, puertos), regla in zip(filas, club["reglas"]):
        limpio = [re.sub(r"(identidad|identity) `?([\w-]+)`?", r"identidad:\2", x) for x in (aplica, otra)]
        limpio[0] = "todas" if limpio[0] in ("todas", "all") else limpio[0]
        puerto = regla["puertos"] if regla["puertos"] == "todos" else str(regla["puertos"][0])
        esperada = (regla["id"], regla["sentido"], str(regla["prioridad"]), regla["accion"], regla["aplica_a"], regla["otra_punta"], puerto)
        assert (id_, voces.get(sentido, sentido), prioridad, voces.get(accion, accion), *limpio, voces.get(puertos, puertos)) == esperada, (esperada, limpio)
    for m in club["maquinas"]:
        assert re.search(rf"^\| `{m['nombre']}` \| {m['direccion']} \| {m['publica'] or '(no tiene|none)'} \| `{m['subred']}` \| `{m['identidad']}` \|$", texto, re.M), m
for args, dice in [
    ("203.0.113.90 camaras 8000", ["falta permiso", "k-4"]), ("203.0.113.50 turnos 443", ["llega", "k-1"]), ("192.0.2.15 turnos 443", ["falta permiso", "k-3"]),
    ("203.0.113.50 socios 5432", ["falta dirección"]), ("203.0.113.50 socios 5432 --publica socios=198.51.100.72", ["falta ruta"]),
    ("203.0.113.90 camaras 8000 --prioridad k-5=700", ["llega", "k-5"]), ("203.0.113.50 camaras 8000 --prioridad k-5=700", ["falta permiso", "k-4"]),
    ("turnos camaras 8000 --prioridad k-5=700", ["falta permiso", "k-4"]), ("turnos socios 5432", ["llega", "k-2"]),
]:
    correr("redes.py", "probar", "club", *args.split(), dice=dice)
print("las redes dicen lo que la clase afirma: bien")

# 3. Otras entregas que cumplen, en los dos idiomas.
R = json.loads(leer("solucion/reglas.json"))


def con(quitar=(), sumar=(), **cambios):
    """Las reglas originales con cambios: con(r4={"prioridad": 1}) o con(quitar=["r-5"])."""
    reglas = [dict(x, **cambios.get(x["id"].replace("-", ""), {})) for x in r["reglas"] if x["id"] not in quitar]
    return json.dumps(reglas + list(sumar), ensure_ascii=False, indent=2)


biblioteca = {"otra_punta": "203.0.113.24/32"}
buenas = {
    "programa con min y any": ("alcance.py", cambio(S,
        ("    for ruta in red[\"rutas\"]:\n        if maquina[\"subred\"] in ruta[\"subredes\"] and contiene(ruta[\"destino\"], direccion):\n            return True\n    return False\n",
         "    return any(contiene(x[\"destino\"], direccion) for x in red[\"rutas\"] if maquina[\"subred\"] in x[\"subredes\"])\n"),
        (S[S.index("    elegida = None"):S.index("    return elegida\n") + len("    return elegida\n")], "    if not reglas:\n        return None\n    return min(reglas, key=lambda x: (x[\"prioridad\"], x[\"accion\"] == \"permitir\"))\n"))),
    "programa con lista y sort": ("alcance.py", cambio(S,
        (S[S.index("    elegida = None"):S.index("    return elegida\n") + len("    return elegida\n")], "    reglas.sort(key=lambda x: x[\"accion\"], reverse=True)\n    reglas.sort(key=lambda x: x[\"prioridad\"])\n    return reglas[0] if reglas else None\n"),
        ("return ip_address(direccion) in ip_network(rango)", "return ip_address(direccion) in list([ip_network(rango)])[0]"),
        ("return LLEGA, regla", "return [LLEGA, regla]"))),
    "r-5 más atrás": ("reglas.json", con(["r-4"], r5={"prioridad": 1100})),
    "sin r-4 ni r-5": ("reglas.json", con(["r-4", "r-5"])),
    "r-4 convertida, sin r-6": ("reglas.json", con(["r-6"], r4={**biblioteca, "aplica_a": "todas", "nota": "biblioteca"})),
    "r-6 por identidad y otro nombre": ("reglas.json", con(["r-4", "r-6"], [{"id": "biblio", "sentido": "entrada", "prioridad": 10, "accion": "permitir", "aplica_a": "identidad:sitio", "otra_punta": "203.0.113.24", "puertos": [22]}])),
    "predicciones con otras palabras y punto y coma": ("predicciones.csv", "conexion;resultado;regla;explicacion\nc-01;Dirección;;\n2;Llega;r1;\nc-3;llega;R-2;\nc-04;falta direccion publica;-;\nc-05;Sí, llega;la r-4;\nc-06;permiso;por defecto;\nc-07;llega;2;\nc-08;No llega: falta la ruta;;\nc-09;falta permiso;r-05;\nc-10;Falta permiso;r-8;\nc-11;llega;r-7;\nc-12;falta permiso;r-9;\n"),
    "predicciones distintas, explicadas": ("predicciones.csv", cambio(leer("solucion/predicciones.csv"), ("c-03,llega,r-2,", "c-03,falta permiso,r-8,Tomé la respuesta como una salida"), ("c-12,falta permiso,r-9,", "c-12,falta permiso,ninguna,Miré solo la entrada"))),
    "casos con otras palabras": ("casos.csv", "caso,resuelve,porque,explicacion\n1,Política de acceso,x,\n2,politica,x,\n3,la red,x,había puesto las dos\n4,red y política,x,\n5,acceso,x,\n6,Red,x,\n"),
}
for que, (archivo, texto) in buenas.items():
    de_nuevo()
    poner(archivo, texto)
    correr("revisar.py", dice=["Listo"], calla=["FALLA"])
de_nuevo("en")
poner("predicciones.csv", "connection,result,rule,explanation\nc-01,address,,\nc-02,it gets there,r-1,\nc-03,arrives,r-2,\nc-04,no public address,,\nc-05,reaches,r-4,\nc-06,permission,default,\nc-07,gets there,r-2,\nc-08,doesn’t get there: no route,,\nc-09,no permission,r-5,\nc-10,rejected,r-8,\nc-11,Yes,r-7,\nc-12,no permission,r-9,\n")
poner("casos.csv", "case,solved by,why,explanation\n1,access policy,x,\n2,Policy,x,\n3,the network,x,\n4,network and policy,x,\n5,policy,x,\n6,network,x,\n")
correr("revisar.py", dice=["Done"], calla=["FAIL"])
print(f"{len(buenas) + 1} entregas distintas que cumplen: pasan")

# 4. Las que no cumplen se notan.
malos = {
    "el rango como texto": ("return ip_address(direccion) in ip_network(rango)", 'return direccion.startswith(rango.split("/")[0].rstrip("0").rstrip("."))'),
    "sin mirar la subred": ('maquina["subred"] in ruta["subredes"] and ', ""),
    "solo la primera ruta": ("            return True\n    return False", "            return True\n        return False\n    return False"),
    "el número más grande": ('["prioridad"] < elegida', '["prioridad"] > elegida'),
    "sin empate": (' and regla["accion"] == "rechazar"', " and False"),
    "rechazar siempre gana": ('elif regla["prioridad"] == elegida["prioridad"] and', "elif"),
    "la primera que aparece": ('if elegida is None or regla["prioridad"] < elegida["prioridad"]', "if elegida is None"),
    "permiso antes que ruta": (S[S.index("    for maquina, sentido, otra in partes:\n        if not hay_ruta"):], "    for maquina, sentido, otra in partes:\n        permitido, regla = permiso(red, maquina, sentido, otra, puerto)\n        if not permitido:\n            return SIN_PERMISO, regla\n    for maquina, sentido, otra in partes:\n        if not hay_ruta(red, maquina, otra[\"direccion\"]):\n            return SIN_RUTA, None\n    return LLEGA, regla\n"),
    "ruta de una sola punta": ('    for maquina, sentido, otra in partes:\n        if not hay_ruta', '    for maquina, sentido, otra in partes[:1]:\n        if sentido == "salida" and not hay_ruta'),
    "solo la entrada": ("        permitido, regla = permiso", '        if sentido == "salida" and len(partes) == 2:\n            continue\n        permitido, regla = permiso'),
    "no dice la regla": ("return SIN_PERMISO, regla", "return SIN_PERMISO, None"),
    "devuelve una sola cosa": ("return LLEGA, regla", "return LLEGA"),
}
for que, par in malos.items():
    de_nuevo()
    poner("alcance.py", cambio(S, par))
    correr("revisar.py", "programa", codigo=1, dice=["FALLA"])
P, C, A = (leer(f"solucion/{x}.csv") for x in ("predicciones", "casos", "astillero"))
extra = {"id": "z", "sentido": "entrada", "prioridad": 50, "accion": "permitir", "aplica_a": "todas", "otra_punta": "0.0.0.0/0", "puertos": [3306], "nota": ""}
for archivo, texto, dice in [
    ("reglas.json", con(), "no decide ninguna conexión: r-6"),
    ("reglas.json", con(["r-4"]), "tendría que llegar y no llega"),
    ("reglas.json", con(["r-6"]), "llega y no tendría que llegar"),
    ("reglas.json", con(r6={"prioridad": 400}), "llega y no tendría que llegar"),
    ("reglas.json", con(r4=biblioteca), "sitio-nuevo:22"),
    ("reglas.json", con(["r-6"], r4=biblioteca), "sitio-nuevo:22"),
    ("reglas.json", con(["r-4"], r6={"prioridad": 800, "otra_punta": "203.0.113.0/24"}), "llega y no tendría que llegar"),
    ("reglas.json", con(["r-4"], r6={"prioridad": 800, "puertos": "todos"}), "llega y no tendría que llegar"),
    ("reglas.json", con(["r-4"], [extra], r6={"prioridad": 800}), "llega y no tendría que llegar"),
    ("reglas.json", con(["r-4", "r-2"], r6={"prioridad": 800}), "base:5432"),
    ("reglas.json", con(["r-4"], r6={"prioridad": "800"}), "prioridad es un número"),
    ("reglas.json", con(["r-4"], r6={"otra_punta": "203.0.113.24/24"}), "un rango como"),
    ("reglas.json", con(["r-4"], r6={"accion": "allow"}), "permitir o rechazar"),
    ("reglas.json", leer("solucion/reglas.json").replace("},\n", "}\n", 1), "no se puede leer"),
    ("predicciones.csv", cambio(P, ("c-03,llega,r-2", "c-03,falta permiso,r-8")), "c-03: el resultado es otro"),
    ("predicciones.csv", cambio(P, ("c-09,falta permiso,r-5", "c-09,falta permiso,r-6")), "c-09: el resultado coincide"),
    ("predicciones.csv", cambio(P, ("c-06,falta permiso,ninguna", "c-06,falta permiso,")), "c-06: en «regla»"),
    ("predicciones.csv", cambio(P, ("c-06,falta permiso,ninguna", "c-06,falta permiso,r-1")), "c-06: el resultado coincide"),
    ("predicciones.csv", cambio(P, ("c-08,falta ruta", "c-08,no llega")), "c-08: en «resultado»"),
    ("predicciones.csv", cambio(P, ("c-08,falta ruta", "c-08,falta ruta y permiso")), "c-08: en «resultado»"),
    ("predicciones.csv", cambio(P, ("c-12,falta permiso,r-9,\n", "")), "falta la fila 12"),
    ("predicciones.csv", cambio(P, ("conexion,", "id,")), "El primer renglón"),
    ("casos.csv", cambio(C, ("4,las dos", "4,red")), "caso 4: no coincide"),
    ("casos.csv", cambio(C, ("1,política", "1,red")), "caso 1: no coincide"),
    ("casos.csv", cambio(C, ("2,política", "2,las dos")), "caso 2: no coincide"),
    ("casos.csv", cambio(C, ("6,red", "6,firewall")), "caso 6: en «resuelve»"),
    ("casos.csv", re.sub(r"^3,red,.*$", "3,red,,", C, flags=re.M), "caso 3: falta el porqué"),
    ("astillero.csv", cambio(A, ("x-3,falta permiso,ninguna", "x-3,llega,ninguna")), "x-3: el resultado es otro"),
    ("astillero.csv", cambio(A, ("x-5,falta permiso,a-7", "x-5,llega,a-6")), "x-5: el resultado es otro"),
]:
    de_nuevo()
    poner(archivo, texto)
    correr("revisar.py", archivo.split(".")[0], codigo=1, dice=["FALLA", dice])
for args in (["ver", "otra"], ["probar", "calafate", "192.0.2.1", "192.0.2.2", "22"], ["probar", "calafate", "sitio", "sitio", "22"], ["probar", "calafate", "198.51.100.10", "base", "22"], ["correr", "club", "--corregidas"], ["correr", "calafate", "--prioridad", "r-99=1"], ["correr", "calafate", "--publica"], []):
    correr("redes.py", *args, codigo=1)
print("las entregas que no cumplen se notan: bien")
