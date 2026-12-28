#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py COPIA CLASE
"""
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(copia))
from datos import FICHAS, NO_CIERRA, POSIBLES  # noqa: E402

trabajo = copia / "trabajo"
MALO = ["FALLA", "FAIL"]
hechas = 0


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


def publicado(nombre, lengua="es"):
    base, tipo = nombre.split(".")
    return (copia / f"solucion/{base}{'.en' if lengua == 'en' else ''}.{tipo}").read_text(encoding="utf-8")


def poner(nombre, texto):
    (trabajo / nombre).write_text(texto, encoding="utf-8")


def sin_nota(texto):
    return "\n".join(r.rsplit(",", 1)[0] for r in texto.splitlines()) + "\n"


def de_nuevo(lengua="es"):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("fechas.py", "preparar", *(["en"] if lengua == "en" else []))
    for nombre in ("observado.csv", "fichas.csv", "bitacora.csv"):
        poner(nombre, publicado(nombre, lengua))
    poner("prediccion.csv", sin_nota(publicado("observado.csv", lengua)))
    # La tabla de la solución, que es la de Linux con ext4: así el verificador se prueba igual en cualquier sistema.
    poner("repeticion.csv", sin_nota(publicado("observado.csv")))


def cambiado(orden, nombre, viejo, nuevo, codigo=1, dice=(), no_dice=()):
    """Cambia algo de la solución, mira qué contesta el verificador y lo deja como estaba."""
    antes = (trabajo / nombre).read_text(encoding="utf-8")
    assert viejo in antes, (nombre, viejo)
    poner(nombre, antes.replace(viejo, nuevo, 1))
    correr("revisar.py", orden, codigo=codigo, dice=dice, no_dice=no_dice or (MALO if codigo == 0 else ()))
    poner(nombre, antes)


# 1. Las diez pruebas de verdad, en el sistema de archivos de esta máquina.
correr("fechas.py", "repetir", codigo=1, dice="fechas.py preparar")
de_nuevo()
salida = correr("fechas.py", "repetir")
print(salida)
encabezado = salida.splitlines()[0]
de_fabrica = sys.platform == "linux" and " ext4 " in encabezado and "relatime" in encabezado
if de_fabrica:
    dio, publicada = (trabajo / "repeticion.csv").read_text(encoding="utf-8"), sin_nota(publicado("observado.csv"))
    assert dio == publicada, f"La tabla publicada no es la de este sistema:\n{dio}"
    print("La tabla publicada es la que da este sistema.")
else:
    # La clase dice que esa tabla se comprueba en Ubuntu con ext4: si el CI usa otra cosa, hay que enterarse.
    assert not os.environ.get("CI"), f"El CI no usa ext4 con relatime: {encabezado}"
    print("No es Linux con ext4 y relatime: la tabla publicada no se compara.")
assert len(correr("fechas.py", "mirar", "trabajo/repeticion/grilla-lunes.txt").splitlines()) == 4
correr("fechas.py", "mirar", "trabajo/no-esta", codigo=1, dice="FALTA")
correr("fechas.py", "preparar", codigo=1, dice="Ya existe")

# 2. Los comandos de la práctica, tal como se publican, en los dos idiomas.
for sufijo in ("", ".en"):
    de_nuevo("en" if sufijo else "es")
    texto = (clase / f"practica{sufijo}.md").read_text(encoding="utf-8")
    partes = re.split(r"^## ", texto, flags=re.M)
    bloques = [b for p in partes if p[:2] in ("3.", "4.") for b in re.findall(r"^ *```sh\n(.*?)^ *```", p, re.S | re.M)]
    guion = "\n".join(l.strip() for b in bloques for l in b.splitlines() if "revisar.py" not in l and "fechas.py repetir" not in l)
    r = subprocess.run(["bash", "-e"], input=guion, capture_output=True, text=True, cwd=copia)
    assert r.returncode == 0, f"{guion}\n{r.stdout}{r.stderr}"
    for nombre in ("grilla-lunes.txt", "copia.txt", "conservada.txt", "sacado/grilla-lunes.txt"):
        assert (trabajo / "carpeta" / nombre).is_file(), nombre
    if sys.platform == "linux":
        for palabra in ("\nAccess: 2", "\nModify: 2", "\nChange: 2", "\n Birth: "):
            assert palabra in r.stdout, f"stat no muestra «{palabra.strip()}»\n{r.stdout}"
        if not sufijo:
            print(r.stdout)
    hechas += 1

# 3. Cada historia de las fichas, aplicada con reglas escritas aparte. Orden: contenido, metadatos, acceso, nacimiento.
AYER = "2027-10-05T"


def h(texto):
    return datetime.strptime(texto, "%Y-%m-%dT%H:%M:%SZ")


def nuevo(cuando):
    return [h(cuando)] * 4


def metadatos(f, cuando):
    return [f[0], h(cuando), f[2], f[3]]


def agregar(f, cuando):
    return [h(cuando), h(cuando), f[2], f[3]]


def leer(f, cuando):
    anota = f[2] <= f[0] or f[2] <= f[1] or h(cuando) - f[2] >= timedelta(days=1)
    return [f[0], f[1], h(cuando) if anota else f[2], f[3]]


def touch_m(f, cuando, pedida):
    return [h(pedida), h(cuando), f[2], f[3]]


def tar(cuando, contenido):
    return [h(contenido), h(cuando), h(cuando), h(cuando)]


def con_fechas(cuando, contenido, acceso):  # cp -p, y mv desde otro disco
    return [h(contenido), h(cuando), h(acceso), h(cuando)]


V19, S1, S2, N26 = "2019-04-02T15:20:10Z", AYER + "13:04:11Z", AYER + "22:41:30Z", "2026-11-20T18:00:05Z"
S4, S6, MARZO, JUNIO, F28 = AYER + "16:30:12Z", AYER + "21:07:45Z", "2027-03-10T10:00:00Z", "2027-06-02T08:15:00Z", "2028-01-15T09:00:00Z"
guion3 = leer(agregar(nuevo("2027-09-01T12:00:00Z"), "2027-10-04T14:10:00Z"), "2027-10-04T14:25:00Z")
MODELO = {
    1: [metadatos(nuevo(V19), S1), tar(S1, V19), nuevo(S1), touch_m(nuevo(S1), S1, V19)],
    2: [metadatos(nuevo(N26), S2), agregar(nuevo(N26), S2), touch_m(agregar(nuevo(N26), S2), S2, N26), con_fechas(S2, N26, N26)],
    3: [guion3, leer(guion3, AYER + "20:00:00Z"), metadatos(guion3, "2027-10-04T15:00:00Z"), leer(guion3, "2027-10-04T18:00:00Z")],
    4: [nuevo(S4), nuevo(S4), nuevo(S4), tar(S4, MARZO)],
    5: [agregar(nuevo(AYER + "18:20:00Z"), AYER + "19:00:00Z"), tar(AYER + "18:20:00Z", F28), touch_m(nuevo(AYER + "18:20:00Z"), AYER + "19:00:00Z", F28),
        metadatos(tar(AYER + "18:20:00Z", F28), AYER + "19:00:00Z")],
    6: [tar(S6, MARZO), con_fechas(S6, MARZO, JUNIO), metadatos(leer(nuevo(MARZO), JUNIO), S6), con_fechas(S6, MARZO, JUNIO)],
}
for n, (_, fechas, historias) in FICHAS.items():
    for i, da in enumerate(MODELO[n], 1):
        distintas = {nombre for nombre, x, y in zip(("contenido", "metadatos", "acceso", "nacimiento"), da, map(h, fechas)) if x != y}
        assert distintas == NO_CIERRA[n].get(i, set()), (n, i, distintas)
    assert len(POSIBLES[n]) >= 2 and len(historias) == 4
    hechas += 1

# 4. La solución publicada, en los dos idiomas, y lo que muestra la página.
for lengua, sufijo in (("en", ".en"), ("es", "")):
    de_nuevo(lengua)
    correr("revisar.py", no_dice=MALO)
    pagina = (clase / f"solucion-practica{sufijo}.md").read_text(encoding="utf-8")
    for nombre in ("fichas.csv", "bitacora.csv"):
        assert publicado(nombre, lengua).strip() in pagina, f"{nombre} de la solución no es el que se publica ({lengua})"
    # La tabla de la página es la de observado.csv.
    filas = [re.sub(r"[*`]", "", r).lower() for r in pagina.splitlines() if r.startswith("|")]
    for fila in publicado("observado.csv", lengua).splitlines()[1:]:
        celdas = fila.split(",")
        assert any(f"| {' | '.join(celdas[1:5])} |" in r and r.startswith(f"| {celdas[0]} |") for r in filas), f"No está en la tabla ({lengua}): {fila}"

# 5. Otras entregas válidas. Queda preparado en español.
OTRA_FICHAS = """ficha;posibles;descartadas;otro_dato
Ficha 6;4, 2;historia 3: creación, historia 1: atime;mirar si el original quedó en el otro disco
5;3 4;2 change; 1 modify;pedir el .tar y mirar su lista
4;1 2 3;4: mtime;buscar en una copia anterior
3;4 y 1;3 metadatos y 2 acceso;preguntarle a quien lo usa
2;3,1;4 b; 2 m;comparar con una copia vieja
1;4 y 2;3: contenido. 1: acceso y nacimiento;ver si aparece el .tar"""
poner("fichas.csv", "ficha,posibles,descartadas,otro_dato\n" + "\n".join(
    ",".join(f'"{c}"' for c in (r.split(";")[0], r.split(";")[1], "; ".join(r.split(";")[2:-1]), r.split(";")[-1])) for r in OTRA_FICHAS.splitlines()[1:]) + "\n")
correr("revisar.py", "fichas", no_dice=MALO)
poner("observado.csv", publicado("observado.csv").replace("original", "igual").replace("pedida", "Pedida").replace("ahora", "AHORA"))
correr("revisar.py", "observado", no_dice=MALO)
poner("observado.csv", publicado("observado.csv").replace(",", ";"))
correr("revisar.py", "observado", no_dice=MALO)
poner("bitacora.csv", publicado("bitacora.csv").splitlines()[0] + "\n" + publicado("bitacora.csv").splitlines()[1] + "\n"
      "2,2027-10-05T16:30Z,2027-10-06T13:00Z,yo,Hecho,La fecha de nacimiento que figura es 16:30:12Z. No se sabe qué la dejó,,fichas.txt,1\n"
      "3,2027-10-06T13:01Z,2027-10-06T13:01Z,yo,Pregunta,¿Qué hora marcaba ese equipo el 5?,,,\n")
correr("revisar.py", "bitacora", no_dice=MALO)
de_nuevo("en")
poner("fichas.csv", "ficha,posibles,descartadas,otro_dato\n1,4 and 2,1 birth and access; 3 modification,look for the .tar\n2,3 and 1,2 mtime; 4 creation,compare with a backup\n"
      '3,"1, 4",2 atime; 3 ctime,ask whoever uses it\n4,1 2 3,story 4: content,an older backup copy\n5,3 & 4,1: content; 2: change,ask for the .tar\n6,2 and 4,3 btime; 1 a,look at the other disk\n')
correr("revisar.py", "fichas", no_dice=MALO)
de_nuevo()

# 6. Lo observado manda, si se cuenta en una nota. La predicción puede estar equivocada.
cambiado("observado", "observado.csv", "leer-otra-vez,igual,igual,igual,igual,", "leer-otra-vez,igual,igual,ahora,igual,", dice="Hacela otra vez")
cambiado("observado", "observado.csv", "leer-otra-vez,igual,igual,igual,igual,", "leer-otra-vez,igual,igual,ahora,igual,\"btrfs, lo repetí y dio lo mismo\"", codigo=0, dice="Queda tu nota")
cambiado("observado", "observado.csv", "cp,ahora,ahora", "cp,original,ahora", dice="cp, contenido")
cambiado("observado", "observado.csv", "cp-p,original,ahora,original,ahora,", "cp-p,original,ahora,original,-,tmpfs sin nacimiento", codigo=0, dice="Queda tu nota")
cambiado("observado", "prediccion.csv", "cp,ahora", "cp,original", codigo=0, dice="predijiste otra cosa en: cp (contenido)")
cambiado("prediccion", "prediccion.csv", "tar,original", "tar,", dice="prediccion.csv, tar")
cambiado("prediccion", "prediccion.csv", "tar,original", "tar,quizás", dice="prediccion.csv, tar")
cambiado("prediccion", "prediccion.csv", "touch,pedida,ahora,pedida,igual\n", "", dice="falta touch")

# 7. Las fichas: cada historia mal puesta se rechaza, y cada descarte sin su fecha.
renglones = publicado("fichas.csv").splitlines()
for n in FICHAS:
    viejo = renglones[n]
    resto = viejo.split(",", 1)[1].split('"', 2)[2] if viejo.split(",", 1)[1].startswith('"') else "," + viejo.split(",", 2)[2]
    for i in range(1, 5):
        otras = POSIBLES[n] ^ {i}
        cambiado("fichas", "fichas.csv", viejo, f"{n},{' '.join(map(str, sorted(otras)))}{resto}", dice=f"ficha {n}")
    for i, malas in NO_CIERRA[n].items():
        for fecha in ("contenido", "metadatos", "acceso", "nacimiento"):
            descartes = "; ".join(f"{j} {fecha if j == i else sorted(f)[0]}" for j, f in NO_CIERRA[n].items())
            cambiado("fichas", "fichas.csv", viejo, f"{n},{' '.join(map(str, sorted(POSIBLES[n])))},{descartes},mirar otra cosa más", codigo=0 if fecha in malas else 1)
cambiado("fichas", "fichas.csv", "1 nacimiento; 3 contenido", "3 contenido", dice="descarta a la historia 1")
cambiado("fichas", "fichas.csv", renglones[6], "6,2 y 4,1 acceso; 3 nacimiento,", dice="otro_dato")
cambiado("fichas", "fichas.csv", "1 nacimiento; 3 contenido", "1 nacimiento; 2 acceso; 3 contenido", dice="posible y como descartada")

# 8. La bitácora: la entrada 1 no se toca, y hacen falta la corrección y la pregunta.
cambiado("bitacora", "bitacora.csv", "Alguien creó contactos.csv", "Figura creado contactos.csv", dice="queda como estaba")
cambiado("bitacora", "bitacora.csv", "2027-10-05T16:30:12Z,2027-10-06T12:20", "2027-10-05T15:30:12Z,2027-10-06T12:20", dice="queda como estaba")
cambiado("bitacora", "bitacora.csv", "12:20:00Z,ivan", "12:20:00Z,marta", dice="queda como estaba")
cambiado("bitacora", "bitacora.csv", "ficha 4", "x", dice="queda como estaba")
cambiado("bitacora", "bitacora.csv", "2027-10-06T12:20:00Z", "2027-10-06T12:25:00Z", dice="queda como estaba")
cambiado("bitacora", "bitacora.csv", "12:00Z,1\n", "12:00Z,\n", dice="con un 1 en corrige")
cambiado("bitacora", "bitacora.csv", "ivan,pregunta", "ivan,hecho", dice="falta una entrada pregunta")
cambiado("bitacora", "bitacora.csv", "2027-10-06T12:40:00Z", "2027-10-04T12:40:00Z", dice="antes de que pasara")
cambiado("bitacora", "bitacora.csv", "2027-10-06T12:40:00Z", "ayer", dice="las horas van así")
print(f"{hechas} corridas.")
