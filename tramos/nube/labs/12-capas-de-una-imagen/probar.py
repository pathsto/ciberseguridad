#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh: python3 probar.py COPIA CLASE"""
import json
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"
CLAVE = "clave-inventada-calafate-7Q2M9X"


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
    correr("imagen.py", "preparar", *(["en"] if lengua == "en" else []))
    if con_solucion:
        poner("aplicar.py", leer("solucion/aplicar.py"))
        poner("Dockerfile", leer("solucion/Dockerfile"))
        for tabla in ("vista", "recetas", "faro"):
            poner(f"{tabla}.csv", leer(f"solucion/{tabla}{'.en' if lengua == 'en' else ''}.csv"))


def cambio(texto, *pares):
    for viejo, nuevo in pares:
        assert viejo in texto, viejo
        texto = texto.replace(viejo, nuevo, 1)
    return texto


# 1. Lo publicado, en los dos idiomas: sin completar, con la solución, y cada bloque de la clase.
bloques = 0
codigo = leer("solucion/aplicar.py")
for lengua in ("es", "en"):
    es = lengua == "es"
    de_nuevo(lengua, con_solucion=False)
    correr("revisar.py", "programa", codigo=1, dice=["hueco 1, 2, 3, 4" if es else "Gap 1, 2, 3, 4"])
    correr("imagen.py", "ver", "calafate", codigo=1, dice=["hueco 1, 2, 3, 4" if es else "Gap 1, 2, 3, 4"])
    for parte in ("vista", "recetas", "faro"):
        correr("revisar.py", parte, codigo=1, dice=["FALLA" if es else "FAIL"])
    correr("revisar.py", "corregida", codigo=1, dice=["la clave sigue en la capa 2" if es else "the key is still in layer 2"])
    correr("imagen.py", "preparar", codigo=1)
    de_nuevo(lengua)
    salidas = [correr("revisar.py", dice=["no falta nada" if es else "nothing is missing"], calla=["nota ", "note "])]
    salidas += [correr("revisar.py", p) for p in ("vista", "programa", "recetas", "corregida", "faro")]
    salidas += [correr("imagen.py", *o) for o in (["alterar"], ["armar", "uno"], ["armar", "dos"], ["armar", "tres"], ["armar", "corregida"])]
    salidas.append(correr("imagen.py", "buscar", "dos", CLAVE))
    for archivo in sorted(clase.glob("*.md" if es else "*.en.md")):
        if es and archivo.name.endswith(".en.md"):
            continue
        contenido = archivo.read_text(encoding="utf-8")
        ordenes = set(re.findall(r"python3 (imagen\.py (?:seguir|capas|leer|config|ver|digests|buscar) [a-z][^`\n]*)", contenido))
        salidas += [correr(*o.split()) for o in sorted(ordenes) if not re.search(r" [A-Z]{3}", o)]
        for tipo, bloque in re.findall(r"^ *```(json|text|python|dockerfile)\n(.*?)^ *```", contenido, re.M | re.S):
            bloque = bloque.rstrip()
            if tipo == "json":
                json.loads(bloque)
            elif tipo == "python":
                assert bloque in codigo, f"{archivo.name}: este código no es el de la solución\n{bloque}"
            elif tipo == "dockerfile":
                assert bloque in {leer(f"{r}").strip() for r in ("solucion/Dockerfile", "sitio/Dockerfile")}, f"{archivo.name}: este Dockerfile no es el del laboratorio\n{bloque}"
            else:
                assert any(bloque in s for s in salidas), f"{archivo.name} publica algo que el laboratorio no muestra:\n{bloque}"
            bloques += 1
print(f"lo publicado: bien, en los dos idiomas. {bloques} bloques")

# 2. Las imágenes: cada blob se llama como su contenido, los tar se abren con tarfile y los digests no cambian de una máquina a otra.
import hashlib  # noqa: E402

de_nuevo()
for nombre in ("calafate", "faro", "curtiembre"):
    for blob in (trabajo / nombre / "blobs" / "sha256").iterdir():
        assert hashlib.sha256(blob.read_bytes()).hexdigest() == blob.name, blob
capa2 = json.loads(next(b for b in (trabajo / "calafate/blobs/sha256").iterdir() if b.read_bytes().startswith(b'{\n  "schemaVersion"')).read_text())["layers"][1]["digest"]
assert capa2 == "sha256:b2ecb69a85d3f825f3f3c432b9a5e0011418f621e765aac318fdc70a06c07e0d", capa2
listado = correr("-m", "tarfile", "-l", f"trabajo/calafate/blobs/{capa2.replace(':', '/')}")
assert listado.split() == ["srv/", "srv/app/", "srv/app/catalogo.clave", "srv/app/config.ini", "srv/app/servidor.py"], listado
with tarfile.open(trabajo / "calafate/blobs" / capa2.replace(":", "/")) as tar:
    assert tar.extractfile("srv/app/catalogo.clave").read().decode().strip() == CLAVE
correr("imagen.py", "alterar")
assert correr("imagen.py", "digests", "alterada").count("DISTINTO") == 1
assert "DISTINTO" not in correr("imagen.py", "digests", "rehecha")
print("las imágenes: bien")

# 3. Otros programas que cumplen.
P = codigo
UNA = "        for ruta in capa:\n            if es_marca(ruta):\n                tapar(vista, ruta)\n        for ruta in capa:\n            if not es_marca(ruta):\n                vista[ruta] = numero\n"
BUSCA = "        for ruta, contenido in capa.items():\n            if texto in contenido:\n                hallados.append((numero, ruta))\n"
BORRA = P[P.index("    borrado = carpeta"):P.index("\n\ndef aplicar")]
for texto in (
    cambio(P, (UNA, "        marcas = [r for r in capa if es_marca(r)]\n        for marca in marcas:\n            tapar(vista, marca)\n        vista.update({r: numero for r in capa if r not in marcas})\n")),
    cambio(P, (UNA, "        for ruta in list(capa):\n            if es_marca(ruta):\n                tapar(vista, ruta)\n                del capa[ruta]\n        for ruta in capa:\n            vista[ruta] = numero\n")),
    cambio(P, (BUSCA, "        for ruta in capa:\n            if capa[ruta].find(texto) >= 0:\n                hallados.insert(0, [numero, ruta])\n")),
    cambio(P, (BORRA, "    if nombre == OPACA:\n        fuera = [r for r in vista if r.startswith(carpeta)]\n    else:\n        cual = carpeta + nombre.replace(MARCA, '', 1)\n        fuera = [r for r in vista if (r + '/').startswith(cual + '/')]\n    for r in fuera:\n        vista.pop(r)\n")),
    cambio(P, ('"sha256:" + hashlib.sha256(datos).hexdigest()', 'f"sha256:{hashlib.new(\'sha256\', datos).hexdigest()}"')),
):
    de_nuevo()
    poner("aplicar.py", texto)
    correr("revisar.py", dice=["Listo"])

# 4. Otros Dockerfile que cumplen.
D, ORIGINAL = leer("solucion/Dockerfile"), leer("sitio/Dockerfile")
MONTA = "--mount=type=secret,id=clave bajar-catalogo --clave-en /run/secrets/clave"
for texto, dice in (
    (cambio(D, (" && rm -r /srv/app/ejemplos", "")), "ejemplos/ de la base"),
    (cambio(D, (MONTA, '--mount=type=secret,id=clave,env=CLAVE bajar-catalogo --clave "$CLAVE"')), "sitio está entero"),
    (cambio(D, (MONTA, '--mount=type=secret,id=clave bajar-catalogo --clave "$(cat /run/secrets/clave)"')), "sitio está entero"),
    (cambio(D, (MONTA, "--mount=type=secret,id=clave,target=/tmp/k,required=true \\\n    bajar-catalogo --clave-en=/tmp/k")), "sitio está entero"),
    (cambio(D, ("--mount=type=secret,id=clave", "--mount=target=/run/secrets/clave,type=secret")), "sitio está entero"),
    (cambio(D, ("CMD [", "USER 1000\nCMD [")), "sitio está entero"),
    (cambio(D, ('CMD ["python3", "/srv/app/servidor.py"]', "CMD python3 /srv/app/servidor.py")), "sitio está entero"),
    (cambio(ORIGINAL, (" catalogo.clave /srv", " /srv"), ("--clave-en /srv/app/catalogo.clave", "--clave-en /run/secrets/clave"), ("RUN ", "# la clave se monta\nRUN --mount=type=secret,id=clave "), ("rm /srv/app/catalogo.clave ", "rm ")), "sitio está entero"),
    ("FROM base-catalogo:1\nRUN --mount=type=secret,id=clave cp /run/secrets/clave /tmp/k && bajar-catalogo --clave-en /tmp/k && rm /tmp/k\nCOPY servidor.py /srv/app/\nCOPY config.ini /srv/app/\nCOPY ./leeme.txt /srv/app/leeme.txt\nCMD [\"python3\", \"/srv/app/servidor.py\"]\n", "sitio está entero"),
):
    de_nuevo()
    poner("Dockerfile", texto)
    correr("revisar.py", "corregida", dice=[dice])

# 5. Otras tablas que cumplen.
de_nuevo()
poner("vista.csv", "archivo;se_ve;capa;explicacion\n/etc/version-base;Si;capa 1;\nsrv/app/catalogo.clave;no;2;está tapada\nsrv/app/config.ini;sí;1;No vi que la capa 2 lo reemplaza\nsrv/app/ejemplos/dos.txt;NO;-;\nsrv/app/ejemplos/uno.txt;no;;\nsrv/app/ejemplos-es.txt;no;;Creí que la marca borraba todo lo que empieza igual\nsrv/app/indice.json;sí;3;\nsrv/app/leeme.txt;sí;la 4;\nsrv/app/servidor.py;sí;2;\nusr/bin/bajar-catalogo;sí;1;\n")
poner("recetas.csv", "receta,en_capa,en_configuracion,explicacion\nuno,\"en la capa 2, tapada\",no,\ndos,no,\"sí, en history\",\ntres,ninguna,no,\n")
poner("faro.csv", cambio(leer("solucion/faro.csv"), ("sí,3,2,", "sí,3,capa 2,ya no se ve"), ("configuracion,,,no,", "configuración,-,-,\"no: dice dónde buscarla\","), ("app.py,sí,4,ninguna", "app.py,sí,4,no")))
correr("revisar.py", dice=["Listo", "Previstas distinto y explicadas: srv/app/config.ini, srv/app/ejemplos-es.txt"])
de_nuevo("en")
poner("recetas.csv", "recipe,in_layer,in_config,explanation\nuno,layer 2,no,\ndos,none,yes: twice,\ntres,yes,no,I thought the mount stayed\n")
poner("faro.csv", cambio(leer("solucion/faro.en.csv"), ("yes,3,2,", "yes,layer 3,only in layer 2,"), ("configuracion,,,no,", "config,,,none,")))
correr("revisar.py", dice=["Done", "explained: tres"])
print("16 entregas distintas que cumplen: pasan")

# 6. Las que no cumplen se notan.
for hueco, texto in (
    (1, cambio(P, ('"sha256:" + ', ""))),
    (1, cambio(P, (".hexdigest()", ".hexdigest().upper()"))),
    (2, cambio(P, ('ruta.startswith(borrado + "/")', "ruta.startswith(borrado)"))),
    (2, cambio(P, (' or ruta.startswith(borrado + "/")', ""))),
    (2, cambio(P, ("        if nombre == OPACA:\n            sale = ruta.startswith(carpeta)\n        else:\n            sale", "        sale"), ("ruta == borrado or", "    ruta == borrado or"))),
    (2, cambio(P, ("borrado = carpeta + nombre", "borrado = nombre"))),
    (3, cambio(P, (UNA, "        for ruta in capa:\n            if es_marca(ruta):\n                tapar(vista, ruta)\n            else:\n                vista[ruta] = numero\n"))),
    (3, cambio(P, (UNA, "        for ruta in capa:\n            vista[ruta] = numero\n"))),
    (3, cambio(P, ("                vista[ruta] = numero\n", "                vista.setdefault(ruta, numero)\n"))),
    (3, cambio(P, ("            if not es_marca(ruta):\n                vista[ruta] = numero\n", "            vista[ruta] = numero\n"))),
    (4, cambio(P, (BUSCA, "        for ruta, contenido in capa.items():\n            if texto in contenido and numero == len(capas):\n                hallados.append((numero, ruta))\n"))),
    (4, cambio(P, ("if texto in contenido", "if texto == contenido"))),
):
    de_nuevo()
    poner("aplicar.py", texto)
    correr("revisar.py", "programa", codigo=1, dice=[f"FALLA  hueco {hueco}"])

for texto, dice in (
    (ORIGINAL, "sigue en la capa 2: srv/app/catalogo.clave"),
    (ORIGINAL + "RUN rm -f /srv/app/catalogo.clave\n", "sigue en la capa 2"),
    (leer("recetas/uno.Dockerfile"), "sigue en la capa 2"),
    (leer("recetas/dos.Dockerfile"), "quedó en la configuración: history"),
    (cambio(D, ("COPY", "ARG CLAVE\nENV CLAVE=$CLAVE\nCOPY")), "quedó en la configuración: config.Env[0]"),
    (cambio(D, (MONTA, MONTA + " && cp /run/secrets/clave /srv/app/copia.txt")), "sigue en la capa 3: srv/app/copia.txt"),
    (cambio(D, ("leeme.txt /srv", "leeme.txt catalogo.clave /srv")), "sigue en la capa 2"),
    (cambio(D, (MONTA + " && ", "")), "al sitio le falta srv/app/indice.json"),
    (cambio(D, (" config.ini", "")), "config.ini no es el del sitio"),
    (cambio(D, (" leeme.txt", "")), "leeme.txt no es el del sitio"),
    (D[:D.index("CMD")], "falta el CMD"),
    (cambio(D, ("--mount=type=secret,id=clave ", "")), "no existe /run/secrets/clave"),
    (cambio(D, ("id=clave", "id=otra")), "ningún secreto con id «otra»"),
    (cambio(D, (MONTA, MONTA + " && rm /run/secrets/clave")), "está montado"),
    (cambio(D, ("COPY", "WORKDIR /srv\nCOPY")), "no entiende WORKDIR"),
    (cambio(D, ("servidor.py config.ini leeme.txt", ".")), "no entiende «COPY"),
    (cambio(D, ("&&", ";")), "no entiende"),
    (cambio(D, ('"python3",', "'python3',")), "comillas dobles"),
    ("ARG CLAVE\n" + D, "no entiende ARG antes de FROM"),
    ("", "falta la instrucción FROM"),
):
    de_nuevo()
    poner("Dockerfile", texto)
    correr("revisar.py", "corregida", codigo=1, dice=[dice])

V, R, F = (leer(f"solucion/{x}.csv") for x in ("vista", "recetas", "faro"))
for archivo, texto, dice in (
    ("vista.csv", cambio(V, ("catalogo.clave,no,", "catalogo.clave,sí,2")), "srv/app/catalogo.clave: da otra cosa"),
    ("vista.csv", cambio(V, ("ejemplos-es.txt,sí,1", "ejemplos-es.txt,no,")), "ejemplos-es.txt: da otra cosa"),
    ("vista.csv", cambio(V, ("leeme.txt,sí,4", "leeme.txt,sí,")), "en «capa» va un número"),
    ("vista.csv", cambio(V, ("leeme.txt,sí,4", "leeme.txt,sí,1")), "leeme.txt: da otra cosa"),
    ("recetas.csv", cambio(R, ("uno,sí", "uno,no")), "uno: da otra cosa"),
    ("recetas.csv", cambio(R, ("dos,no,sí", "dos,no,no")), "dos: da otra cosa"),
    ("recetas.csv", cambio(R, ("tres,no,no", "tres,no,")), "va sí o no"),
    ("faro.csv", cambio(F, ("sí,3,2,", "sí,3,ninguna,")), "correo.conf: en «clave_en»"),
    ("faro.csv", cambio(F, ("sí,3,2,", "sí,3,2 y 3,")), "correo.conf: en «clave_en»"),
    ("faro.csv", cambio(F, ("ejemplo.env,no,,ninguna", "ejemplo.env,no,,1")), "ejemplo.env: en «clave_en»"),
    ("faro.csv", cambio(F, ("entrada.html,sí,3", "entrada.html,no,")), "entrada.html: no es eso"),
    ("faro.csv", cambio(F, ("grupo.html,no,", "grupo.html,sí,2")), "grupo.html: no es eso"),
    ("faro.csv", cambio(F, ("configuracion,,,no", "configuracion,,,sí")), "configuracion: mirá"),
    ("faro.csv", cambio(F, ("version-base,sí,1,ninguna", "version-base,sí,1,")), "falta «clave_en»"),
):
    de_nuevo()
    poner(archivo, texto)
    correr("revisar.py", archivo[:-4], codigo=1, dice=[dice])
correr("imagen.py", "ver", "nada", codigo=1, dice=["No encuentro la imagen", "calafate"])
correr("imagen.py", "leer", "faro", "9", "x", codigo=1, dice=["de 1 a 4"])
print("las que no cumplen: se notan")
