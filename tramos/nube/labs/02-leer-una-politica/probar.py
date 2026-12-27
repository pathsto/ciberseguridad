#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py COPIA CLASE publicado    lo que publica la clase y el error plantado
    python3 probar.py COPIA CLASE evaluadores  otros programas correctos, y errores que se tienen que notar
    python3 probar.py COPIA CLASE tablas       otras maneras de escribir las tablas, y lo que no vale
    python3 probar.py COPIA CLASE azar         miles de políticas contra un criterio escrito aparte

Cada parte usa su propia copia: se pueden correr a la vez.
"""
import json
import random
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
parte = sys.argv[3]
trabajo = copia / "trabajo"
NOMBRES = {"diez": "red", "trampas": "trampas", "caso": "caso"}
hechas = 0
azar = random.Random(2)


def correr(*args, codigo=0, dice=(), no_dice=("FALLA", "FAIL ")):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in no_dice if codigo == 0 else ():
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    hechas += 1
    return salida


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def publicado(nombre, lengua="es"):
    base, tipo = nombre.split(".")
    return (copia / f"solucion/{base}{'.en' if lengua == 'en' and tipo == 'csv' else ''}.{tipo}").read_text(encoding="utf-8")


def de_nuevo(lengua="es", con_solucion=True):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("evaluar.py", "preparar", *(["en"] if lengua == "en" else []))
    if con_solucion:
        poner("evaluador.py", publicado("evaluador.py"))
        for n in NOMBRES:
            poner(f"{n}.csv", publicado(f"{n}.csv", lengua))


def texto(archivo, sufijo):
    return (clase / f"{archivo}{sufijo}.md").read_text(encoding="utf-8")


if parte == "publicado":
    # 1. Antes de completar nada, y la solución publicada, en los dos idiomas.
    bloques = 0
    for lengua, sufijo in (("es", ""), ("en", ".en")):
        de_nuevo(lengua, con_solucion=False)
        salidas = [correr("revisar.py", "evaluador", codigo=1, dice=["hueco 1, 2, 3, 4" if lengua == "es" else "Gap 1, 2, 3, 4"])]
        correr("evaluar.py", "tabla", "diez", codigo=1, dice=["1, 2, 3, 4, 5, 6, 7, 8, 9, 10"])
        correr("evaluar.py", "preparar", codigo=1)
        de_nuevo(lengua)
        salidas.append(correr("revisar.py", dice=["no falta nada" if lengua == "es" else "nothing is missing"]))
        salidas += [correr("revisar.py", p) for p in ("evaluador", "tablas")]
        for n in NOMBRES:
            salidas.append(correr("evaluar.py", "tabla", n))
            assert (trabajo / f"tabla-{n}.txt").read_text(encoding="utf-8").rstrip() == salidas[-1]
        # Lo que publica la clase: cada política es la del archivo, y cada salida, la del programa.
        archivos = [json.loads(a.read_text(encoding="utf-8")) for c in ("red", "trampas", "caso", "vivero") for a in sorted((copia / c).glob("*.json"))]
        codigo = (copia / "solucion/evaluador.py").read_text(encoding="utf-8")
        for archivo in sorted(clase.glob("*.en.md" if lengua == "en" else "*.md")):
            if lengua == "es" and archivo.name.endswith(".en.md"):
                continue
            contenido = archivo.read_text(encoding="utf-8")
            ordenes = [re.sub(r"\\\n\s*", " ", o) for o in re.findall(r"^ *(python3 evaluar\.py pedir (?:.*\\\n)*.*)$", contenido, re.M)]
            salidas += [correr(*o.split()[1:]) for o in ordenes]
            for margen, tipo, bloque in re.findall(r"^( *)```(json|text|python)\n(.*?)^ *```", contenido, re.M | re.S):
                bloque = "\n".join(r[len(margen):] for r in bloque.rstrip().split("\n"))
                if tipo == "json":
                    # Los de las lecturas son ejemplos sueltos, a veces un pedazo: alcanza con que sean JSON.
                    hecho = json.loads(bloque if bloque.startswith("{") else "{" + bloque + "}")
                    assert archivo.name.startswith("lectura") or hecho in archivos, f"{archivo.name}: esta política no es la del laboratorio\n{bloque}"
                elif tipo == "python":
                    assert bloque in codigo, f"{archivo.name}: este código no es el de la solución\n{bloque}"
                else:
                    assert any(bloque in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{bloque}"
                bloques += 1
    print(f"solución publicada: bien, en los dos idiomas. {bloques} bloques de la clase, iguales a los archivos o a la salida")

    # 8. El error plantado: las nueve afirmaciones, con el evaluador.
    de_nuevo()
    F, S, E = "vivero-ejemplo-fotos", "vivero-ejemplo-sueldos/2027-02.csv", "s3:ExistingObjectTag/estado="
    for args, resultado in [
        (("role/pagina", "s3:GetObject", F + "/rosal.jpg", E + "publicada"), "permitido: LeerFotos"),
        (("role/pagina", "s3:GetObject", F + "/rosal.jpg"), "permitido: LeerFotos"),
        (("role/pagina", "s3:GetObject", F + "-familia/cumple.jpg"), "permitido: LeerFotos"),
        (("user/adela", "s3:GetObject", S), "permitido: SoloAdela"),
        (("user/bruno", "s3:GetObject", F + "/rosal.jpg"), "no hay permiso: ninguna línea"),
        (("user/adela", "s3:DeleteObject", S), "no hay permiso: ninguna línea"),
        (("role/pagina", "s3:GetObject", S, "--con-permiso"), "está prohibido: LaPaginaNo"),
        (("user/bruno", "s3:GetObject", S, "--con-permiso"), "permitido: PermisoDeManana"),
    ]:
        correr("evaluar.py", "pedir", "vivero", *args, dice=[resultado], no_dice=["Aviso"])
    correr("evaluar.py", "pedir", "vivero", "user/brunno", "s3:GetObject", "nada/x", dice=["Aviso: ninguna política"])
    correr("evaluar.py", "pedir", "nada", "user/bruno", "s3:GetObject", "x", codigo=1, dice=["No hay políticas"])

elif parte == "evaluadores":
    # 2. Los dos archivos para empezar son el mismo programa, y tienen los mismos huecos.
    sin_textos = [re.sub(r'""".*?"""|#.*|"(hueco|gap) \d"', "", (copia / "inicial" / n).read_text(encoding="utf-8")) for n in ("evaluador.py", "evaluador.en.py")]
    assert sin_textos[0] == sin_textos[1] and sin_textos[0].count("NotImplementedError") == 4

    # 3. Otras maneras correctas de escribir el evaluador.
    de_nuevo()
    CORTO = '''
from piezas import *
def cumple(op, vs, v):
    if op == "StringEquals": return v is not None and v in vs
    if op == "StringLike": return v is not None and any(coincide(x, v) for x in vs)
    return v is None or all(x != v for x in vs)
def toca(s, p):
    return (quien_coincide(s, p) and any(coincide(a.lower(), p["accion"].lower()) for a in como_lista(s["Action"]))
            and any(coincide(r, p["recurso"]) for r in como_lista(s["Resource"]))
            and all(cumple(op, como_lista(vs), dato(p, k)) for op, ks in s.get("Condition", {}).items() for k, vs in ks.items()))
def decidir(pedido, politicas):
    raro = forma_rara(politicas, pedido)
    if raro: return [NO_SE, raro]
    todas = list(sentencias(politicas))
    for _, s in todas:
        de_mas = set(s) - {"Sid", "Effect", "Principal", "Action", "Resource", "Condition"} or set(s.get("Condition", {})) - {"StringEquals", "StringLike", "StringNotEquals"}
        if de_mas: return NO_SE, sorted(de_mas)[0]
    tocan = [(n, s["Effect"]) for n, s in todas if toca(s, pedido)]
    for efecto, resultado in (("Deny", PROHIBIDO), ("Allow", PERMITIDO)):
        for n, e in tocan:
            if e == efecto: return resultado, n
    return SIN_PERMISO, "ninguna"
'''
    # El último Allow en lugar del primero, y dos vueltas en lugar de una.
    DOS_VUELTAS = publicado("evaluador.py").split("    # Hueco 4.")[0] + '''
    for sid, sentencia in sentencias(politicas):
        if sentencia["Effect"] == "Deny" and sentencia_coincide(sentencia, pedido):
            return PROHIBIDO, sid
    permitida = ""
    for sid, sentencia in sentencias(politicas):
        if sentencia["Effect"] == "Allow" and sentencia_coincide(sentencia, pedido):
            permitida = sid
    return (PERMITIDO, permitida) if permitida else (SIN_PERMISO, permitida)
'''
    for otro in (CORTO, DOS_VUELTAS):
        poner("evaluador.py", otro)
        correr("revisar.py", dice=["no falta nada"])

    # 4. Errores que alguien comete: cada uno se tiene que notar.
    BUENO = publicado("evaluador.py")
    for viejo, nuevo, donde in [
        ("coincide(patron, pedido[\"recurso\"])", "pedido[\"recurso\"].startswith(patron.rstrip(\"*\"))", "hueco 1"),
        ("coincide(patron, pedido[\"recurso\"])", "patron == pedido[\"recurso\"]", "hueco 1"),
        ("coincide(patron, pedido[\"recurso\"])", "coincide(patron.lower(), pedido[\"recurso\"].lower())", "mayúsculas"),
        ("elemento not in ELEMENTOS", "elemento == \"NotAction\"", "NotResource"),
        ("operador not in OPERADORES", "False", "hueco 2"),
        ("operador not in OPERADORES", "not operador.startswith(tuple(OPERADORES))", "empieza como uno conocido"),
        ("return valor not in valores", "return valor is not None and valor not in valores", "StringNotEquals, el pedido no trae"),
        ("    if valor is None:\n        return False\n", "    if valor is None:\n        return True\n", "StringEquals, el pedido no trae"),
        ("        return valor in valores\n", "        return any(coincide(v, valor) for v in valores)\n", "no usa comodines"),
        ("        return valor in valores\n", "        return valor == valores[0]\n", "dos valores"),
        ("                return PROHIBIDO, sid\n", "                return (PERMITIDO, permiso) if permiso else (PROHIBIDO, sid)\n", "un Deny después del Allow"),
        ("    return SIN_PERMISO, None", "    return PROHIBIDO, None", "sin políticas"),
        ("            permiso = permiso or sid", "            return PERMITIDO, sid", "un Deny después del Allow"),
        ("return PERMITIDO, permiso", "return PERMITIDO, \"Allow\"", "otra línea"),
        ("return SIN_PERMISO, None", "return SIN_PERMISO", "dos cosas"),
    ]:
        assert BUENO.count(viejo) == 1, viejo
        poner("evaluador.py", BUENO.replace(viejo, nuevo))
        correr("revisar.py", "evaluador", codigo=1, dice=["FALLA", donde])
    poner("evaluador.py", "def decidir(:\n")
    correr("revisar.py", codigo=1, dice=["no se puede cargar"])

elif parte == "tablas":
    # 5. Las tablas: otras maneras de escribir lo mismo, y lo que no vale.
    FORMAS = {"permitido": ["Permitido", "se permite", "allowed", "está permitido"], "está prohibido": ["Prohibido", "ESTA PROHIBIDO", "It is forbidden", "denegación explícita", "explicit deny"],
              "no hay permiso": ["sin permiso", "No hay permiso.", "there is no permission", "no permission", "implicit deny"], "no lo puedo evaluar": ["«no lo puedo evaluar»", "No se puede evaluar", "I can’t evaluate this", "can't evaluate"]}
    for vuelta in range(12):
        de_nuevo()
        for n in NOMBRES:
            filas = publicado(f"{n}.csv").splitlines()
            nuevas = []
            for f in filas[1:]:
                num, prev, linea, _ = f.split(",")
                linea = "" if linea == "ninguna" and azar.random() < .5 else azar.choice([linea, linea.lower(), f"{linea} (identidad-copias)", f"identidad-copias / {linea}"])
                nuevas.append((num.upper(), azar.choice(FORMAS[prev]), linea, ""))
            azar.shuffle(nuevas)
            sep = azar.choice([",", ";"])
            poner(f"{n}.csv", "\ufeff" * (vuelta % 2) + "\r\n".join([sep.join(filas[0].split(","))] + [sep.join(f) for f in nuevas]) + "\r\n")
        correr("revisar.py", dice=["no falta nada"])

    BIEN = publicado("diez.csv")
    for viejo, nuevo, dice in [
        ("4,permitido,GuardarCopias,", "4,no hay permiso,,", "falta explicar la diferencia en 4"),
        ("5,está prohibido,NoVerPrestamos,", "5,está prohibido,TodoElAlmacenamiento,", "falta explicar la diferencia en 5"),
        ("5,está prohibido,NoVerPrestamos,", "5,está prohibido,TodoElAlmacenamiento NoVerPrestamos,", "falta explicar la diferencia en 5"),
        ("5,está prohibido,NoVerPrestamos,", "5,está prohibido,,", "falta la línea"),
        ("5,está prohibido,NoVerPrestamos,", "5,denegado,,", "uno de estos cuatro"),
        ("5,está prohibido,NoVerPrestamos,\n", "", "falta predecir 5"),
        ("5,está prohibido", "4,está prohibido", "repetido"),
    ]:
        de_nuevo()
        assert viejo in BIEN
        poner("diez.csv", BIEN.replace(viejo, nuevo))
        correr("revisar.py", codigo=1, dice=[dice])
    # Una predicción equivocada y explicada es una entrega válida.
    de_nuevo()
    poner("diez.csv", BIEN.replace("4,permitido,GuardarCopias,", '4,no hay permiso,,"No miré que copias* también alcanza a copias-viejas, que empieza igual"'))
    correr("revisar.py", dice=["difieren 4", "no falta nada"])
    correr("evaluar.py", "tabla", "diez", dice=["Coinciden 9 de 10"])

elif parte == "azar":
    # 6. Miles de políticas al azar: el evaluador publicado contra un criterio escrito aparte, sin expresiones regulares.
    sys.dont_write_bytecode = True
    sys.path[:0] = [str(copia), str(copia / "solucion")]
    import evaluador  # noqa: E402
    from piezas import NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO, con_permiso, politicas_de  # noqa: E402


    def calza(patron, dato):
        if not patron:
            return not dato
        if patron[0] == "*":
            return any(calza(patron[1:], dato[i:]) for i in range(len(dato) + 1))
        return bool(dato) and patron[0] in ("?", dato[0]) and calza(patron[1:], dato[1:])


    def aparte(pedido, politicas):
        efectos = set()
        for politica in politicas:
            for s in politica["documento"]["Statement"]:
                if politica["del_recurso"] and s["Principal"] != "*" and s["Principal"]["AWS"] != pedido["quien"]:
                    continue
                if not calza(s["Action"], pedido["accion"]) or not any(calza(r, pedido["recurso"]) for r in s["Resource"]):
                    continue
                cumple = True
                for operador, claves in s.get("Condition", {}).items():
                    for clave, valores in claves.items():
                        hay = pedido["datos"].get(clave)
                        alguno = hay is not None and any(calza(v, hay) if operador == "StringLike" else v == hay for v in valores)
                        cumple = cumple and alguno != (operador == "StringNotEquals")
                if cumple:
                    efectos.add(s["Effect"])
        return PROHIBIDO if "Deny" in efectos else PERMITIDO if "Allow" in efectos else SIN_PERMISO


    gente = [f"arn:aws:iam::111122223333:{q}" for q in ("user/a", "role/b")]
    vistos = {}
    for _ in range(20000):
        politicas = []
        for del_recurso in (False, True):
            lista = []
            for n in range(azar.randint(0, 3)):
                s = {"Sid": f"S{n}", "Effect": azar.choice(["Allow", "Allow", "Deny"]), "Action": azar.choice(["s3:*", "s3:GetObject", "s3:?etObject", "s3:PutObject"]),
                     "Resource": azar.sample(["arn:aws:s3:::x", "arn:aws:s3:::x/*", "arn:aws:s3:::x*", "*", "arn:aws:s3:::x/a?", "arn:aws:s3:::*b*"], azar.randint(1, 2))}
                if del_recurso:
                    s["Principal"] = azar.choice(["*", {"AWS": gente[0]}, {"AWS": gente[1]}])
                if azar.random() < .5:
                    s["Condition"] = {op: {azar.choice("kj"): azar.sample(["u", "v", "u*", "?"], azar.randint(1, 2))} for op in azar.sample(["StringEquals", "StringLike", "StringNotEquals"], azar.randint(1, 2))}
                lista.append(s)
            politicas.append({"nombre": "p", "del_recurso": del_recurso, "documento": {"Version": "2012-10-17", "Statement": lista}})
        pedido = {"quien": azar.choice(gente), "accion": azar.choice(["s3:GetObject", "s3:PutObject"]), "recurso": "arn:aws:s3:::" + azar.choice(["x", "x/a", "x/ab", "x-b/a"]),
                  "datos": {k: azar.choice(["u", "v", "uv"]) for k in "kj" if azar.random() < .6}}
        da, linea = evaluador.decidir(pedido, politicas)
        assert da == aparte(pedido, politicas), (da, pedido, json.dumps(politicas))
        vistos[da] = vistos.get(da, 0) + 1
    assert min(vistos.values()) > 1000, vistos

    # 7. Los casos de la clase, también contra ese criterio, y lo que el recorte no lee.
    for carpeta in NOMBRES.values():
        for pedido in json.loads((copia / carpeta / "pedidos.json").read_text(encoding="utf-8")):
            politicas = politicas_de(carpeta, pedido)
            politicas = con_permiso(politicas, pedido) if pedido.get("con_permiso") else politicas
            da, _ = evaluador.decidir(pedido, politicas)
            if da != NO_SE:
                for p in politicas:
                    for s in p["documento"]["Statement"]:
                        for lista in [s] + list(s.get("Condition", {}).values()):
                            for k in lista:
                                if k == "Resource" or lista is not s:
                                    lista[k] = lista[k] if isinstance(lista[k], list) else [lista[k]]
                        s["Action"] = s["Action"] if isinstance(s["Action"], str) else next((a for a in s["Action"] if calza(a, pedido["accion"])), "-")
                assert da == aparte(pedido, politicas), pedido
    base = {"Sid": "S", "Effect": "Allow", "Action": "s3:*", "Resource": "*"}
    para = lambda s, del_recurso=False: [{"nombre": "p", "del_recurso": del_recurso, "documento": {"Statement": s}}]
    uno = {"quien": gente[0], "accion": "s3:GetObject", "recurso": "arn:aws:s3:::x/a", "datos": {}}
    assert evaluador.decidir(uno, para(base)) == (PERMITIDO, "S")
    for politicas in (para({**base, "Resource": "arn:aws:s3:::x/${aws:username}"}), para({**base, "Principal": "*"}), para(base, True), para({**base, "Effect": "allow"}), para({**base, "Action": "ec2:StartInstances"}), para({**base, "Action": []}),
                      para({**base, "Resource": "arn:aws:iam::111122223333:user/*"}), para({**base, "Condition": {"StringLike": {"k": []}}}), [{"nombre": "p", "del_recurso": False, "documento": {}}],
                      para({**base, "Principal": {"AWS": "arn:aws:iam::111122223333:root"}}, True), para({**base, "Principal": {"AWS": "arn:aws:iam::444455556666:user/a"}}, True),
                      para({**base, "Principal": {"Service": "s3.amazonaws.com"}}, True), para({**base, "Principal": {"AWS": "arn:aws:iam::111122223333:user/*"}}, True)):
        assert evaluador.decidir(uno, politicas)[0] == NO_SE, politicas
    assert evaluador.decidir({**uno, "accion": "ec2:StartInstances"}, para(base))[0] == NO_SE
    assert evaluador.decidir({**uno, "quien": "arn:aws:iam::444455556666:user/a"}, para(base))[0] == NO_SE
    print(f"{sum(vistos.values())} políticas al azar: {vistos}")

else:
    sys.exit(__doc__.strip())
print(f"{parte}: bien, {hechas} corridas")
