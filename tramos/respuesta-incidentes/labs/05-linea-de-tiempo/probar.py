#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py local COPIA CLASE         con Python y e2fsprogs
    python3 probar.py sleuthkit COPIA CLASE     en un Debian 13 con Sleuth Kit: corre las órdenes publicadas (solo en el CI)
"""
import contextlib
import csv
import hashlib
import io
import os
import re
import runpy
import shutil
import subprocess
import sys
from pathlib import Path

modo, copia, clase = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
trabajo = copia / "trabajo"
entorno = {**os.environ, "LC_ALL": "C.UTF-8", "TZ": "America/Lima"}  # Otro huso: nada tiene que depender del de la máquina.
HISTORIAL, SOSPECHOSO, GRILLA = "/home/turno/.bash_history", "/home/turno/.cache/actualizar.sh", "/home/turno/programacion/miercoles.txt"
REGISTROS = {"auth.log": "/var/log/auth.log", "dpkg.log": "/var/log/dpkg.log", "cron.log": "/var/log/cron.log", "historial.txt": HISTORIAL,
             "cambios.txt": "/home/turno/notas/cambios.txt", "tareas.txt": "/var/spool/cron/crontabs/turno", "sospechoso.txt": SOSPECHOSO}
hechas = 0
sys.path.insert(0, str(copia))


def en_proceso(*args):
    """Corre revisar.py en este mismo Python: son más de cien veces, y arrancar otro cada vez es lo que más tarda."""
    salida, argv = io.StringIO(), sys.argv
    sys.argv, codigo = list(args), 0
    try:
        with contextlib.redirect_stdout(salida):
            runpy.run_path(str(copia / args[0]), run_name="__main__")
    except SystemExit as fin:
        codigo = fin.code or 0
        if isinstance(codigo, str):
            salida.write(codigo)
            codigo = 1
    finally:
        sys.argv = argv
    return codigo, salida.getvalue().rstrip()


def correr(*args, codigo=0, dice=(), no_dice=(), aparte=False):
    global hechas
    if args[0] == "revisar.py" and not aparte:
        dio, salida = en_proceso(*args)
    else:
        r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, env=entorno)
        dio, salida = r.returncode, (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert dio == codigo, f"{args}: salió con {dio} y no con {codigo}\n{salida}"
    for d in [dice] if isinstance(dice, str) else dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in [no_dice] if isinstance(no_dice, str) else no_dice:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    hechas += 1
    return salida


def bash(texto):
    r = subprocess.run(["bash", "-c", "set -e -o pipefail\n" + texto], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", cwd=copia, env=entorno)
    assert r.returncode in (0, 141), f"{texto}\nsalió con {r.returncode}\n{r.stdout}"
    return r.stdout


def comprobar(que, cierto):
    global hechas
    assert cierto, que
    hechas += 1


def bloques(archivo, lenguaje):
    """Los bloques de código de un Markdown, sin la sangría de la lista."""
    texto = (clase / archivo).read_text(encoding="utf-8")
    return [re.sub(rf"^{m[1]}", "", m[2], flags=re.M) for m in re.finditer(rf"^( *)```{lenguaje}\n(.*?)^\1```$", texto, re.M | re.S)]


def publicada(comienzo, archivo="practica.md"):
    """El único bloque de la práctica que empieza así."""
    hallados = [b for lenguaje in ("sh", "text") for b in bloques(archivo, lenguaje) if b.startswith(comienzo)]
    assert len(hallados) == 1, f"«{comienzo}» empieza {len(hallados)} bloques"
    return hallados[0].strip()


def sha(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def inodos():
    return {r[7].split(" -> ")[0]: r[6] for r in csv.reader((trabajo / "cronologia.csv").read_text(encoding="utf-8").splitlines())}


def empezar(*idioma):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("preparar.py", *idioma)
    shutil.copyfile(trabajo / "original.img", trabajo / "copia.img")


def escribir(nombre, texto):
    (trabajo / nombre).write_text(texto, encoding="utf-8")


def leer_filas(texto):
    return list(csv.DictReader(io.StringIO(texto)))


def linea(filas, sep=",", bom=""):
    salida = io.StringIO()
    escritor = csv.DictWriter(salida, list(filas[0]), delimiter=sep, lineterminator="\n")
    escritor.writeheader()
    escritor.writerows(filas)
    escribir("linea.csv", bom + salida.getvalue())


def preguntas(no=(5,), **cambios):
    bloque = lambda n: "".join(f"{c}: {v}\n" for c, v in {"se_puede": "no" if n in no else "sí", "respuesta": "una respuesta", "renglones": "1, 2",
                                                         "haria_falta": "otra fuente" if n in no else "", **(cambios if n == 1 else {})}.items())
    escribir("preguntas.txt", "\n".join(f"[{n}]\n# ¿?\n{bloque(n)}" for n in range(1, 6)))


def ficha(**cambios):
    datos = {"ruta": SOSPECHOSO, "inodo": inodos()[SOSPECHOSO], "sha256": sha(trabajo / "sospechoso.txt"), "guardado_en": "sospechoso.txt", "por_que": "nadie lo reconoce", "no_se_sabe": "qué hizo", **cambios}
    escribir("ficha.txt", "".join(f"{k}: {v}\n" for k, v in datos.items()))


def sacar_todo(plantilla):
    """Corre la orden publicada para sacar un archivo, con el inodo y el nombre de cada uno."""
    numeros = inodos()
    for nombre, ruta in REGISTROS.items():
        bash(plantilla.replace("INODO", numeros[ruta]).replace("auth.log", nombre))


def probar_linea(filas):
    con = lambda n, **cambios: [{**f, **cambios} if f["numero"] == str(n) else f for f in filas]

    def vale(tabla, *dice, **formato):
        linea(tabla, **formato)
        correr("revisar.py", "linea", dice=dice, no_dice="FALLA")

    def no_vale(tabla, dice):
        linea(tabla)
        correr("revisar.py", "linea", codigo=1, dice=dice)

    vale(filas)
    vale(filas, sep=";", bom="\ufeff")
    # La misma hora, escrita de otras maneras.
    for hora in ("2027-06-23 05:13:05 UTC", "2027-06-23 05:13:05Z", "2027-06-23T05:13:05+00:00", "2027-06-23T05:13Z", "2027-06-23T05:13:05.000Z"):
        vale(con(2, hora=hora))
    # La fuente y la cita, de otras maneras.
    for fuente in ("auth.log", "var/log/auth.log", "trabajo/auth.log", "`/var/log/auth.log`", "/var/log/auth.log, línea 6"):
        vale(con(2, fuente=fuente))
    for cita in ("2027-06-23T02:13:05-03:00 cabina sshd-session[1821]: Accepted password for turno from 203.0.113.45 port 40118 ssh2", "«Accepted password for turno from 203.0.113.45»",
                 "sshd-session[1821]: Accepted … port 40118", "Accepted password ... 203.0.113.45", "session opened for user turno"):
        vale(con(2, cita=cita))
    for fuente, cita in (("fechas", "actualizar.sh"), ("fecha de creación", SOSPECHOSO), ("dates", f"...b {SOSPECHOSO}"), ("mactime", SOSPECHOSO), ("trabajo/cronologia.csv", SOSPECHOSO),
                         ("fechas", f'2027-06-23T05:20:31Z,161,...b,r/rrwxr-xr-x,1000,1000,22,"{SOSPECHOSO}"'), (f"fechas de {SOSPECHOSO}", "...b")):
        vale(con(3, fuente=fuente, cita=cita))
    for hora in ("Sin hora", "sin hora: el historial no la guarda", "no time", "entre 2027-06-23T05:20:31Z y 2027-06-23T05:21:50Z", "between 2027-06-23 05:13:05Z and 2027-06-23 05:41:10Z"):
        vale(con(4, hora=hora))
    vale(con(4, cita='touch -d "2025-03-10 09:00" .cache/actualizar.sh'.replace('"', "”")))
    # Otras elecciones defendibles: las que nombra la solución y algunas más.
    crontabs = "/var/spool/cron/crontabs/turno"
    vale(con(1, hora="2027-06-23T05:12:47Z"))
    vale(con(6, fuente="fechas", cita=crontabs), "contenido, metadatos, creación")
    vale(con(6, hora="2027-06-23T05:24:02Z", fuente="fechas", cita="/var/spool/cron/crontabs/"))
    vale(con(8, fuente="fechas", cita=HISTORIAL))
    vale(con(10, hora="2027-06-23T11:05:00Z", fuente="/home/turno/notas/cambios.txt", cita="miercoles.txt decia 21:00")[:9]
         + [{**filas[9], "hora": "2027-06-23T11:05:52Z", "cita": "/home/turno/notas/cambios.txt"}])
    vale(con(8, hora="2027-06-23T05:41:10Z", fuente="fechas", cita=HISTORIAL)[:8] + [{**filas[8], "hora": "2027-06-23T09:40:41Z", "cita": "unpacked iconos-cabina:all 2.2-1"}, filas[9]])
    vale(filas[1:9] + [{**filas[9], "numero": "10"}, {**filas[7], "numero": "11", "hora": "2027-06-23T12:41:00Z", "cita": "System is powering down."}])
    vale(filas[1:8] + [{**filas[2], "numero": "20", "hora": "2027-06-23T09:40:05Z", "cita": "/usr/share/iconos-cabina/*"}, filas[8], filas[9]])
    vale(filas[1:8] + [{**filas[3], "numero": "21", "fuente": crontabs, "cita": "*/15 * * * * /home/turno/.cache/actualizar.sh"}, filas[8], filas[9]])
    vale(filas[1:8] + [{**filas[2], "numero": "22", "hora": "2027-06-23T09:00:02Z", "cita": "/home/turno/programacion/lunes.txt"}, filas[8], filas[9]], "acceso")
    # La fecha atrasada existe: se acepta y se pregunta.
    vale([{**filas[2], "numero": "30", "hora": "2025-03-10T12:00:00Z"}] + filas[1:], "es anterior a la creación del archivo")

    for cambios, dice in (((2, {"hora": "2027-06-23T02:13:05Z"}), "copiaste la hora local"), ((9, {"hora": "2027-06-23T06:40:05Z"}), "copiaste la hora local"),
                          ((2, {"hora": "2027-06-23T02:13:05-03:00"}), "en otro huso"), ((2, {"hora": "2027-06-23T05:13:05"}), "la hora es UTC"), ((2, {"hora": "a la madrugada"}), "va en UTC"),
                          ((2, {"hora": "2027-06-23T05:13:09Z"}), "no es la hora de ese renglón"), ((2, {"hora": "sin hora"}), "ese renglón de /var/log/auth.log tiene hora"),
                          ((2, {"cita": "Accepted publickey for turno"}), "no encontré esa cita"), ((2, {"cita": "turno"}), "muy corta"), ((2, {"fuente": "me lo contó Iván"}), "en «fuente» va"),
                          ((2, {"fuente": "auth.log y cron.log"}), "un solo archivo"), ((2, {"falta": ""}), "falta completar falta"), ((3, {"hora": "2027-06-23T05:20:32Z"}), "ninguna fecha de"),
                          ((3, {"cita": f"m.c. {SOSPECHOSO}"}), "las letras de"), ((3, {"hora": "sin hora"}), "sí tiene hora"), ((3, {"cita": "un archivo raro", "fuente": "fechas"}), "va la ruta"),
                          ((4, {"hora": "2027-06-23T05:21:50Z"}), "no dice la hora"), ((4, {"hora": "entre 2027-06-23T05:21:50Z y 2027-06-23T05:20:31Z"}), "va en UTC"),
                          ((4, {"hora": "entre 02:13 y 02:41"}), "va en UTC"), ((3, {"fuente": "/home/turno"}), "no es un archivo de texto")):
        no_vale(con(cambios[0], **cambios[1]), dice)
    no_vale(filas[:9], "hay 9 renglones completos")
    no_vale(filas + [{**filas[9], "numero": "11"}], "hay 11 renglones")
    no_vale([filas[1], filas[0], *filas[2:]], "es anterior al renglón 2")
    no_vale([{**f, "numero": "1"} for f in filas], "un número distinto")
    no_vale([*filas[:8], {**filas[7], "numero": "9"}, filas[9]], "ningún renglón usa /var/log/dpkg.log")
    no_vale([*filas[:2], {**filas[1], "numero": "3"}, *filas[3:]], "hay 2 renglones con fechas")
    escribir("linea.csv", "hora,hecho\n")
    correr("revisar.py", "linea", codigo=1, dice="El primer renglón de linea.csv")
    escribir("linea.csv", "numero,hora,hecho,fuente,cita,se_deduce,falta\n1,a,b,c,d,e,f,g\n")
    correr("revisar.py", "linea", codigo=1, dice="8 columnas")
    linea(filas)


def probar_ficha():
    real = sha(trabajo / "sospechoso.txt")
    for bueno in ({}, {"ruta": "actualizar.sh"}, {"sha256": f"{real.upper()}  trabajo/sospechoso.txt"}, {"inodo": "inodo 22"}, {"guardado_en": "trabajo/sospechoso.txt"}):
        ficha(**bueno)
        correr("revisar.py", "archivo", no_dice=["FALLA", "no es el archivo de la solución"])
    for campo in ("ruta", "inodo", "sha256", "guardado_en", "por_que", "no_se_sabe"):
        ficha(**{campo: ""})
        correr("revisar.py", "archivo", codigo=1, dice=f"falta «{campo}»")
    for malo, dice in (({"inodo": "23"}, "ese no es el inodo"), ({"sha256": "0" * 64}, "el hash no es"), ({"sha256": real[:12]}, "el hash no es"), ({"guardado_en": "otro.txt"}, "no encuentro"),
                       ({"guardado_en": "auth.log"}, "no es igual"), ({"ruta": "/home/turno/.cache"}, "un archivo de la imagen")):
        ficha(**malo)
        correr("revisar.py", "archivo", codigo=1, dice=dice)
    ficha(ruta=REGISTROS["tareas.txt"], inodo=inodos()[REGISTROS["tareas.txt"]], sha256=sha(trabajo / "tareas.txt"), guardado_en="tareas.txt")
    correr("revisar.py", "archivo", dice="no es el archivo de la solución")
    ficha()
    (trabajo / "sospechoso.txt").chmod(0o755)
    correr("revisar.py", "archivo", codigo=1, dice="se puede ejecutar")
    (trabajo / "sospechoso.txt").chmod(0o644)


def probar_preguntas():
    for bueno in ({}, {"renglones": "1 y 2"}, {"se_puede": "Sí, en parte"}, {"se_puede": "yes"}, {"haria_falta": "nada más"}):
        preguntas(**bueno)
        correr("revisar.py", "preguntas", no_dice="FALLA")
    preguntas(no=(1, 5), se_puede="no se puede")
    correr("revisar.py", "preguntas", dice="es una sola")
    preguntas(no=())
    correr("revisar.py", "preguntas", codigo=1, dice="una de las cinco no se puede")
    for malo, dice in (({"renglones": ""}, "falta completar renglones"), ({"renglones": "99"}, "números de tu linea.csv"), ({"se_puede": "quizás"}, "sí o no"), ({"respuesta": ""}, "falta completar respuesta")):
        preguntas(**malo)
        correr("revisar.py", "preguntas", codigo=1, dice=dice)
    preguntas()


def local():
    traducidas = [a for a in ("practica", "solucion-practica") if (clase / f"{a}.en.md").exists()]
    for archivo in traducidas:
        sin_en = lambda b: b.replace("preparar.py en", "preparar.py")
        comprobar(f"{archivo}: los comandos no son los mismos en inglés", bloques(f"{archivo}.md", "sh") == [sin_en(b) for b in bloques(f"{archivo}.en.md", "sh")])

    # Volver a armar la imagen da los mismos archivos, con las mismas fechas. Los números de inodo dependen de la versión de mke2fs.
    bash("python3 armar.py nueva.img && gzip -dc imagen/cabina.img.gz > publicada.img")
    comprobar("el hash publicado", sha(copia / "publicada.img") == (copia / "imagen/cabina.sha256").read_text().split()[0])
    sin_inodo = lambda nombre: sorted(re.sub(r"\|\d+\|(?=./)", "|", r) for r in correr("leer.py", "fls", nombre).splitlines() if "lost+found" not in r)
    comprobar("armar.py ya no arma la imagen publicada", sin_inodo("nueva.img") == sin_inodo("publicada.img"))
    print("El hash de la imagen armada acá", "es el publicado." if sha(copia / "nueva.img") == sha(copia / "publicada.img") else "es otro, con los mismos archivos y fechas.")
    print(bash("e2fsck -fn publicada.img 2>&1 || true"))

    for idioma, archivo in (([], "solucion-practica.md"), (["en"], "solucion-practica.en.md")):
        if not (clase / archivo).exists():
            continue
        empezar(*idioma)
        correr("preparar.py", codigo=1, dice="trabajo/")
        for comienzo in ("sha256sum trabajo/original.img", "python3 leer.py fls trabajo/copia.img", "python3 leer.py mactime"):
            bash(publicada(comienzo))
        sacar_todo(publicada("python3 leer.py icat"))
        # leer.py y debugfs leen lo mismo.
        for nombre, ruta in REGISTROS.items():
            directo = subprocess.run([shutil.which("debugfs", path="/usr/sbin:/sbin"), "-R", f"cat {ruta}", str(trabajo / "copia.img")], capture_output=True).stdout
            comprobar(ruta, directo and directo == (trabajo / nombre).read_bytes())

        # leer.py da la salida guardada de Sleuth Kit en Debian 13. Los dos avisos de mactime van a la terminal, no al archivo.
        ejemplo = re.sub(r"^Old package separator .*\n", "", (copia / "ejemplo/sleuthkit.txt").read_text(encoding="utf-8"), flags=re.M)
        guardada = dict(b.split("\n", 1) for b in ejemplo.split("\n$ ")[1:])
        for comienzo, nombre in (("fls -r -m", "fechas.txt"), ("mactime -d", "cronologia.csv"), *(("icat trabajo/copia.img", n) for n in REGISTROS)):
            orden = publicada(comienzo).replace("INODO", inodos()[REGISTROS[nombre]] if nombre in REGISTROS else "").replace("auth.log", nombre)
            comprobar(f"{nombre} no es el de ejemplo/sleuthkit.txt", guardada[orden].strip("\n") == (trabajo / nombre).read_text(encoding="utf-8").strip("\n"))

        # Lo que muestra la solución es lo que sale.
        salidas = bloques(archivo, "text")
        for comienzo in ("cut -c1-16", "grep actualizar.sh"):
            orden = publicada(comienzo)
            comprobar(f"{archivo}: la salida de «{orden}» no es la publicada\n{bash(orden)}", f"$ {orden}\n{bash(orden)}" in salidas)
        armado = (copia / "ejemplo/armar.txt").read_text(encoding="utf-8")
        comprobar(f"{archivo}: ejemplo/armar.txt", all(r in armado for r in next(b for b in salidas if "chica.img" in b).splitlines()))
        filas = leer_filas(bloques(archivo, "csv")[0])
        escribir("linea.csv", bloques(archivo, "csv")[0])
        escribir("ficha.txt", next(b for b in salidas if b.startswith("ruta:")))
        preguntas()
        correr("revisar.py", no_dice=["FALLA", "FAIL"], aparte=True)
        if idioma:
            comprobar("español en los mensajes en inglés", not re.search(r"[áéíóúñ¿]|renglón|hash del", correr("revisar.py")))
            continue

        probar_linea(filas)
        probar_ficha()
        probar_preguntas()
        bash("bash check.sh")

        # La demostración de los dos pasos, y sus fechas.
        antes = bash(publicada("mkdir trabajo/carpeta")).split("|")
        despues = bash(publicada("date -u -d")).splitlines()[-1].split("|")
        comprobar("touch y mke2fs -d", antes[7] == antes[8] == "1741608000" and min(int(antes[9]), int(antes[10])) > 1741608000)
        comprobar("debugfs", despues[7] == despues[8] == despues[9] == "1741608000" and int(despues[10]) > 1741608000)

        # Un cambio en la imagen se nota.
        with (trabajo / "copia.img").open("r+b") as archivo_copia:
            archivo_copia.seek(5000)
            archivo_copia.write(b"x")
        correr("revisar.py", "imagen", codigo=1, dice="copia.img cambió")
        (trabajo / "original.img").chmod(0o644)
        (trabajo / "original.img").write_bytes(b"otra cosa")
        correr("revisar.py", "linea", codigo=1, dice="falta o cambió")
    correr("leer.py", "icat", "publicada.img", "99999", codigo=1, dice="No pude leer")
    correr("leer.py", "fls", "leer.py", codigo=1, dice="No pude leer")
    shutil.rmtree(trabajo)


def sleuthkit():
    """Las órdenes publicadas, con Sleuth Kit de verdad. Imprime todo: de acá salen los ejemplos."""
    empezar()
    imagen = trabajo / "copia.img"
    print(bash(". /etc/os-release; echo $PRETTY_NAME; dpkg-query -W -f '${Package} ${Version}\\n' sleuthkit e2fsprogs perl python3; fls -V; mactime -V; icat -V"))
    antes = sha(imagen)

    def mostrar(orden, archivo=None):
        salida = bash(orden)
        print(f"$ {orden}\n{salida}" + ((trabajo / archivo).read_text(encoding="utf-8") if archivo else ""), flush=True)

    mostrar("sha256sum trabajo/copia.img")
    mostrar(publicada("fls -r -m"), "fechas.txt")
    distintas = []
    propias = correr("leer.py", "fls", "trabajo/copia.img")
    if propias != (trabajo / "fechas.txt").read_text(encoding="utf-8").rstrip():
        distintas.append("fls")
    mostrar(publicada("mactime -d"), "cronologia.csv")
    if correr("leer.py", "mactime", "trabajo/fechas.txt") != (trabajo / "cronologia.csv").read_text(encoding="utf-8").rstrip():
        distintas.append("mactime")
    for nombre, ruta in REGISTROS.items():
        orden = publicada("icat trabajo/copia.img").replace("INODO", inodos()[ruta]).replace("auth.log", nombre)
        mostrar(orden, nombre)
        propio = subprocess.run([sys.executable, "-B", "leer.py", "icat", "trabajo/copia.img", inodos()[ruta]], capture_output=True, cwd=copia).stdout
        if propio != (trabajo / nombre).read_bytes():
            distintas.append(f"icat {ruta}")
    for comienzo in ("cut -c1-16", "grep actualizar.sh"):
        mostrar(publicada(comienzo))
    mostrar("sha256sum trabajo/sospechoso.txt trabajo/copia.img trabajo/original.img")
    comprobar("Sleuth Kit cambió la imagen", sha(imagen) == antes)
    bash("python3 armar.py nueva.img")
    print("El hash de la imagen armada en Debian 13", "es el publicado." if sha(copia / "nueva.img") == antes else "es otro.")
    # Recién al final, para que las salidas queden en el registro aunque algo no coincida.
    comprobar(f"leer.py no da lo mismo que Sleuth Kit en: {', '.join(distintas)}", not distintas)
    shutil.rmtree(trabajo)


if modo == "local":
    local()
elif modo == "sleuthkit":
    sleuthkit()
else:
    sys.exit(__doc__)
print(f"{hechas} comprobaciones: bien")
