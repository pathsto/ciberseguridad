#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Uso: python3 probar.py COPIA CLASE. Lo llama probar.sh."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"
hechas = 0


def correr(*args, codigo=0, dice=(), no_dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    for d in no_dice:
        assert d not in salida, f"{args}: sobra «{d}»\n{salida}"
    hechas += 1
    return salida


def publicado(nombre, lengua):
    return (copia / f"solucion/{nombre}{'.en' if lengua == 'en' else ''}.txt").read_text(encoding="utf-8")


def poner(nombre, texto):
    (trabajo / f"{nombre}.txt").write_text(texto, encoding="utf-8")


def cambiar(texto, de, a):
    assert de in texto, f"no está: {de}"
    return texto.replace(de, a, 1)


def recorrer(lengua, avisos, reparado, limpia):
    """La práctica entera. Con limpia, tampoco tiene que salir ninguna pregunta."""
    shutil.rmtree(trabajo, ignore_errors=True)
    ruido = ("mirá", "look  ") if limpia else ()
    correr("radio.py", "preparar", *(["en"] if lengua == "en" else []))
    for n, aviso in enumerate(avisos, 1):
        correr("radio.py", "momento", str(n))
        correr("revisar.py", str(n), codigo=1)  # la plantilla vacía no pasa
        poner(f"avisos-{n}", aviso)
        correr("revisar.py", str(n), dice=["bien  " if lengua == "es" else "good  "], no_dice=ruido)
        correr("radio.py", "frases", str(n), no_dice=["sin cita", "no citation"] if limpia else [])
    correr("radio.py", "pista")
    poner("reparado", reparado)
    correr("revisar.py", "reparado", no_dice=ruido)
    correr("radio.py", "frases", "reparado")
    correr("revisar.py", no_dice=ruido)


# Otra entrega: mínima, prudente, con las citas después del punto y horas escritas de otra manera.
CORTA = [
    """[equipo]
canal: persona
pasa: Hubo un ingreso ajeno a `reservas`. [2] La página está cerrada. [4]
afecta: a los 63 grupos, [5]
hacer: Nada de correo ni de chat. [12]
no sabemos: Falta saber qué vieron.
proximo: 10.30 [15]
[direccion]
canal: Teléfono
pasa: Se declaró un incidente de nivel medio. [3]
afecta: Quienes reservan no pueden entrar. [4]
hacer: Necesitamos que contesten antes de las 13:00 UTC qué se hace con `fonoteca`. [14]
no sabemos: ¿Leyeron el correo? [10]
proximo: 13:30 UTC [15]
[usuarios]
canal: teléfono, puerta
pasa: ¿Qué pasó? La página de turnos está cerrada desde las 9:14. [4]
afecta: No se toman turnos nuevos. [8]
hacer: No hace falta que hagas nada: los turnos de hoy siguen como estaban. [7]
no sabemos: No está confirmado si copiaron los datos.
proximo: Diez y media, 10:30 h. [15]
""",
    """[equipo]
canal: telefono
corrige: Corregimos lo de las 9:30: sí hay datos afectados. [16, 20]
pasa: Descargaron la lista de los grupos. [20]
afecta: 63 personas. [5] [20]
hacer: El correo y el chat siguen sin usarse. [12] No digas afuera qué cuenta fue. [17]
no sabemos: No se sabe quién fue.
proximo: a las 2 de la tarde [28]
[direccion]
canal: telefono, persona
corrige: Lo que Marta agregó, «No hay datos afectados», era falso. [16] [20]
pasa: Pasamos a nivel alto. [21]
afecta: Hay 63 personas con su teléfono en otras manos. [20]
hacer: Hacen falta dos personas para atender, antes de las 13. [27]
no sabemos: No sabemos cuándo vuelve la página. [25]
proximo: 14 h [28]
[usuarios]
canal: aire
corrige: Antes informamos que no había datos afectados: nos equivocamos. [16] Copiaron nombres y teléfonos. [20]
pasa: La página sigue cerrada. [25]
afecta: A quienes dejaron su nombre y su teléfono. [20]
hacer: Cortá si te piden plata en nombre de la radio. [23]
no sabemos: No sabemos quién los tiene.
proximo: 14:00 [28]
""",
    """[equipo]
canal: correo
pasa: Volvió `reservas`. [37]
afecta: Faltan tres turnos. [35]
hacer: Avisale a Lucía si un turno cambia solo. [38]
no sabemos: ¿Alguien leyó el correo? [10]
proximo: Viernes, 9:00 [40]
[direccion]
canal: chat
pasa: La cuenta está anulada [29] y la página, abierta [37].
afecta: Los datos copiados no vuelven. [20]
hacer: Queda para mañana decidir las cuentas propias. [39]
no sabemos: No se sabe quién fue.
proximo: 15/10, 12:00 UTC [40]
[usuarios]
canal: pagina
pasa: Ya se pueden pedir turnos. [37]
afecta: Se perdieron tres. [35]
hacer: Si pediste uno esta mañana antes de las 9:14, volvé a pedirlo. [36]
no sabemos: Quién copió los datos. [22]
proximo: mañana a las 9 de la mañana [40]
"""]
CORTA_PISTA = """[publico]
pasa: No anda el control de entradas. [1] Todavía no sabemos por qué.
afecta: A quien venga hoy. [5]
hacer: Traé el comprobante. [5]
no sabemos: Si vieron tus datos. [7]
proximo: a las 4 de la tarde [10]
"""
# Otra, en inglés, con los nombres de los renglones en castellano en un aviso.
OTRA = [
    """[equipo]
canal: persona
pasa: There was a session from an unknown address. [2]
afecta: Bookings can't be seen. [4]
hacer: Stay off the email and the chat until further notice. [12]
no sabemos: We don't know yet how far they got.
proximo: 10:30 am [15]
[management]
channel: phone
what: An incident was declared. [3]
affects: The studio's 63 groups. [5]
do: We need your answer about `fonoteca` before 10 am. [14]
unknown: It is not confirmed whether data was copied.
next: 13:30 UTC [15]
[users]
channel: website
what: The booking site is closed. [4]
affects: Anyone who wants a booking. [8]
do: Come if your booking is today. [7]
unknown: Was your data copied? [11]
next: half past ten, 10:30 [15]
""",
    """[team]
channel: phone
corrects: We told everyone no data was affected, and that was a mistake. [16 20]
what: The list was downloaded. [20]
affects: 63 people. [20]
do: Email and chat are still off limits. [12]
unknown: Nobody knows who did it.
next: 2 pm [28]
[management]
channel: phone
corrects: The earlier update was wrong: data was copied. [20]
what: This is now a high-level incident. [21]
affects: 63 people. [20]
do: Send two people before 1 pm. [27]
unknown: We still don't know who it was.
next: 2:00 p.m. [28]
[users]
channel: on air
corrects: We said no data was affected. [16] In fact, names and phone numbers were copied. [20]
what: The site stays closed. [25]
affects: Whoever registered a group. [20]
do: Hang up if anyone asks for money for the radio. [23]
unknown: We don't know who has them.
next: 14:00 [28]
""",
    """[team]
channel: email
what: `reservas` is back. [37]
affects: Three bookings are missing. [35]
do: Tell Lucía if a booking changes by itself. [38]
unknown: Did anyone read the email? [10]
next: Friday, 9 am [40]
[management]
channel: phone
what: The site is open [37] and the account is disabled [29].
affects: The copied data doesn't come back. [20]
do: Decide tomorrow about separate accounts. [39]
unknown: It isn't known who it was.
next: tomorrow, 12:00 UTC [40]
[users]
channel: page
what: You can ask for bookings again. [37]
affects: Three were lost. [35]
do: Ask again if you asked this morning before 9:14. [36]
unknown: We do not know yet who copied the list.
next: tomorrow at 9:00 [40]
"""]
OTRA_PISTA = """[public]
what: The ticket check isn't working. [1] We do not know yet why.
affects: Anyone coming today. [5]
do: Bring your proof of purchase. [5]
unknown: Whether your data was seen. [7]
next: 4 pm [10]
"""

# Momento, grupo, renglón, texto nuevo y lo que tiene que decir, sobre la solución.
MALAS = [
    (1, "usuarios", "pasa", "No hay datos afectados.", "no cita ninguna entrada"),
    (1, "usuarios", "pasa", "Copiaron los datos de los grupos [11].", "se apoya solo en una pregunta"),
    (1, "usuarios", "pasa", "Descargaron la lista de los grupos [20].", "se anotó a las 14:48 UTC"),
    (1, "usuarios", "pasa", "Cerramos la página [4]. Fue un grupo extranjero.", "Fue un grupo extranjero"),
    (1, "usuarios", "pasa", "Cerramos la página [99].", "no existe"),
    (1, "usuarios", "pasa", "Cerramos la página [2-4].", "de a uno"),
    (1, "usuarios", "pasa", "Entraron con la cuenta `operador2` [2].", "esa entrada sigue abierta"),
    (1, "usuarios", "hacer", "", "falta «hacer»"),
    (1, "usuarios", "no sabemos", "Nada [4].", "decí algo que todavía no se sabe"),
    (1, "usuarios", "proximo", "Cuando tengamos novedades [15].", "no encuentro la hora"),
    (1, "usuarios", "proximo", "A las 13:30 [15].", "está en UTC"),
    (1, "usuarios", "canal", "correo", "podría leer el correo"),
    (1, "usuarios", "canal", "persona", "no les llega a los grupos"),
    (1, "equipo", "canal", "chat", "podría leer el correo"),
    (1, "equipo", "canal", "pagina", "cualquiera"),
    (1, "equipo", "canal", "", "poné uno o más"),
    (1, "equipo", "pasa", " ".join(["palabra"] * 41) + " [4].", "tiene 41 palabras"),
    (2, "usuarios", "corrige", "", "falta «corrige»"),
    (2, "usuarios", "corrige", "Copiaron nombres y teléfonos [20].", "qué se había dicho antes"),
    (2, "usuarios", "corrige", "Antes dijimos que no había datos afectados [16].", "desmiente"),
    (2, "usuarios", "no sabemos", "Si copiaron tus datos [11].", "ya tiene respuesta en la 20"),
    (2, "usuarios", "pasa", "Entraron en `fonoteca` también [13].", "esa entrada sigue abierta"),
    (2, "usuarios", "corrige", "Actualizamos la información sobre el alcance del evento [20].", "qué se había dicho antes"),
    (1, "usuarios", "proximo", "A las 10:30 UTC [15].", "no encuentro la hora"),
    (2, "usuarios", "proximo", "Hoy, 14 de octubre, a las 17:00 [28].", "está en UTC"),
    (2, "usuarios", "proximo", "Jueves 14, 17:00 [28].", "está en UTC"),
    (2, "usuarios", "proximo", "14-10, 17:00 [28].", "está en UTC"),
    (3, "usuarios", "proximo", "A las 9:00 [40].", "de qué día"),
    (3, "usuarios", "proximo", "A las 9 de la mañana [40].", "de qué día"),
    (3, "usuarios", "canal", "chat", "no les llega a los grupos"),
]
MALAS_EN = [
    (2, "users", "corrects", "We updated the information about the scope of the event [20].", "what had been said before"),
    (2, "users", "next", "Today, 14 October, at 17:00 [28].", "is in UTC"),
    (2, "users", "next", "Thursday the 14th, 17:00 [28].", "is in UTC"),
    (2, "users", "next", "At 14:00 UTC [28].", "can't find the time"),
    (3, "users", "next", "At 9 in the morning [40].", "which day"),
]
# Pasan: otras maneras de decir lo mismo.
VALIDAS = [
    (2, "usuarios", "corrige", "Retiramos la frase «No hay datos afectados» [16]: descargaron la lista de los 63 grupos [20]."),
    (2, "usuarios", "corrige", "A la mañana les contamos que no había datos afectados [16]. No fue así: copiaron la lista [20]."),
    (2, "usuarios", "corrige", "Habíamos informado otra cosa: copiaron la lista [20]."),
    (1, "usuarios", "no sabemos", "Se desconoce si copiaron los datos."),
    (1, "usuarios", "no sabemos", "Todavía no está claro si copiaron los datos."),
    (1, "usuarios", "no sabemos", "Aún no se conoce el alcance."),
    (1, "usuarios", "no sabemos", "Todavía no pudimos confirmar si copiaron los datos."),
    (1, "equipo", "pasa", " ".join(["palabra"] * 39) + " 9:14 [4]."),
    (1, "usuarios", "proximo", "10:30 (13:30 UTC) [15]."),
    (1, "usuarios", "proximo", "10:30, hora de la radio (UTC−3) [15]."),
    (1, "usuarios", "proximo", "10:30, hora de la radio (UTC menos 3) [15]."),
    (2, "usuarios", "proximo", "Hoy, 14 de octubre, a las 14:00 [28]."),
    (2, "usuarios", "proximo", "El jueves 14 a las 14 [28]."),
    (3, "usuarios", "proximo", "El viernes 15 a las 9 [40]."),
    (3, "usuarios", "proximo", "Viernes, 9 [40]."),
    (3, "usuarios", "proximo", "Mañana a la mañana, a las 9 [40]."),
]
VALIDAS_EN = [
    (2, "users", "corrects", "This morning we announced that no data was affected [16]. In fact, the list was copied [20]."),
    (2, "users", "corrects", "We reported at 9:30 that no data was affected [16]. The list was copied [20]."),
    (1, "users", "unknown", "It is still unclear whether data was copied."),
    (1, "users", "unknown", "We haven't confirmed whether data was copied."),
    (1, "users", "unknown", "It has not been confirmed whether data was copied."),
    (2, "users", "next", "Today, October 14, at 2 pm [28]."),
    (3, "users", "next", "On the 15th at 9:00 [40]."),
]
# Pasan, con una pregunta.
PREGUNTAS = [
    (1, "usuarios", "pasa", "Está todo bajo control [4].", "tranquiliza"),
    (1, "usuarios", "pasa", "La página vuelve pronto [4].", "no se puede comprobar"),
    (1, "usuarios", "pasa", "La página vuelve a las 11:15 [4].", "la hora 11:15"),
    (1, "usuarios", "hacer", "Esperá [8].", "tiene turno hoy"),
    (2, "usuarios", "no sabemos", "Todavía no sabemos si descargaron algo.", "la 20 ya dice"),
]


def con(texto, grupo, clave, valor):
    """La solución con un solo renglón cambiado."""
    antes, titulo, resto = texto.partition(f"[{grupo}]\n")
    assert titulo, grupo
    nuevo, n = re.subn(rf"(?m)^{clave}:.*$", lambda _: f"{clave}: {valor}", resto, count=1)
    assert n == 1, clave
    return antes + titulo + nuevo


soluciones = {}
for lengua in ("es", "en"):
    soluciones[lengua] = [publicado(f"avisos-{n}", lengua) for n in (1, 2, 3)]
    recorrer(lengua, soluciones[lengua], publicado("reparado", lengua), True)
recorrer("en", OTRA, OTRA_PISTA, False)
recorrer("es", CORTA, CORTA_PISTA, False)

# Los avisos que ya salieron no se cambian, y se pueden restaurar.
poner("avisos-1", CORTA[0] + "\n# otra cosa\n")
correr("revisar.py", "1", codigo=1, dice=["cambió después de salir"])
poner("avisos-1", (trabajo / "enviados/avisos-1.txt").read_text(encoding="utf-8"))
correr("revisar.py", "1")

shutil.rmtree(trabajo)
correr("revisar.py", codigo=1, dice=["Todavía no hay avisos"])
correr("radio.py", "momento", "1", codigo=1, dice=["No encuentro"])
correr("radio.py", "preparar")
correr("radio.py", "preparar", codigo=1, dice=["Ya existe"])
correr("radio.py", "momento", "4", codigo=1)
correr("radio.py", "momento", "1")
correr("radio.py", "momento", "2", codigo=1, dice=["Antes terminá"], no_dice=["[16]", "descargaron"])


def probar_renglones(lengua, malas, validas, preguntas=()):
    falla = "FALLA" if lengua == "es" else "FAIL"
    for casos, codigo, marca in ((malas, 1, falla), (validas, 0, ""), (preguntas, 0, "mirá")):
        for n, grupo, clave, valor, *dice in casos:
            poner(f"avisos-{n}", con(soluciones[lengua][n - 1], grupo, clave, valor))
            salida = correr("revisar.py", str(n), codigo=codigo, dice=[marca, *dice])
            assert codigo == 0 or salida.count(falla) == 1, f"una sola falla en {valor}:\n{salida}"


probar_renglones("es", MALAS, VALIDAS, PREGUNTAS)
shutil.rmtree(trabajo)
correr("radio.py", "preparar", "en")
probar_renglones("en", MALAS_EN, VALIDAS_EN)
shutil.rmtree(trabajo)
correr("radio.py", "preparar")
for n in (1, 2, 3):
    poner(f"avisos-{n}", soluciones["es"][n - 1])

# El aviso de la pista tal como salió, con la cita más cercana a cada frase, no pasa.
correr("radio.py", "pista", dice=["A las 18:00 va a estar todo listo"])
bueno = publicado("reparado", "es")
for clave, valor, dice in (
    ("pasa", "Por una falla en la actualización del proveedor, el programa no funciona [6].", "se apoya solo en una pregunta"),
    ("pasa", "A las 18:00 va a estar todo listo [8].", "se apoya solo en una pregunta"),
    ("pasa", "Tus datos están a salvo [7].", "se apoya solo en una pregunta"),
    ("hacer", "", "falta «hacer»"),
    ("proximo", "A las 18:00 [10].", "no encuentro la hora"),
):
    poner("reparado", con(bueno, "publico", clave, valor))
    correr("revisar.py", "reparado", codigo=1, dice=[dice])
poner("reparado", bueno)
correr("revisar.py")
print(f"{hechas} corridas del laboratorio")

# Lo que publica la clase es lo que hay en el laboratorio.
bloques = 0
for lengua in ("es", "en"):
    fin = ".en.md" if lengua == "en" else ".md"
    fuente = "\n".join(soluciones[lengua] + [publicado("reparado", lengua)])
    for bloque in re.findall(r"```text\n(\[.*?)```", (clase / f"solucion-practica{fin}").read_text(encoding="utf-8"), re.S):
        for aviso in re.split(r"\n\n", bloque.strip()):
            assert aviso in fuente, f"no coincide con solucion/: {aviso}"
            bloques += 1
assert bloques == 20, f"{bloques} avisos publicados y tendrían que ser 20"
print(f"{bloques} avisos de la solución iguales a los del laboratorio")
