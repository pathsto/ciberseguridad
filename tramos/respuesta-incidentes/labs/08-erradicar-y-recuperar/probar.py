#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py COPIA CLASE
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo, reparado = copia / "trabajo", copia / "trabajo/reparado"
hechas = 0
FALLAS = ["FALLA", "FAIL", "mirá", "look  "]


def correr(*args, codigo=0, dice=(), no_dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in [dice] if isinstance(dice, str) else dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in no_dice:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    hechas += 1
    return salida


def poner(archivo, texto):
    ruta = trabajo / archivo
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8")


def leer(archivo):
    return (trabajo / archivo).read_text(encoding="utf-8")


def publicado(nombre, lengua="es"):
    base, tipo = nombre.split(".")
    return (copia / f"solucion/{base}{'.en' if lengua == 'en' else ''}.{tipo}").read_text(encoding="utf-8")


def poner_reparado(origen=None):
    shutil.rmtree(reparado, ignore_errors=True)
    shutil.copytree(origen or copia / "solucion/reparado", reparado)


def de_nuevo(lengua="es"):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("equipo.py", "preparar", *(["en"] if lengua == "en" else []))
    for nombre in ("cambios.csv", "copias.csv", "decisiones.csv", "bitacora.csv", "informe.txt"):
        poner(nombre, publicado(nombre, lengua))
    poner_reparado()


def cambiar(archivo, viejo, nuevo):
    texto = leer(archivo)
    assert viejo in texto, (archivo, viejo)
    poner(archivo, texto.replace(viejo, nuevo))


def hashes():
    return {c.name: hashlib.sha256(c.read_bytes()).hexdigest() for c in (trabajo / "copias").iterdir()}


# 1. La solución publicada, entera, y lo que muestra la clase, en los dos idiomas.
LLAVES, SUDO, RESPALDO = "root/.ssh/authorized_keys", "etc/sudoers.d/tienda", "usr/local/bin/respaldo.sh"
bloques = 0
for lengua, sufijo in (("en", ".en"), ("es", "")):
    de_nuevo(lengua)
    antes = hashes()
    salidas = [correr("base.py", "restaurar", "copia-14"), correr("revisar.py", dice=["no falta nada" if lengua == "es" else "nothing is missing"], no_dice=FALLAS)]
    salidas += [correr("base.py", "ver", f"copia-{d}") for d in (14, 15, 16, 17)]
    salidas += [correr("equipo.py", "regresos", "sospechoso"), publicado("bitacora.csv", lengua), "\n".join(publicado("informe.txt", lengua).splitlines()[4:])]
    # Con los siete cambios legítimos y sin tocar la entrada: ninguna de las cuatro, y se vuelve igual.
    poner("reparado/" + LLAVES, leer("referencia/" + LLAVES))
    salidas.append(correr("equipo.py", "regresos", "reparado", dice=["ABRE root" if lengua == "es" else "OPENS root"]))
    correr("revisar.py", "equipo", codigo=1, dice=["la clave por la que entraron: ABRE root" if lengua == "es" else "the key they got in with: OPENS root"])
    # El intento del error plantado.
    poner_reparado()
    shutil.copytree(reparado, trabajo / "otro")
    poner("otro/" + RESPALDO, leer("sospechoso/" + RESPALDO))
    salidas.append(correr("equipo.py", "regresos", "otro"))
    texto = leer("otro/" + RESPALDO)
    poner("otro/" + RESPALDO, "".join(r for r in texto.splitlines(True) if "authorized_keys" not in r))
    correr("equipo.py", "regresos", "otro", no_dice=["AGREGA", "ADDS"])
    poner("decisiones.csv", re.sub(r"(?m)^114,[^,]*,", "114,dudosa,", publicado("decisiones.csv", lengua)))
    salidas.append(correr("base.py", "restaurar", "copia-14"))
    correr("revisar.py", "base", codigo=1, dice=["114: "])
    if os.name == "posix":
        r = subprocess.run("find trabajo/sospechoso -type f -newermt 2027-08-01 | sort", shell=True, cwd=copia, capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"})
        salidas.append("$ find trabajo/sospechoso -type f -newermt 2027-08-01 | sort\n" + r.stdout)
        d = subprocess.run(["diff", "-rq", "trabajo/referencia", "trabajo/sospechoso"], cwd=copia, capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"})
        assert "respaldo.sh differ" in d.stdout and "respaldo.sh" not in r.stdout
        # La pregunta del paso 5: entre los archivos con un cambio de nadie, find deja afuera uno solo.
        ajenos = {f.split(",")[0].lstrip("/") for f in publicado("cambios.csv", lengua).splitlines() if re.search(",(nadie|nobody),", f)}
        assert {a for a in ajenos if a not in r.stdout} == {RESPALDO}, ajenos
    for archivo in ("practica", "solucion-practica", "error"):
        for bloque in re.findall(r"^```text\n(.*?)^```", (clase / f"{archivo}{sufijo}.md").read_text(encoding="utf-8"), re.M | re.S):
            assert any(bloque.rstrip() in s for s in salidas), f"{archivo}{sufijo}.md publica algo que el laboratorio no muestra:\n{bloque}"
            bloques += 1
    assert hashes() == antes, "una copia cambió"
assert bloques >= 16, bloques
print(f"solución: bien. {bloques} bloques de la clase, iguales a la salida")

# 2. Otras maneras válidas de reparar.
def partir_de_sospechoso():
    """Partir de lo que había y sacar, en lugar de partir de la referencia."""
    poner_reparado(trabajo / "sospechoso")
    shutil.rmtree(reparado / "usr/local/lib")
    (reparado / "etc/cron.d/sincronizar").unlink()
    for archivo, ajeno in ((LLAVES, "K9XD|W3PN"), ("home/lucia/.ssh/authorized_keys", "K9XD"), (SUDO, "NOPASSWD"), (RESPALDO, "authorized_keys")):
        poner("reparado/" + archivo, "".join(r for r in leer("reparado/" + archivo).splitlines(True) if not re.search(ajeno, r)))


de_nuevo()
partir_de_sospechoso()
correr("revisar.py", "equipo", no_dice=FALLAS)
REGLA = leer("reparado/" + SUDO)
LUCIA = "home/lucia/.ssh/authorized_keys"
for archivo, texto in ((SUDO, "# T-39\nlucia ALL=(root) /usr/bin/systemctl restart tienda\nlucia ALL=(root) /usr/bin/systemctl reload tienda\n"),
                       (SUDO, "lucia  ALL = (root)  /usr/bin/systemctl reload tienda,/usr/bin/systemctl restart tienda"), (SUDO, REGLA.replace("(root) ", "(root) PASSWD: ")), (SUDO, REGLA.replace("(root) ", "")),
                       (LUCIA, "\n".join(reversed(leer("reparado/" + LUCIA).splitlines()))), (LUCIA, leer("reparado/" + LUCIA).replace("lucia@escritorio", "Lucía, escritorio")),
                       ("etc/tienda.conf", leer("reparado/etc/tienda.conf").replace("lucia, omar", "lucia,omar")), ("etc/tienda.conf", leer("reparado/etc/tienda.conf").replace("= lucia, omar", "=omar, lucia")),
                       (LLAVES, "# saqué ssh-ed25519 EJEMPLO-CLAVE-W3PN, la de la entrada\n\n" + leer("reparado/" + LLAVES)), (RESPALDO, leer("reparado/" + RESPALDO).replace("set -eu", "# T-33\nset -eu") + "\n")):
    poner_reparado()
    poner("reparado/" + archivo, texto)
    correr("revisar.py", "equipo", no_dice=FALLAS)

# 3. Lo que no puede pasar: cada regreso, uno por uno, y cada cambio legítimo perdido.
for archivo, texto, dice in ((LLAVES, leer("referencia/" + LLAVES), "la clave por la que entraron"), (LUCIA, leer("sospechoso/" + LUCIA), "una clave que nadie explica: ABRE lucia (K9XD)"),
                             ("etc/cron.d/sincronizar", leer("sospechoso/etc/cron.d/sincronizar"), "una tarea que nadie explica"), (SUDO, leer("sospechoso/" + SUDO), "un permiso de sudo que nadie explica"),
                             (RESPALDO, leer("sospechoso/" + RESPALDO), "esta noche"), ("usr/local/lib/sincronizar.sh", "x\n", "queda un archivo que ningún trabajo explica"),
                             ("etc/cron.d/aviso-viejo", leer("referencia/etc/cron.d/aviso-viejo"), "un trabajo de la lista lo borró"), (LUCIA, leer("referencia/" + LUCIA), "/home/lucia/.ssh/authorized_keys: no es la referencia más"),
                             (SUDO, leer("referencia/" + SUDO), "/etc/sudoers.d/tienda: no es"), (SUDO, REGLA.replace("(root) ", "(root) NOPASSWD: "), "un permiso de sudo"), (RESPALDO, leer("referencia/" + RESPALDO), "respaldo.sh: no es"),
                             ("etc/tienda.conf", leer("referencia/etc/tienda.conf"), "tienda.conf: no es"), ("etc/tienda.conf", leer("sospechoso/etc/tienda.conf").replace("omar", "omar, otra"), "tienda.conf: no es"), ("etc/tienda.conf", leer("sospechoso/etc/tienda.conf").replace("lucia, ", ""), "tienda.conf: no es"), (LLAVES, "", "authorized_keys: no es"), (LLAVES, leer("sospechoso/" + LLAVES).replace("W3PN", "K9XD"), "ABRE root (K9XD)")):
    poner_reparado()
    poner("reparado/" + archivo, texto)
    correr("revisar.py", "equipo", codigo=1, dice=[dice])
poner_reparado()
(reparado / "usr/local/bin/reporte-semanal.sh").unlink()
correr("revisar.py", "equipo", codigo=1, dice=["reporte-semanal.sh: falta"])
shutil.rmtree(reparado)
correr("revisar.py", "equipo", codigo=1, dice=["No encuentro la carpeta trabajo/reparado"])
poner_reparado()

# 4. La tabla de cambios.
base = publicado("cambios.csv")
for bueno in (base.replace(",/", ","), re.sub(r"(?m)^/", "", base), re.sub(r"(?m)^/", "trabajo/sospechoso/", base), base.replace("nadie,", "Ninguno,"), base.replace("nadie,", "no figura,"), base.replace("T-", "t-"),
              base.replace("/usr/local/bin/reporte-semanal.sh,Archivo nuevo,T-34,El programa del reporte\n/etc/cron.d/reporte-semanal,", "/usr/local/bin/reporte-semanal.sh y /etc/cron.d/reporte-semanal,"),
              re.sub(r"(?m)^/etc/sudoers.d/tienda,.*\n", "", base) + "/etc/sudoers.d/tienda,Puede recargar; y todo sin contraseña,T-39 y nadie,El trabajo explica solo lo primero\n"):
    poner("cambios.csv", bueno)
    correr("revisar.py", "cambios", no_dice=FALLAS)
for malo, dice in ((re.sub(r"(?m)^.*sin contraseña.*\n", "", base), "/etc/sudoers.d/tienda: hay algo más"), (re.sub(r"(?m)^.*sincronizar.sh.*\n", "", base), "sincronizar.sh cambió y no está"), (base.replace("T-31", "nadie"), "Un trabajo de la lista sí lo explica"),
                   (base.replace("T-33", "T-35"), "T-35 no explica"), (base.replace("T-38,", ","), "va su código"), (base + "/etc/hostname,x,nadie,x\n", "no es un archivo que haya cambiado"), (base.replace("Se borró", ""), "falta que_cambio"),
                   (re.sub(r"(?m)^/usr/local/bin/respaldo.sh,Una.*\n", "", base), "respaldo.sh: hay algo más")):
    assert malo != base
    poner("cambios.csv", malo)
    correr("revisar.py", "cambios", codigo=1, dice=[dice])
poner("cambios.csv", base)

# 5. Las respuestas de la primera mitad.
inf = publicado("informe.txt")
def con(campo, texto):
    return re.sub(rf"(?m)^{campo}:.*$", lambda m: f"{campo}: {texto}", inf)


for campo, texto, dice in (("club", "Reinstalar: es más seguro", "reinstalar también vale"), ("club", "«Limpiar», porque se miró todo lo que podía cambiar", "están las cuatro"), ("radio", "Reinstalar porque limpiar no alcanza", "están las cuatro"),
                           ("entrada", "La clave de la notebook vieja de Iván", "están las cuatro"), ("no_se_miro", "la memoria", "están las cuatro"), ("no_se_miro", "/boot", "están las cuatro"), ("no_se_miro", "Los dueños de cada archivo", "están las cuatro")):
    poner("informe.txt", con(campo, texto))
    correr("revisar.py", "primera", dice=[dice], no_dice=["FALLA"])
for campo, texto, dice in (("radio", "limpiar, porque ya saqué todo", "volvé a mirar qué permisos"), ("radio", "no alcanza con limpiar", "empieza con una de estas dos"), ("radio", "reinstalar", "falta el motivo"), ("no_se_miro", "Nada, se miró todo el sistema", "tiene que nombrar al menos uno"),
                           ("no_se_miro", "", "tiene que nombrar al menos uno"), ("entrada", "K9XD", "tiene que nombrar la clave")):
    poner("informe.txt", con(campo, texto))
    correr("revisar.py", "primera", codigo=1, dice=[dice])
for texto in ("Ningún programa de /usr/bin se comparó, ni /boot", "Nada de lo que está en /usr/bin, /boot, /var y /tmp", "Nada en /usr/bin", "Nada, ni /usr/bin ni /boot", "Ninguna carpeta fuera de /etc y /home: ni /usr ni /boot", "Los binarios y la RAM"):
    poner("informe.txt", con("no_se_miro", texto))
    correr("revisar.py", "primera", dice=["están las cuatro"], no_dice=["FALLA"])
for texto in ("Nada", "nada.", "Nada se dejó de mirar en el sistema", "Ninguno: miré todo el sistema", "Ningún programa quedó sin mirar", "Nada del sistema quedó sin revisar", "No falta ningún lugar"):
    poner("informe.txt", con("no_se_miro", texto))
    correr("revisar.py", "primera", codigo=1, dice=["tiene que nombrar al menos uno"])
poner("informe.txt", inf)

# 6. Las copias.
base = publicado("copias.csv")
for bueno in (base.replace(",si,", ",Sí,").replace(",si\n", ",sí\n"), base.replace("No se sabe: no se puede abrir", "no se puede ver"), base.replace("Taza: 600. Ninguna operación lo explica", "el precio de las tazas"), re.sub(r'"Ninguno.*?"', "ninguno", base),
              base.replace("copia-14,", "copia-14.db,"), re.sub(r'"Taza: 600 y.*?"', "Remera a 1800", base)):
    assert bueno != base
    poner("copias.csv", bueno)
    correr("revisar.py", "copias", no_dice=FALLAS)
for malo, dice in ((base.replace("No se sabe: no se puede abrir", "ninguno"), "no se sabe si tenía"), (base.replace('la 110",no', 'la 110",si'), "copia-17: volvé a mirar «sirve»"), (base.replace("Taza: 600. Ninguna operación lo explica", "ninguno"), "copia-15: hay un dato"),
                   (base.replace("Taza: 600. Ninguna operación lo explica", "Cuaderno: 5500"), "copia-15: hay un dato"), (base.replace("copia-16,no,no contestó", "copia-16,no,ok"), "integrity_check no contestó"), (base.replace("explica,no", "explica,si"), "copia-15: volvé a mirar «sirve»")):
    assert malo != base
    poner("copias.csv", malo)
    correr("revisar.py", "copias", codigo=1, dice=[dice])
poner("copias.csv", base)

# 7. Las decisiones y la base.
base = publicado("decisiones.csv")
for bueno, dice in ((re.sub(r"(?m)^(10[123]),ya-esta", r"\1,no cargar", base), "Fijate si ya está"), (base.replace("110,no-cargar", "110,dudosa"), "¿Queda alguna duda?"), (base.replace("ya-esta", "ya está").replace(",cargar", ",Cargar").replace("no-cargar", "No se carga"), "La 107 quedó afuera")):
    poner("decisiones.csv", bueno)
    correr("base.py", "restaurar", "copia-14")
    correr("revisar.py", "base", dice=[dice], no_dice=["FALLA"])
for copia_, texto, dice in (("copia-15", base, ["producto 4: en nueva.db está 600", "venta 107: nadie pudo"]), ("copia-17", base, ["producto 1: en nueva.db está 1800", "producto 5: en nueva.db está 1200"]), ("copia-14", base.replace("107,dudosa", "107,cargar"), ["107: volvé a mirar", "venta 107: nadie pudo"]),
                            ("copia-14", base.replace("107,dudosa", "107,no-cargar"), ["107: volvé a mirar"]), ("copia-14", base.replace("110,no-cargar", "110,cargar"), ["producto 5: en nueva.db está 1200"]), ("copia-14", base.replace("111,cargar", "111,dudosa"), ["producto 7: en nueva.db está sin cargar"]),
                            ("copia-14", base.replace("108,cargar", "108,no-cargar"), ["venta 108: falta en"]), ("copia-14", base.replace("105,cargar", "105,quizás"), ["105: la decisión es"])):
    assert texto != base or copia_ != "copia-14"
    poner("decisiones.csv", texto)
    correr("base.py", "restaurar", copia_)
    correr("revisar.py", "base", codigo=1, dice=dice)
poner("decisiones.csv", base.replace("101,ya-esta", "101,cargar"))
correr("base.py", "restaurar", "copia-14", dice=["la 101 ya estaba en copia-14"])
poner("decisiones.csv", base)
correr("base.py", "restaurar", "copia-16", codigo=1, dice=["no abre"])
correr("base.py", "restaurar", "copia-13", codigo=1, dice=["no es una copia"])
correr("base.py", "restaurar", "nueva", codigo=1, dice=["desde una copia"])
(trabajo / "nueva.db").unlink()
correr("revisar.py", "base", codigo=1, dice=["Falta trabajo/nueva.db"])
correr("base.py", "restaurar", "trabajo/copias/copia-14.db")

# 8. El informe y la bitácora.
for campo, texto, codigo, dice in (("se_vigila_hasta", "2027-08-20 12:00Z", 0, "antes de que corra el reporte"), ("se_vigila_hasta", "El lunes 2027-08-23T11:30:00Z, con el reporte", 0, "no falta nada"), ("se_vigila_hasta", "una semana", 1, "lleva una fecha"), ("se_vigila_hasta", "2027-08-18T12:00Z", 1, "después de abrir"),
                                   ("dudosa", "hay una venta en duda", 1, "por su número"), ("dudosa", "107", 1, "qué falta"), ("para_abrir", "que ande", 1, "al menos tres"), ("vuelvo_atras_si", "", 1, "falta «vuelvo_atras_si:»"), ("para_abrir", "a;\nb;\nc", 0, "no falta nada")):
    poner("informe.txt", con(campo, texto))
    correr("revisar.py", codigo=codigo, dice=[dice])
poner("informe.txt", inf)
buena = publicado("bitacora.csv")
for otra in (buena.replace("marta,", "Marta Quiroga,"), buena.replace("accion", "Acción").replace("decision", "Decisión"), buena.replace(":00Z", "Z"), buena.replace("copia-14", "la copia 14"), buena.replace(",ivan,decision,Restaurar", ",ivan,accion,Restaurar"),
             buena + "6,2027-08-18T17:30:00Z,2027-08-18T17:31:00Z,ivan,hecho,La caja se cuenta el 19,,x,5\n7,2027-08-18T17:30:00Z,2027-08-18T17:31:00Z,ivan,pregunta,¿La 107 existió? La caja se cuenta el 19,,x,\n"):
    assert otra != buena
    poner("bitacora.csv", otra)
    correr("revisar.py", no_dice=FALLAS)
for mala, dice in ((buena.replace("marta,", "ivan,"), "falta una entrada decision de Marta"), (buena.replace("W3PN", "vieja"), "falta una entrada accion"), (buena.replace("copia-14", "la copia"), "la copia que elegiste"), (buena.replace("107", ""), "falta una entrada pregunta"),
                   (buena.replace("T13:00:00Z", " 13:00"), "las horas van así"), (buena.replace("T13:02:00Z", "T12:02:00Z"), "antes de que pasara")):
    assert mala != buena
    poner("bitacora.csv", mala)
    correr("revisar.py", codigo=1, dice=[dice])

# 9. Lo recién preparado no pasa, y nada se pisa.
correr("equipo.py", "preparar", codigo=1, dice=["Ya existe trabajo/"])
shutil.rmtree(trabajo)
correr("revisar.py", codigo=1, dice=["No encuentro cambios.csv"])
correr("equipo.py", "preparar")
correr("revisar.py", "cambios", codigo=1, dice=["cambió y no está en tu tabla"])
correr("revisar.py", "copias", codigo=1, dice=["va si o no"])
correr("equipo.py", "comparar", dice=["+++ sospechoso/usr/local/bin/respaldo.sh", "authorized_keys"])

# 10. En inglés, con otras palabras, y partiendo de lo que había.
de_nuevo("en")
partir_de_sospechoso()
poner("cambios.csv", publicado("cambios.csv", "en").replace(",nobody,", ",no one,"))
poner("copias.csv", "backup,opens,integrity,altered_data,usable\ncopia-14,Yes,ok,nothing,yes\ncopia-15,yes,OK,the mug (Taza) costs 600,no\ncopia-16,no,no answer,can't be seen,no\ncopia-17,yes,ok,Remera at 1800,No\n")
poner("decisiones.csv", publicado("decisiones.csv", "en").replace("do-not-load", "don't load").replace("already-there", "already there"))
poner("informe.txt", "entry: Iván's old laptop key, W3PN. Removed from root\nnot_looked_at: system programs and memory\nradio: Reinstalling, because they were root\nclub: Clean: both folders were compared\ndoubtful: Sale 107. The till has to be counted\n"
      "to_open: old key refused; prices match the list; Lucía can sell\ngo_back_if: a price changes with no operation: Iván isolates it\nwatch_until: 2027-08-24T12:00Z\n")
correr("base.py", "restaurar", "copia-14")
correr("revisar.py", no_dice=FALLAS)
ingles = leer("informe.txt")
for texto, codigo in (("None of the system programs, nor /boot", 0), ("The binaries and the RAM", 0), ("Nothing in /usr/bin", 0), ("Nothing, the whole system was looked at", 1), ("None", 1), ("None of the system was left out", 1)):
    poner("informe.txt", re.sub(r"(?m)^not_looked_at:.*$", f"not_looked_at: {texto}", ingles))
    correr("revisar.py", "primera", codigo=codigo, dice=["has to name at least one" if codigo else "all four are there"])
print(f"{hechas} corridas, como se esperaba")
