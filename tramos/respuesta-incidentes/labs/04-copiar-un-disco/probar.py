#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py local COPIA CLASE     sin ser root: los montajes se imitan con e2fsck
    python3 probar.py montar COPIA CLASE    como root en un Debian 13 descartable: corre los comandos publicados (solo en el CI)
"""
import gzip
import hashlib
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

modo, copia, clase = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
trabajo = copia / "trabajo"
entorno = {**os.environ, "LC_ALL": "C.UTF-8", "PATH": os.environ.get("PATH", "") + ":/usr/sbin:/sbin"}
hechas = 0


def correr(*args, codigo=0, dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, env=entorno)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in [dice] if isinstance(dice, str) else dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    hechas += 1
    return salida


def bash(texto, falla=False):
    r = subprocess.run(["bash", "-c", texto], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", cwd=copia, env=entorno)
    assert falla or r.returncode == 0, f"{texto}\nsalió con {r.returncode}\n{r.stdout}"
    return r.stdout


def sha(nombre):
    return hashlib.sha256((trabajo / nombre).read_bytes()).hexdigest()


def comprobar(que, cierto):
    global hechas
    assert cierto, que
    hechas += 1


def limpiar():
    shutil.rmtree(trabajo, ignore_errors=True)


def ficha(**cambios):
    datos = {"original": "original.img", "copia": "copia.img", "programa": "dd (coreutils) 9.7", "hora_inicio": "2027-03-02T13:05:00Z", "hora_fin": "2027-03-02T13:06:10Z",
             "hash_original_antes": sha("original.img"), "hash_copia": sha("copia.img"), "hash_original_despues": sha("original.img"), "quien": "Iván Sosa", **cambios}
    (trabajo / "ficha.txt").write_text("".join(f"{k}: {v}\n" for k, v in datos.items()), encoding="utf-8")


def montajes(predigo="sí sí no no", cambio="   ", sep=",", nombre="{}"):
    """«cambio» y «predigo» van en el orden escribir, ro, noload, directo."""
    cambio = cambio.split(" ") if cambio.strip() else [""] * 4
    filas = zip("escribir ro noload directo".split(), predigo.split(), cambio)
    (trabajo / "montajes.csv").write_text(sep.join(["copia", "predigo_cambio", "motivo", "cambio"]) + "\n"
                                          + "".join(f'{nombre.format(c)}{sep}{p}{sep}"porque ext4, con el dispositivo así, escribe o no"{sep}{q}\n' for c, p, q in filas), encoding="utf-8")


def diferencias(lugares, **cambios):
    datos = {"bytes_distintos": len(lugares), "primera_posicion": lugares[0], "ultima_posicion": lugares[-1],
             "se_puede_afirmar": "que no es una copia fiel", "no_se_puede_afirmar": "quién la cambió", **cambios}
    (trabajo / "diferencias.txt").write_text("".join(f"{k}: {v}\n" for k, v in datos.items()), encoding="utf-8")


def lugares_de_cmp():
    return [int(r.split()[0]) for r in bash("cmp -l trabajo/copia.img trabajo/otra.img", falla=True).splitlines()]


def bloques(archivo, lenguaje):
    """Los bloques de código de un Markdown, sin la sangría de la lista."""
    texto = (clase / archivo).read_text(encoding="utf-8")
    return [re.sub(rf"^{m[1]}", "", m[2], flags=re.M) for m in re.finditer(rf"^( *)```{lenguaje}\n(.*?)^\1```$", texto, re.M | re.S)]


def bloque(contiene):
    hallados = [b for b in bloques("practica.md", "sh") if contiene in b]
    assert len(hallados) == 1, f"«{contiene}» está en {len(hallados)} bloques"
    return hallados[0]


def rechazos_de_ficha():
    h, mal = sha("original.img"), "0" * 64
    # Entregas válidas.
    for bueno in ({}, {"original": "trabajo/original.img", "copia": "trabajo/copia.img"}, {"hash_copia": f"{h.upper()}  trabajo/copia.img"},
                  {"hora_inicio": "2027-03-02 13:05 UTC", "hora_fin": "2027-03-02T13:05:00+00:00"}, {"hora_inicio": "2027-03-02T10:05:00-03:00"},
                  {"hora_fin": "2027-03-02T13:05:00Z"}, {"programa": "dd (uutils coreutils) 0.10.0", "quien": "corrida de ejemplo"}):
        ficha(**bueno)
        correr("revisar.py", "ficha")
    for campo in ("original", "copia", "programa", "hora_inicio", "hora_fin", "hash_original_antes", "hash_copia", "hash_original_despues", "quien"):
        ficha(**{campo: ""})
        correr("revisar.py", "ficha", codigo=1, dice=f"falta «{campo}»")
    for malo, dice in (({"hash_copia": mal}, "«hash_copia» no es"), ({"hash_original_antes": h[:12]}, "enteros"), ({"hash_original_despues": h + "a"}, "enteros"),
                       ({"hash_copia": f"{h} {mal}"}, "«hash_copia» no es"), ({"programa": "dd"}, "falta la versión"), ({"hora_inicio": "2027-03-02T13:05:00"}, "va en UTC"),
                       ({"hora_inicio": "a la tarde"}, "va en UTC"), ({"hora_inicio": "2027-03-02T14:05:00Z"}, "antes de empezar"),
                       ({"original": "copia.img"}, "original.img"), ({"copia": "original.img"}, "copia.img")):
        ficha(**malo)
        correr("revisar.py", "ficha", codigo=1, dice=dice)
    ficha()


def rechazos_de_diferencias(lugares):
    puntos = f"{lugares[0]:,}".replace(",", ".")
    for bueno in ({}, {"primera_posicion": puntos}, {"primera_posicion": f"byte {lugares[0]}"}, {"bytes_distintos": f"{len(lugares)} bytes"}):
        diferencias(lugares, **bueno)
        correr("revisar.py", "diferencias", dice="lo comparás vos")
    for malo, dice in (({"bytes_distintos": len(lugares) + 1}, "«bytes_distintos» no coincide"), ({"bytes_distintos": "pocos"}, "va un número"),
                       ({"primera_posicion": lugares[0] - 1}, "contada desde 0"), ({"ultima_posicion": lugares[0]}, "«ultima_posicion» no coincide"),
                       ({"se_puede_afirmar": ""}, "falta «se_puede_afirmar»"), ({"no_se_puede_afirmar": ""}, "falta «no_se_puede_afirmar»")):
        diferencias(lugares, **malo)
        correr("revisar.py", "diferencias", codigo=1, dice=dice)
    diferencias(lugares)


def crear_y_copiar(*idioma):
    limpiar()
    correr("disco.py", "crear", *idioma)
    bash(bloque("dd if=trabajo/original.img"))


def imitar(*completas):
    """Hace las cuatro copias y completa el journal de algunas, como tiene que hacerlo mount."""
    for nombre in ("escribir", "ro", "noload", "directo"):
        shutil.copyfile(trabajo / "copia.img", trabajo / f"{nombre}.img")
        if nombre in completas:
            bash(f"e2fsck -y -E journal_only trabajo/{nombre}.img", falla=True)


def local():
    # Los dos idiomas publican los mismos comandos y las mismas salidas.
    for es, en in (("practica.md", "practica.en.md"), ("solucion-practica.md", "solucion-practica.en.md")):
        cambia = lambda b: re.sub(r"disco\.py (crear|ejemplo) en\b", r"disco.py \1", b)
        comprobar(f"{en}: los comandos no son los de {es}", bloques(es, "sh") == [cambia(b) for b in bloques(en, "sh")])

    # Las salidas que muestra la solución están en ejemplo/.
    guardado = "\n".join(p.read_text(encoding="utf-8") for p in sorted((copia / "ejemplo").glob("*.txt")))
    vistas = 0
    for archivo in ("solucion-practica.md", "solucion-practica.en.md"):
        for b in bloques(archivo, "text"):
            if b.startswith(("$ ", "posición", "write access")):
                comprobar(f"{archivo}: esta salida no está en ejemplo/\n{b}", all(r.strip() in guardado for r in b.splitlines()))
                vistas += 1
    comprobar("la solución ya no muestra salidas de ejemplo/", vistas >= 10)

    # El disco: distinto cada vez, con lo que dice el README, y sin tocar el original.
    huellas = set()
    for _ in range(3):
        crear_y_copiar()
        huellas.add(sha("original.img"))
        contenido = (trabajo / "original.img").read_bytes()
        for marca, veces in ((b"TOTORAL-GRILLA", 7), (b"TOTORAL-EQUIPO", 1), (b"TOTORAL-BORRADA", 1), (b"TOTORAL-PENDIENTE", 1)):
            comprobar(marca, contenido.count(marca) == veces)
        comprobar("tamaño", len(contenido) == 16 * 1024 * 1024)
        lista = bash("debugfs -R 'ls -p /programacion' trabajo/copia.img 2>/dev/null")
        comprobar("lo pendiente ya se ve", "domingo.txt" in lista and "ultimo-cambio" not in lista)
        shutil.copyfile(trabajo / "copia.img", trabajo / "completa.img")
        bash("e2fsck -y -E journal_only trabajo/completa.img")
        comprobar("completar no cambió la copia", sha("completa.img") != sha("copia.img"))
        comprobar("lo pendiente no aparece", "ultimo-cambio.txt" in bash("debugfs -R 'ls -p /programacion' trabajo/completa.img 2>/dev/null"))
        bash("e2fsck -fn trabajo/completa.img")  # sin errores: sale con 0
    comprobar("los discos salen iguales", len(huellas) == 3)
    comprobar("dd al revés pisó el original", "ermission denied" in bash("dd if=trabajo/copia.img of=trabajo/original.img bs=1M", falla=True) or os.geteuid() == 0)
    correr("disco.py", "crear", codigo=1, dice="Ya existe trabajo/")

    # Una entrega entera, con sus variantes y sus errores.
    rechazos_de_ficha()
    correr("revisar.py", "montajes", codigo=1, dice="Primero las predicciones")
    correr("revisar.py", "predicciones", codigo=1, dice=["escribir: en «predigo_cambio» va sí o no", "directo: falta «motivo»"])
    montajes()
    correr("revisar.py", "predicciones", dice="quedó una copia")
    correr("revisar.py", "montajes", codigo=1, dice="No encuentro trabajo/escribir.img")
    imitar("escribir", "ro")
    correr("revisar.py", "montajes", codigo=1, dice="completá «cambio»")
    for variante in ({}, {"sep": ";"}, {"nombre": "{}.img"}, {"nombre": "trabajo/{}.img"}):
        montajes(cambio="Sí si No n", **variante)
        comprobar("aciertos", correr("revisar.py", "montajes").count("Lo habías predicho") == 4)
    montajes(cambio="sí no no no")
    correr("revisar.py", "montajes", codigo=1, dice="ro: pusiste «no» y el hash dice que cambia")
    imitar("escribir")  # ro sin montar
    montajes(cambio="sí no no no")
    correr("revisar.py", "montajes", codigo=1, dice="ro: su journal sigue pendiente")
    imitar("escribir", "ro", "noload")  # un montaje con el dispositivo equivocado: se avisa y se acepta lo que se vio
    montajes(cambio="sí sí sí no")
    correr("revisar.py", "montajes", dice="noload: cambió, y no tenía que cambiar")
    imitar("escribir", "ro")
    (trabajo / "montajes-antes-de-mirar.csv").unlink()
    montajes(predigo="sí no sí no")
    correr("revisar.py", "predicciones")
    montajes(predigo="sí sí no no", cambio="sí sí no no")
    comprobar("una predicción errada no es una falla", correr("revisar.py", "montajes").count("Habías predicho lo contrario") == 2)

    correr("revisar.py", "diferencias", codigo=1, dice="disco.py otra")
    correr("disco.py", "otra")
    correr("disco.py", "otra", codigo=1, dice="Ya existe")
    lugares = lugares_de_cmp()
    comprobar("cantidad de bytes", 3 <= len(lugares) <= 9)
    rechazos_de_diferencias(lugares)
    correr("disco.py", "donde", str(lugares[0]), dice=["/programacion/domingo.txt", "«20:00 Tangos del domingo»", "«21:00 Tangos del domingo»"])
    correr("disco.py", "donde", str(lugares[-1]), dice="el bloque está libre")
    correr("disco.py", "donde", "1100", dice="el propio sistema de archivos")
    correr("disco.py", "donde", "nada", codigo=1, dice="es un número")
    comprobar("hash", correr("disco.py", "hash", "trabajo/copia.img").split()[0] == sha("copia.img"))
    correr("revisar.py")

    # Montar copia.img, o cambiar el original, se nota.
    bash("e2fsck -y -E journal_only trabajo/copia.img", falla=True)
    correr("revisar.py", "ficha", codigo=1, dice="copia.img no es igual al original")
    (trabajo / "original.img").chmod(0o644)
    with (trabajo / "original.img").open("r+b") as archivo:
        archivo.seek(9000)
        archivo.write(b"x")
    correr("revisar.py", "predicciones", codigo=1, dice="el original cambió")

    # En inglés.
    crear_y_copiar("en")
    ficha()
    correr("revisar.py", "ficha", dice="copia.img is equal to the original")
    montajes(predigo="yes no no no")
    correr("revisar.py", "predicciones", dice="a copy was kept")
    imitar("escribir", "ro")
    montajes(predigo="yes no no no", cambio="yes yes no no")
    correr("revisar.py", "montajes", dice="You had predicted the opposite")
    correr("disco.py", "otra")
    diferencias(lugares_de_cmp())
    correr("disco.py", "donde", str(lugares_de_cmp()[-1]), dice="the block is free")
    comprobar("español en los mensajes en inglés", not re.search(r"[áéíóúñ¿]|coincide\b", correr("revisar.py")))

    # Con las salidas guardadas, y con la solución publicada tal cual.
    for idioma, archivo in (([], "solucion-practica.md"), (["en"], "solucion-practica.en.md")):
        limpiar()
        correr("disco.py", "ejemplo", *idioma)
        original = gzip.decompress((copia / "ejemplo/original.img.gz").read_bytes())
        comprobar("ejemplo/copia.txt", hashlib.sha256(original).hexdigest() == sha("original.img") == sha("copia.img"))
        comprobar("los hashes de copia.txt", (copia / "ejemplo/copia.txt").read_text().count(sha("copia.img")) == 3)
        comprobar("el hash de otra.img", sha("otra.img") in (copia / "ejemplo/diferencias.txt").read_text())
        publicado = bloques(archivo, "text")
        (trabajo / "ficha.txt").write_text(next(b for b in publicado if b.startswith("original:")), encoding="utf-8")
        salida = correr("revisar.py", "ficha")
        comprobar(f"{archivo}: la salida de revisar.py ficha no es la publicada\n{salida}", any(b.strip() == salida for b in publicado))
        montajes(predigo="sí no no no", cambio="sí sí no no")
        correr("revisar.py", "predicciones")
        montajes(cambio="sí sí no sí")
        correr("revisar.py", "montajes", codigo=1, dice="ejemplo/montajes.")
        montajes(cambio="sí sí no no")
        (trabajo / "diferencias.txt").write_text(next(b for b in publicado if b.startswith("bytes_distintos:")), encoding="utf-8")
        correr("revisar.py")
    limpiar()


def practica_montada(orden):
    """La práctica con un disco: los bloques publicados, uno por uno. Devuelve la salida de los que montan."""
    # Acá sudo no hace falta: se lo reemplaza por nada.
    sudo = 'sudo() { "$@"; }\n'
    limpiar()
    correr("disco.py", orden)
    (trabajo / "ejemplo.txt").unlink(missing_ok=True)  # acá sí se monta: revisar.py tiene que mirar los hashes
    antes, montadas = sha("original.img"), [f"$ sha256sum trabajo/copia.img\n{sha('original.img')}  trabajo/copia.img\n"]
    for contiene, cambia, aparece in (("dd if=trabajo/original.img", None, None), ("mkdir trabajo/montaje", None, None), ("trabajo/escribir.img", True, True), ("trabajo/ro.img", True, True),
                                      ("cp trabajo/copia.img trabajo/noload.img", False, False), ("trabajo/directo.img", False, False), ("mkdir trabajo/archivos", None, False)):
        texto = bloque(contiene)
        salida = bash(sudo + "".join(f"echo {shlex.quote('$ ' + r)}\n{r}\n" for r in texto.splitlines()), falla="directo" in contiene)
        print(f"=== {contiene}\n{salida}", flush=True)
        if aparece is not None:
            comprobar(f"{contiene}: ultimo-cambio.txt", ("ultimo-cambio.txt" in salida) == aparece)
        if cambia is not None:
            nombre = re.search(r"\w+\.img$", contiene)[0]
            comprobar(f"{nombre}: el hash {'no cambió' if cambia else 'cambió'}", (sha(nombre) != antes) == cambia)
            montadas.append(salida)
        if "directo" in contiene:
            comprobar("directo.img montó", "read-only" in salida and not os.path.ismount(trabajo / "montaje"))
            comprobar("el mensaje del kernel", "write access unavailable, cannot proceed (try mounting with noload)" in salida)
    comprobar("copia.img cambió", sha("copia.img") == antes)
    print(bash(bloque("grep -a -o")))
    ficha()
    montajes()
    correr("revisar.py", "predicciones")
    montajes(cambio="sí sí no no")
    if orden == "crear":
        correr("disco.py", "otra")
    diferencias(lugares_de_cmp())
    print(correr("revisar.py"))
    comprobar("el original cambió", sha("original.img") == antes)

    # El caso de la segunda lectura: apagada en orden, sin nada pendiente, ro no cambia la imagen aunque el dispositivo deje escribir.
    bash("cp trabajo/copia.img trabajo/enorden.img; e2fsck -y -E journal_only trabajo/enorden.img")
    limpia = sha("enorden.img")
    bash('disp=$(losetup --find --show trabajo/enorden.img) && mount -o ro "$disp" trabajo/montaje && umount trabajo/montaje; r=$?; losetup --detach "$disp"; exit $r')
    comprobar("sin nada pendiente, ro cambió la imagen: hay que corregir la lectura 2 y final-4", sha("enorden.img") == limpia)
    # Y con cambios pendientes, noload pide ro.
    bash('disp=$(losetup --find --show trabajo/directo.img); mount -o rw,noload "$disp" trabajo/montaje; r=$?; losetup --detach "$disp"; [ $r -ne 0 ]')
    comprobar("rw,noload cambió la copia", sha("directo.img") == antes)
    return "\n".join(montadas)


def montar():
    """La práctica con un disco nuevo y con el del ejemplo. La salida del segundo es la que se guarda en ejemplo/montajes.txt."""
    assert os.geteuid() == 0, "Esto se corre como root, en un contenedor descartable."
    versiones = bash("grep PRETTY_NAME /etc/os-release; echo \"kernel $(uname -r)\"; dpkg-query -W -f '${Package} ${Version}\\n' coreutils diffutils e2fsprogs mount")
    try:
        practica_montada("crear")
        salida = practica_montada("ejemplo")
        print(f"##### PARA ejemplo/montajes.txt: EMPIEZA\n{versiones}\n{salida}##### PARA ejemplo/montajes.txt: TERMINA", flush=True)
    finally:
        bash("umount trabajo/montaje; for d in $(losetup --list --noheadings --output NAME,BACK-FILE | grep /copia/lab/ | cut -d ' ' -f 1); do losetup --detach $d; done", falla=True)


if modo == "local":
    local()
elif modo == "montar":
    montar()
else:
    sys.exit(__doc__)
print(f"{hechas} comprobaciones: bien")
