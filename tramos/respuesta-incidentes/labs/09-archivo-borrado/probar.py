#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py local COPIA CLASE         solo con Python
    python3 probar.py sleuthkit COPIA CLASE     en un Debian 13 con Sleuth Kit y xxd: corre las órdenes publicadas (solo en el CI)
    python3 probar.py salidas COPIA CLASE       escribe COPIA/ejemplo/salidas.txt
"""
import csv
import hashlib
import io
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

if len(sys.argv) != 4:
    sys.exit(__doc__)
modo, copia, clase = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
trabajo = copia / "trabajo"
entorno = {**os.environ, "LC_ALL": "C.UTF-8", "TZ": "America/Lima"}  # Otro huso: nada tiene que depender del de la máquina.
hechas = 0
sys.path.insert(0, str(copia))
import armar  # noqa: E402
from leer import Imagen  # noqa: E402


def comprobar(que, cierto):
    global hechas
    assert cierto, que
    hechas += 1


def correr(*args, codigo=0, dice=(), no_dice=()):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, env=entorno)
    salida = r.stdout + r.stderr
    comprobar(f"{args}: error del programa\n{salida}", "Traceback" not in salida)
    comprobar(f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}", r.returncode == codigo)
    for d in [dice] if isinstance(dice, str) else dice:
        comprobar(f"{args}: falta «{d}»\n{salida}", d in salida)
    for d in [no_dice] if isinstance(no_dice, str) else no_dice:
        comprobar(f"{args}: sobra «{d}»\n{salida}", d not in salida)
    return salida


def bash(orden):
    """Corre una orden publicada. Los bytes de lo recuperado van a un archivo, no a la salida."""
    r = subprocess.run(["bash", "-c", "set -e -o pipefail\n" + orden], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", cwd=copia, env=entorno)
    assert r.returncode == 0, f"{orden}\nsalió con {r.returncode}\n{r.stdout}"
    return r.stdout


def bloques(archivo, lenguaje):
    """Los bloques de código de un Markdown, sin la sangría de la lista."""
    texto = (clase / archivo).read_text(encoding="utf-8")
    return [re.sub(rf"^{m[1]}", "", m[2], flags=re.M) for m in re.finditer(rf"^( *)```{lenguaje}\n(.*?)^\1```$", texto, re.M | re.S)]


def ordenes(comienzo):
    """Los renglones de la práctica que empiezan así."""
    halladas = [r for b in bloques("practica.md", "sh") for r in b.splitlines() if r.startswith(comienzo)]
    assert halladas, f"la práctica no tiene «{comienzo}»"
    return halladas


def sha(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def empezar(*idioma):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("preparar.py", *idioma)
    shutil.copyfile(trabajo / "original.img", trabajo / "copia.img")


def escribir(nombre, texto):
    (trabajo / nombre).write_text(texto, encoding="utf-8")


def tabla(*cambios, base="archivos.csv", sep=","):
    """Escribe archivos.csv desde la solución, con cambios (entrada, columna, valor)."""
    filas = list(csv.DictReader(io.StringIO((copia / "solucion" / base).read_text(encoding="utf-8"))))
    for n, columna, valor in cambios:
        filas[n - 4][columna] = valor
    salida = io.StringIO()
    escritor = csv.DictWriter(salida, list(filas[0]), delimiter=sep, lineterminator="\n")
    escritor.writeheader()
    escritor.writerows(filas)
    escribir("archivos.csv", salida.getvalue())


def probar_formas():
    """Cada celda, escrita de otras maneras que valen, y de otras que no."""
    vale = [("entradas", (4, "nombre", v)) for v in ("_OCIOS.TXT", "_ocios.txt", "?OCIOS.TXT", "OCIOS.TXT", "_OCIOS   TXT", "«_OCIOS.TXT»")]
    vale += [("entradas", (4, "tamano", v)) for v in ("2.916", "2,916", "2916 bytes", "0x0b64", "0xB64")] + [("entradas", (4, "primer_cluster", v)) for v in ("cluster 5", "0x05")]
    vale += [("prediccion", (4, "clusters", v)) for v in ("5 a 10", "5, 6, 7, 8, 9 y 10", "del 5 al 10", "5 to 10", "5–10", "5 6 7 8 9 10")]
    vale += [("prediccion", (4, "ocupados", v)) for v in ("9 y 10", "9,10", "10 y 9", "los clusters 9 y 10", "el 9 y el 10", "9 y el 10")] + [("prediccion", (5, "ocupados", v)) for v in ("ninguno", "Ninguno", "none", "0", "-", "nada")]
    vale += [("prediccion", (4, "prediccion", v)) for v in ("parcial", "En parte", "en parte, los primeros cuatro", "completo", "nada")]
    vale += [("recuperados", (5, "coincide", v)) for v in ("sí", "Si", "yes", "sí, es igual")] + [("recuperados", (4, "coincide", v)) for v in ("No", "NO", "no, sigue otro archivo")]
    for parte, cambio in vale:
        tabla(cambio)
        correr("revisar.py", parte, no_dice="FALLA")
    # Proponer una letra y predecir mal se preguntan, y no frenan.
    for letra in "PLV":
        tabla((5, "nombre", f"{letra}ISTA.TXT"))
        correr("revisar.py", "entradas", dice=f"la «{letra}» no está en la entrada", no_dice="FALLA")
    tabla((4, "prediccion", "completo"))
    correr("revisar.py", "recuperados", dice="4: habías predicho «completo»", no_dice="FALLA")

    for parte, cambio, dice in (
            ("entradas", (4, "nombre", ""), "falta el nombre"), ("entradas", (4, "nombre", "_SOCIOS.TXT"), "no es el nombre"), ("entradas", (6, "nombre", "_ONVENIO"), "no es el nombre"),
            ("entradas", (4, "tamano", "25611"), "dalos vuelta"), ("entradas", (4, "tamano", "2.915"), "bytes 28 a 31"), ("entradas", (4, "tamano", "mucho"), "va un número"),
            ("entradas", (4, "primer_cluster", "1280"), "dalos vuelta"), ("entradas", (4, "primer_cluster", "36"), "bytes 26 y 27"),
            ("prediccion", (4, "clusters", "5-9"), "redondeá para arriba"), ("prediccion", (4, "clusters", "36-41"), "restales 31"), ("prediccion", (4, "clusters", "5-8, 11, 12"), "leería hoy"),
            ("prediccion", (4, "clusters", ""), "van números"), ("prediccion", (4, "ocupados", "ninguno"), "archivo a la vista"), ("prediccion", (5, "ocupados", "11"), "archivo a la vista"),
            ("prediccion", (6, "ocupados", "15"), "archivo a la vista"), ("prediccion", (4, "prediccion", ""), "va completo"), ("prediccion", (4, "prediccion", "quizás"), "va completo"),
            ("recuperados", (4, "coincide", "si"), "NO es el de antes"), ("recuperados", (5, "coincide", "no"), "es el de antes"), ("recuperados", (6, "coincide", ""), "va si o no"),
            ("entradas", (6, "entrada", "7"), "un renglón para cada entrada")):
        tabla(cambio)
        correr("revisar.py", parte, codigo=1, dice=dice)
    for texto, dice in (("entrada,nombre\n4,x\n", "El primer renglón"), ((copia / "solucion/archivos.csv").read_text(encoding="utf-8").replace("9-10", "9,10"), "9 columnas"),
                        ("".join((copia / "solucion/archivos.csv").read_text(encoding="utf-8").splitlines(True)[:3]), "falta el renglón de la entrada 6")):
        escribir("archivos.csv", texto)
        correr("revisar.py", "entradas", codigo=1, dice=dice)
    tabla()


def probar_recuperados():
    ruta = trabajo / "recuperado-4.txt"
    bueno = ruta.read_bytes()
    for contenido, dice in ((bueno[:2048], "no es lo que icat saca"), (bueno.replace(b"\n", b"\r\n"), "no es lo que icat saca"), (armar.contenidos()["SOCIOS.TXT"], "no es lo que icat saca")):
        ruta.write_bytes(contenido)
        correr("revisar.py", "recuperados", codigo=1, dice=dice)
    ruta.unlink()
    correr("revisar.py", "recuperados", codigo=1, dice="no encuentro trabajo/recuperado-4.txt")
    ruta.write_bytes(bueno)
    ruta.chmod(0o755)
    correr("revisar.py", "recuperados", codigo=1, dice="se puede ejecutar")
    ruta.chmod(0o644)


def probar_informe():
    informe, bitacora = ((copia / "solucion" / n).read_text(encoding="utf-8") for n in ("informe.txt", "bitacora.csv"))
    for campo in ("archivo_4", "quien_los_borro", "leyeron_la_lista"):
        escribir("informe.txt", re.sub(rf"^{campo}: .*", f"{campo}: ", informe, flags=re.M))
        correr("revisar.py", "informe", codigo=1, dice=f"en {campo} va una frase")
    escribir("informe.txt", informe)
    for de, a, dice in (("accion", "charla", "el tipo es"), ("pregunta", "decision", "falta una entrada de tipo pregunta"), ("2027-09-09T14:05:00Z", "14:05", "las horas van así"),
                        ("2027-09-09T14:05:00Z", "2027-09-09T14:30:00Z", "antes de que pasara"), ("revisar.py recuperados y hashes-antes.csv", "", "falta la evidencia"), ("\n3,", "\n7,", "tiene el número «7»")):
        assert de in bitacora
        escribir("bitacora.csv", bitacora.replace(de, a, 1))
        correr("revisar.py", "informe", codigo=1, dice=dice)
    escribir("bitacora.csv", bitacora)


def entrega_distinta(idioma):
    """Otra entrega completa y válida, escrita sin mirar la solución. La primera predice mal una y propone una letra; la segunda usa punto y coma y corrige una entrada."""
    if idioma == "es":
        escribir("archivos.csv", "entrada,nombre,tamano,primer_cluster,clusters,ocupados,prediccion,coincide\n6,?ONVENIO.TXT,1344 bytes,15,\"15, 16 y 17\",todos: 15 16 17,nada,No\n"
                 "4,_ocios.txt,2.916,0x05,5 a 10,9 y 10,completo,no\n5,PISTA.TXT,1.886,11,11 a 14,ninguno,completo,sí\n".replace("todos: ", ""))
        escribir("informe.txt", "# mis notas\narchivo_4: Existió y medía 2916 bytes.\nSe lee el comienzo, hasta el socio 055.\narchivo_5: Es igual al original: el hash da lo mismo.\narchivo_6: Quedan el nombre y el tamaño, y nada del texto.\n"
                 "quien_los_borro: El disquete no guarda cuentas. Le preguntaría a quien usa la sala.\nleyeron_la_lista: Hay una fecha de acceso, y no dice quién ni qué fue.\n")
        escribir("bitacora.csv", "numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige\n1,2027-09-09T18:00Z,2027-09-09T18:00Z,yo,acción,Hice la copia,,hash 1338bb84,\n"
                 "2,2027-09-09 18:30Z,2027-09-09 18:40Z,yo,Hecho,La entrada 5 coincide y las otras no,,hashes-antes.csv,\n3,2027-09-09T18:50Z,2027-09-09T18:50Z,yo,pregunta,¿Quién usó la sala?,,,\n")
        return ["mirá   ", "habías predicho «completo»", "No falta nada."]
    escribir("archivos.csv", "entrada;nombre;tamano;primer_cluster;clusters;ocupados;prediccion;coincide\n4;_OCIOS TXT;2,916;5;5 to 10;9 and 10;partly;NO\n5;_ISTA TXT;0x75e;11;11, 12, 13, 14;none;whole;Yes\n6;_ONVENIOTXT;1344;15;15-17;15-17;nothing;no\n")
    escribir("informe.txt", "archivo_4: The first 55 members can be read and the rest is lost.\narchivo_5: Same hash as before, so it is the original.\narchivo_6: Name and size only. The bytes are from the schedule.\n"
             "quien_los_borro: Not in the disk: FAT keeps no accounts.\nleyeron_la_lista: Unknown. Something touched it on 30 August.\n")
    escribir("bitacora.csv", "numero;hora_hecho;hora_anotado;quien;tipo;que;motivo;evidencia;corrige\n1;2027-09-09T10:00:00Z;2027-09-09T10:01:00Z;me;action;Copied the image;;sha256;\n2;2027-09-09T10:20:00Z;2027-09-09T10:21:00Z;me;fact;Two files match;;hashes;\n"
             "3;2027-09-09T10:20:00Z;2027-09-09T10:30:00Z;me;fact;Only entry 5 matches;I read it wrong;hashes;2\n4;2027-09-09T10:40:00Z;2027-09-09T10:41:00Z;me;question;Is there a backup?;;;\n")
    return ["Nothing is missing."]


def relojeria(archivo):
    """La parte 7: se arma ese disquete y tiene que dar lo que dicen la consigna y la solución."""
    f = lambda dia, hora, minuto=0: (2027, 3, dia, hora, minuto)
    entradas = [("HORARIO.TXT", [2, 3, 4], f(1, 9), f(1, 9), f(1, 9)[:3], False), ("PRECIOS.TXT", [8, 9, 10, 11], f(3, 10), f(3, 10, 30), f(3, 10)[:3], True),
                ("PEDIDOS.TXT", [10, 11, 12, 13], f(20, 11), f(20, 11, 8), f(20, 11)[:3], True), ("CLIENTES.TXT", [20, 21, 22, 23], f(22, 15), f(22, 15, 16), f(22, 15)[:3], True),
                ("TURNOS.TXT", [20], f(25, 9), f(25, 9), f(25, 9)[:3], False)]
    textos = {"HORARIO.TXT": b"h" * 1300, "PRECIOS.TXT": b"p" * 1900, "PEDIDOS.TXT": b"d" * 1700, "CLIENTES.TXT": b"c" * 2000, "TURNOS.TXT": b"t" * 300}
    (copia / "relojeria.img").write_bytes(armar.armar(entradas, textos))
    mostrado = correr("leer.py", "xxd", "relojeria.img", "9760", "96")
    comprobar(f"{archivo}: las entradas de la parte 7\n{mostrado}", mostrado in bloques(archivo, "text"))
    lector = Imagen(copia / "relojeria.img")
    comprobar("PRECIOS: mitad y mitad", lector.contenido(4) == b"p" * 1024 + b"d" * 876)
    comprobar("PEDIDOS entero", lector.contenido(5) == textos["PEDIDOS.TXT"])
    comprobar("CLIENTES: 512 bytes de TURNOS", lector.contenido(6) == textos["TURNOS.TXT"].ljust(512, b"\0"))
    comprobar("CLIENTES: el resto sigue en el byte 26624", lector.datos[26624:26624 + 1488] == b"c" * 1488)


def recorrido():
    """Las órdenes de la práctica que leen la imagen con leer.py, en orden, con su salida."""
    texto = "Lo que da leer.py en cada paso de la práctica. Tiene las respuestas.\n"
    pasos = ordenes("python3 leer.py xxd") + ordenes("python3 leer.py fls") + ordenes("python3 leer.py istat") + ["python3 leer.py istat trabajo/copia.img " + n for n in "456"] + ordenes("python3 leer.py icat")
    for orden in pasos + ["wc -c < trabajo/recuperado-" + n + ".txt" for n in "456"] + ["cat trabajo/hashes-antes.csv"]:
        salida = bash(orden)
        texto += f"\n$ {orden}\n" + (salida.strip() + "\n" if orden.startswith("wc") else salida)
    for n in "456":
        texto += f"\n$ python3 preparar.py hash trabajo/recuperado-{n}.txt\n" + correr("preparar.py", "hash", f"trabajo/recuperado-{n}.txt")
    for n in "456":
        contenido = (trabajo / f"recuperado-{n}.txt").read_text(encoding="ascii")
        texto += f"\n$ cat trabajo/recuperado-{n}.txt\n" + contenido + ("" if contenido.endswith("\n") else "\n")
    return texto


def local():
    sin_en = lambda b: b.replace("preparar.py en", "preparar.py")
    for archivo in ("practica", "solucion-practica"):
        comprobar(f"{archivo}: los comandos no son los mismos en inglés", bloques(f"{archivo}.md", "sh") == [sin_en(b) for b in bloques(f"{archivo}.en.md", "sh")])
    comprobar("armar.py ya no da el hash publicado", hashlib.sha256(armar.armar()).hexdigest() == (copia / "disquete.sha256").read_text().split()[0])
    relojeria("practica.md")
    relojeria("practica.en.md")
    ejemplo = armar.entrada("PLANILLA.TXT", 20, 1200, (2027, 2, 1, 9), (2027, 3, 15, 18, 20), (2027, 3, 15), True)
    for archivo in ("lectura-1.md", "lectura-1.en.md"):
        # Las fechas de ese ejemplo no se explican: se mira lo que la lectura sí lee.
        bytes_ = bytes.fromhex("".join(r[10:49].replace(" ", "") for r in bloques(archivo, "text")[0].splitlines()))
        comprobar(archivo, bytes_[:12] == ejemplo[:12] and bytes_[26:] == ejemplo[26:])

    for idioma, sufijo in ((["en"], ".en"), ([], "")):
        solucion = f"solucion-practica{sufijo}.md"
        empezar(*idioma)
        correr("preparar.py", codigo=1, dice="trabajo/")
        correr("revisar.py", codigo=1)
        for orden in ordenes("python3 leer.py icat"):
            bash(orden)
        # Lo que muestra la solución es lo que sale, y los archivos de solucion/ son los de la clase.
        textos = bloques(solucion, "text")
        tablas = bloques(solucion, "csv")
        for nombre, publicado in (("archivos", tablas[0]), ("bitacora", tablas[1]), ("informe", next(b for b in textos if b.startswith("archivo_4:")))):
            extension = "txt" if nombre == "informe" else "csv"
            comprobar(f"{solucion}: {nombre}", publicado == (copia / f"solucion/{nombre}{sufijo}.{extension}").read_text(encoding="utf-8"))
            escribir(f"{nombre}.{extension}", publicado)
        for bloque in textos:
            if bloque.startswith("$ "):
                orden, esperado = bloque.split("\n", 1)
                comprobar(f"{solucion}: {orden}\n{bash(orden[2:])}", bash(orden[2:]) == esperado)
        salida = correr("revisar.py", no_dice=["FALLA", "FAIL", "mirá   ", "look   "])
        comprobar("español en los mensajes en inglés", not idioma or not re.search(r"[áéíóúñ¿]|renglón|entrada ", salida))
        correr("revisar.py", dice=entrega_distinta(idioma[0] if idioma else "es"), no_dice=["FALLA", "FAIL"])

    comprobar("ejemplo/salidas.txt no es lo que da leer.py", (copia / "ejemplo/salidas.txt").read_text(encoding="utf-8") == recorrido())
    shutil.copyfile(copia / "solucion/informe.txt", trabajo / "informe.txt")
    shutil.copyfile(copia / "solucion/bitacora.csv", trabajo / "bitacora.csv")
    probar_formas()
    probar_recuperados()
    probar_informe()
    bash("bash check.sh")

    # En el lugar que GRILLA.TXT no llenó no quedó nada del convenio.
    comprobar("la solución dice que ahí hay ceros", all("xxd -s 24922 -l 166 trabajo/copia.img" in (clase / f"solucion-practica{s}.md").read_text(encoding="utf-8") for s in ("", ".en")))
    comprobar("el resto del cluster 17 no son ceros", (trabajo / "copia.img").read_bytes()[24922:24922 + 166] == bytes(166) and (24922 + 166) % 512 == 0)

    # leer.py muestra los bytes igual que xxd, si está.
    if shutil.which("xxd"):
        for orden in ordenes("xxd "):
            comprobar(orden, bash(orden) == bash(ordenes("python3 leer.py xxd")[0]))
        comprobar("xxd, con un renglón corto", bash("xxd -s 9730 -l 21 trabajo/copia.img") == bash("python3 leer.py xxd trabajo/copia.img 9730 21"))
    else:
        print("Sin xxd en esta máquina: no se comparó con leer.py.")

    # Lo que no se puede leer se dice sin el detalle del programa, y un cambio en la imagen se nota.
    for args in (("icat", "trabajo/copia.img", "8"), ("icat", "trabajo/copia.img", "2"), ("istat", "leer.py", "3"), ("fls", "no-existe.img")):
        correr("leer.py", *args, codigo=1, dice="No pude leer")
    with (trabajo / "copia.img").open("r+b") as archivo:
        archivo.seek(5000)
        archivo.write(b"x")
    correr("revisar.py", "imagen", codigo=1, dice="copia.img cambió")
    (trabajo / "original.img").chmod(0o644)
    (trabajo / "original.img").write_bytes(b"otra cosa")
    correr("revisar.py", "entradas", codigo=1, dice="falta o cambió")
    shutil.rmtree(trabajo)


def sleuthkit():
    """Las órdenes publicadas, con Sleuth Kit y xxd de verdad. Imprime todo antes de comparar, para que quede en el registro."""
    empezar()
    relojeria("practica.md")
    print(bash(". /etc/os-release; echo $PRETTY_NAME; dpkg-query -W -f '${Package} ${Version}\\n' sleuthkit xxd python3; fls -V; istat -V; icat -V"))
    antes, distintas = sha(trabajo / "copia.img"), []

    def comparar(orden, propia):
        r = [subprocess.run(["bash", "-c", o], capture_output=True, cwd=copia, env=entorno) for o in (orden, propia)]
        print(f"$ {orden}\n{r[0].stdout.decode('utf-8', 'replace')}{r[0].stderr.decode('utf-8', 'replace')}", flush=True)
        if r[0].returncode or r[1].returncode or not r[0].stdout or r[0].stdout != r[1].stdout:
            distintas.append(orden)
            print(f"leer.py da otra cosa:\n{r[1].stdout.decode('utf-8', 'replace')}{r[1].stderr.decode('utf-8', 'replace')}", flush=True)

    sin_archivo = lambda orden: orden.split(" > ")[0]
    for programa in ("xxd ", "fls ", "istat ", "icat "):
        suyas, propias = ordenes(programa), ordenes(f"python3 leer.py {programa}")
        comprobar(f"{programa}: hay {len(suyas)} órdenes y {len(propias)} con leer.py", len(suyas) == len(propias))
        for una, otra in zip(suyas, propias):
            comparar(sin_archivo(una), sin_archivo(otra))
    for imagen in ("trabajo/copia.img", "relojeria.img"):
        comparar(f"fls {imagen}", f"python3 leer.py fls {imagen}")
        for n in "34567":
            comparar(f"istat -z UTC {imagen} {n}", f"python3 leer.py istat {imagen} {n}")
            comparar(f"icat {imagen} {n}", f"python3 leer.py icat {imagen} {n}")
    comprobar("Sleuth Kit cambió la imagen", sha(trabajo / "copia.img") == antes)
    comprobar(f"leer.py no da lo mismo en: {', '.join(distintas)}", not distintas)
    shutil.rmtree(trabajo)


if modo == "local":
    local()
elif modo == "sleuthkit":
    sleuthkit()
elif modo == "salidas":
    empezar()
    (copia / "ejemplo").mkdir(exist_ok=True)
    (copia / "ejemplo/salidas.txt").write_text(recorrido(), encoding="utf-8")
    shutil.rmtree(trabajo)
else:
    sys.exit(__doc__)
print(f"{hechas} comprobaciones: bien")
