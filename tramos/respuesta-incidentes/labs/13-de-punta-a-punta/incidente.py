#!/usr/bin/env python3
"""Arma un incidente con un número y lo entrega en cuatro partes. Nada sale de esta carpeta y nada de la imagen se ejecuta.

    python3 incidente.py preparar 13        crea trabajo/ con el incidente 13 («preparar 13 en», en inglés)
    python3 incidente.py entrega 1          muestra lo que se sabe; después 2, 3 y 4
    python3 incidente.py actuar             qué se puede hacer con el equipo y con el agente, y qué ya hiciste
    python3 incidente.py actuar MEDIDA      le pide a Iván que lo haga
    python3 incidente.py ver copia-08       abre una copia, solo para leer. También: ver nueva
    python3 incidente.py restaurar copia-08 crea trabajo/nueva.db y carga lo que marcaste «cargar»
    python3 incidente.py hash ARCHIVO       calcula un SHA-256
    python3 incidente.py respuesta          cierra tu expediente y muestra la respuesta guardada
"""
import base64
import csv
import json
import os
import shutil
import sqlite3
import sys
import zlib
from contextlib import closing
from pathlib import Path

import comun
import disco
from comun import AQUI, COLUMNAS, COLUMNAS_LINEA, EXPEDIENTE, OPTATIVA, TRABAJO, Aviso, guardar_estado, hora, leer, leer_estado, mas, t
from escena import AVISO_AGENTE, COPIAS, CUOTAS, INOFENSIVO, Escena, pid, z
from respuesta import respuesta

INICIO = "2027-11-11T13:05:00Z"
FIJAS = {3: "2027-11-12T12:00:00Z", 4: "2027-11-12T15:00:00Z"}
MEDIDAS = {
    "mirar": ("anotar los procesos y las conexiones de socios, sin tocar nada", "note down the processes and connections of socios, without touching anything"),
    "pausar-agente": ("asistente-socios no da ningún paso más", "asistente-socios takes no more steps"),
    "cortar-salida": ("socios no se puede conectar a internet", "socios can't connect to the internet"),
    "aislar": ("socios queda encendido y sin ninguna red", "socios stays on with no network at all"),
    "apagar": ("apagar socios en orden", "shut socios down in order"),
    "quitar-corriente": ("apagar socios de golpe", "cut the power to socios"),
    "copiar": ("copiar el disco de sistema de socios", "copy the system disk of socios"),
}


def escena():
    return Escena(int(leer(TRABAJO / "numero.txt").strip()), comun.idioma() == "en")


def poner(nombre, texto):
    ruta = TRABAJO / nombre
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_bytes(texto.encode("utf-8"))


def tabla(nombre, filas):
    ruta = TRABAJO / nombre
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        csv.writer(archivo, lineterminator="\n").writerows(filas)


def preparar(numero, lengua="es"):
    if not numero.isdigit() or not 1 <= int(numero) <= 999999 or lengua not in ("es", "en"):
        raise Aviso("preparar NUMERO [en], de 1 a 999999 / from 1 to 999999")
    if TRABAJO.exists():
        raise Aviso("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre. / trabajo/ already exists. To start again, rename it.")
    TRABAJO.mkdir()
    i = 1 if lengua == "en" else 0
    poner("idioma.txt", lengua + "\n")
    poner("numero.txt", f"{int(numero)}\n")
    guardar_estado({"hora": INICIO, "hechas": [], "entregas": {}, "entradas": 0})
    poner("bitacora.csv", ",".join(COLUMNAS) + "\n")
    poner("linea.csv", ",".join(COLUMNAS_LINEA) + "\n")
    poner("esperaba.txt", ("Antes de cada paso: qué esperás ver. Después: qué salió.\n", "Before each step: what you expect to see. Afterwards: what came out.\n")[i])
    poner("expediente.txt", ("# Una frase o más por campo. «No se sabe, porque…» es una respuesta.\n", "# One sentence or more per field. “It isn't known, because…” is an answer.\n")[i]
          + "".join(f"{c[i]}:\n" for c in EXPEDIENTE) + ("# Optativa\n", "# Optional\n")[i] + f"{OPTATIVA[i]}:\n")
    guardada = json.dumps(respuesta(Escena(int(numero), lengua == "en")), ensure_ascii=False).encode()
    poner("respuesta-guardada.txt", base64.encodebytes(zlib.compress(guardada)).decode())
    print(t(f"Listo: el incidente {int(numero)} está en trabajo/. La respuesta quedó guardada aparte. Seguí con: python3 incidente.py entrega 1",
            f"Done: incident {int(numero)} is in trabajo/. The answer was saved separately. Go on with: python3 incidente.py entrega 1"))


# --- Las medidas de la primera entrega.

def actuar(medida=None):
    estado = leer_estado()
    hechas = [m for m, _ in estado["hechas"]]
    if "1" not in estado["entregas"]:
        raise Aviso(t("Primero mirá qué pasa: python3 incidente.py entrega 1", "First see what is going on: python3 incidente.py entrega 1"))
    if medida is None:
        print(t(f"Son las {estado['hora'][11:16]} UTC. Cada medida lleva cinco minutos.", f"It is {estado['hora'][11:16]} UTC. Each measure takes five minutes."))
        for nombre, que in MEDIDAS.items():
            cuando = next((h[11:16] for m, h in estado["hechas"] if m == nombre), None)
            print(f"  {nombre:<17}{t(*que)}" + (t(f"  [hecho {cuando}]", f"  [done {cuando}]") if cuando else ""))
        return
    if medida not in MEDIDAS:
        raise Aviso(t(f"No conozco «{medida}». Son: ", f"I don't know “{medida}”. They are: ") + ", ".join(MEDIDAS))
    if "2" in estado["entregas"]:
        raise Aviso(t("socios ya está apagado y copiado.", "socios is already off and copied."))
    apagado, cortado = {"apagar", "quitar-corriente"} & set(hechas), {"cortar-salida", "aislar"} & set(hechas)
    if medida in hechas or medida in ("apagar", "quitar-corriente", "cortar-salida", "aislar") and apagado:
        raise Aviso(t("No cambia nada: ya está hecho, o socios ya está apagado.", "Nothing changes: it is already done, or socios is already off."))
    if medida == "copiar" and not apagado:
        raise Aviso(t("Iván no copió: con socios encendido, el disco sigue cambiando mientras se lee.", "Iván didn't copy it: with socios on, the disk keeps changing while it is read."))
    if medida == "mirar" and apagado:
        raise Aviso(t("socios está apagado: lo que había en su memoria ya no está.", "socios is off: what was in its memory is gone."))
    e, ahora = escena(), estado["hora"]
    print(f"{ahora[11:16]} UTC  {medida}")
    if medida == "mirar":
        texto = t(f"socios, {ahora}\nPROCESO  root  pid {pid(e.lanzado)}  desde {z(e.lanzado)}  /tmp/.x/{e.proceso}\n", f"socios, {ahora}\nPROCESS  root  pid {pid(e.lanzado)}  since {z(e.lanzado)}  /tmp/.x/{e.proceso}\n")
        texto += (t("CONEXION  ninguna: ya se había cortado\n", "CONNECTION  none: it had already been cut\n") if cortado
                  else t(f"CONEXION  pid {pid(e.lanzado)}  192.168.10.30:51522 -> {e.destino}:443  abierta\n", f"CONNECTION  pid {pid(e.lanzado)}  192.168.10.30:51522 -> {e.destino}:443  open\n"))
        poner("entrega-1/volatil.txt", texto + t("\nCopia del archivo de /tmp, como texto:\n", "\nCopy of the file in /tmp, as text:\n") + INOFENSIVO)
        print(texto + t("Quedó en trabajo/entrega-1/volatil.txt.", "It was saved in trabajo/entrega-1/volatil.txt."))
    else:
        print({
            "pausar-agente": t("asistente-socios quedó en pausa. Su memoria y su registro están guardados.", "asistente-socios is paused. Its memory and its log are saved."),
            "cortar-salida": t("Nada de socios llega a internet. El proceso sigue, y la conexión se cerró: ya no se la puede mirar. El panel sigue andando en la red de la radio.",
                               "Nothing from socios reaches the internet. The process goes on, and the connection closed: it can no longer be looked at. The panel still works on the radio's network."),
            "aislar": t("socios no tiene red. El proceso sigue, y la conexión se cerró: ya no se la puede mirar. El cobro pasa a papel.",
                        "socios has no network. The process goes on, and the connection closed: it can no longer be looked at. Payments go on paper."),
            "apagar": t("socios se apagó en orden. Se perdió lo que había en la memoria: procesos, conexiones y /tmp. El cobro pasa a papel.",
                        "socios shut down in order. What was in memory is lost: processes, connections and /tmp. Payments go on paper."),
            "quitar-corriente": t("socios se apagó de golpe. Se perdió lo que había en la memoria: procesos, conexiones y /tmp. El cobro pasa a papel.",
                                  "The power to socios was cut. What was in memory is lost: processes, connections and /tmp. Payments go on paper."),
            "copiar": t("Iván copió el disco de sistema. La imagen viene con la segunda entrega.", "Iván copied the system disk. The image comes with the second delivery."),
        }[medida])
    estado["hechas"].append([medida, ahora])
    estado["hora"] = mas(ahora, 5)
    guardar_estado(estado)


def siguio(estado):
    """El agente dio otro paso si a las 13:20 no estaba en pausa."""
    return not any(m == "pausar-agente" and h < AVISO_AGENTE for m, h in estado["hechas"])


# --- Las cuatro entregas.

def mensajes(n, *renglones):
    texto = "\n".join(renglones) + "\n"
    poner(f"entrega-{n}/mensajes.txt", texto)
    print("\n" + texto)


def entrega(cual):
    if cual not in ("1", "2", "3", "4"):
        raise Aviso(t("Las entregas son 1, 2, 3 y 4.", "The deliveries are 1, 2, 3 and 4."))
    estado, n = leer_estado(), int(cual)
    if cual in estado["entregas"]:
        print(leer(TRABAJO / f"entrega-{n}/mensajes.txt"))
        return
    if n > 1:
        if str(n - 1) not in estado["entregas"]:
            raise Aviso(t(f"Primero va la entrega {n - 1}.", f"Delivery {n - 1} comes first."))
        filas = comun.filas_csv("bitacora.csv", COLUMNAS)
        if len(filas) <= estado["entradas"]:
            raise Aviso(t("Antes de pedir más, anotá en trabajo/bitacora.csv qué se sabe y qué decidiste con lo que ya tenés.", "Before asking for more, note in trabajo/bitacora.csv what is known and what you decided with what you already have."))
        if n == 2 and not any(comun.TIPOS.get(comun.simple(f["tipo"])) == "decision" for f in filas):
            raise Aviso(t("Tu bitácora no tiene ninguna decision. Con la primera entrega ya se puede declarar.", "Your log has no decision. With the first delivery you can already declare."))
        if n == 2 and "copiar" not in [m for m, _ in estado["hechas"]]:
            raise Aviso(t("La segunda entrega es el disco de socios, y todavía nadie lo copió. Mirá: python3 incidente.py actuar", "The second delivery is the disk of socios, and nobody has copied it yet. See: python3 incidente.py actuar"))
        estado["entradas"] = len(filas)
        shutil.copyfile(TRABAJO / "bitacora.csv", TRABAJO / f"entrega-{n - 1}/bitacora-al-cerrar.csv")
    ahora = FIJAS.get(n) or (INICIO if n == 1 else mas(estado["hora"], 20))
    estado["hora"], estado["entregas"][cual] = ahora, ahora
    e = escena()
    (TRABAJO / f"entrega-{n}").mkdir(exist_ok=True)
    print(t(f"Entrega {n}. Son las {ahora[11:16]} UTC del {ahora[8:10]} de noviembre de 2027. Todo queda en trabajo/entrega-{n}/.",
            f"Delivery {n}. It is {ahora[11:16]} UTC on {ahora[8:10]} November 2027. Everything is kept in trabajo/entrega-{n}/."))
    {1: entrega_1, 2: entrega_2, 3: entrega_3, 4: entrega_4}[n](e, estado, ahora)
    guardar_estado(estado)


def entrega_1(e, estado, ahora):
    for nombre in ("niveles", "quienes"):
        texto = (AQUI / "textos" / f"{nombre}{'.en' if e.en else ''}.txt").read_text(encoding="utf-8")
        poner(f"entrega-1/{nombre}.txt", texto)
    cuota = e.nombre(e.altera)
    mensajes(1,
             t(f"[m1] 12:48 lucia: Una socia con la cuota {cuota} avisa que le figuran {e.alterada} pesos. La lista de la pared dice {e.antes_alterada}. Ayer estaba bien. Debe ser la actualización de ayer.",
               f"[m1] 12:48 lucia: A member with the {cuota} fee says it is listed at {e.alterada} pesos. The list on the wall says {e.antes_alterada}. Yesterday it was fine. It must be yesterday's update."),
             t(f"[m2] 12:55 omar: A un socio le llegó un correo de asistente-socios que dice que su cuota nueva es de {e.cuota_falsa}. Nadie lo pidió. El asistente no está haciendo nada ahora; la próxima tarea es a las 13:20.",
               f"[m2] 12:55 omar: A member got an email from asistente-socios saying their new fee is {e.cuota_falsa}. Nobody asked for it. The assistant isn't doing anything now; the next task is at 13:20."),
             t("[m3] 12:59 ivan: En socios hay un programa corriendo como root que ninguno de nosotros puso, con una conexión abierta a una dirección de afuera. No lo toqué. En el cuaderno de trabajos no hay nada para hoy.",
               "[m3] 12:59 ivan: On socios there is a program running as root that none of us put there, with an open connection to an outside address. I haven't touched it. There is nothing for today in the job book."),
             t("[m4] 13:01 marta: Si hay que cortar socios, lo autorizo: hoy se puede cobrar en papel. Para frenar al asistente no hace falta preguntarme.",
               "[m4] 13:01 marta: If socios has to be cut off, I authorize it: today we can take payments on paper. You don't need to ask me to stop the assistant."))


def entrega_2(e, estado, ahora):
    en_orden, fin = next((m == "apagar", h) for m, h in estado["hechas"] if m in ("apagar", "quitar-corriente"))
    ruta = TRABAJO / "entrega-2/original.img"
    disco.construir(*(lambda d: (d[0], ruta, d[1]))(e.disco(hora(fin), en_orden)))
    ruta.chmod(0o444)
    estado["sha256"] = comun.sha256(ruta)
    lineas = [t(f"[m5] ivan: Te dejo la imagen del disco de sistema, original.img. SHA-256 al terminar la copia: {estado['sha256']}. La base está en otro disco: eso lo vemos después.",
                f"[m5] ivan: Here is the image of the system disk, original.img. SHA-256 when the copy finished: {estado['sha256']}. The database is on another disk: we'll look at that later."),
              t("[m6] ivan: Los registros están en la hora de la radio, UTC−3. Ninguno de nosotros entra a socios entre las 22:00 y las 8:00. El panel sí se usa desde casa.",
                "[m6] ivan: The logs are in the radio's time, UTC−3. None of us gets into socios between 22:00 and 8:00. The panel is used from home."),
              t("[m7] lucia: Miré la actualización de ayer. El paquete trae letras para los carteles y nada más. Retiro lo que dije.", "[m7] lucia: I looked at yesterday's update. The package brings poster fonts and nothing else. I take back what I said."),
              t("[m8] omar: Le pregunté al asistente. Contesta que no mandó datos afuera ni borró nada. Eso ya está, ¿no?", "[m8] omar: I asked the assistant. It answers that it sent no data out and deleted nothing. That's settled, isn't it?")]
    if siguio(estado):
        lineas.append(t("[m9] omar: A las 13:20 otro socio recibió el mismo correo del asistente.", "[m9] omar: At 13:20 another member got the same email from the assistant."))
    mensajes(2, *lineas)


def entrega_3(e, estado, ahora):
    casa = "entrega-3/agente"
    pasos = e.pasos + ([e.paso_extra()] if siguio(estado) else [])
    poner(f"{casa}/registro.jsonl", "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in pasos))
    memoria = "".join(json.dumps(m, ensure_ascii=False) + "\n" for m in e.memoria)
    poner(f"{casa}/memoria.jsonl", memoria)
    poner(f"{casa}/correos.txt", e.correos)
    cabeza = (t("socio", "member"), t("dia", "day"))
    tabla(f"{casa}/agenda-antes.csv", [cabeza, *e.agenda_antes.items()])
    tabla(f"{casa}/agenda-ahora.csv", [cabeza, *e.agenda_ahora.items()])
    columnas = t(("credencial", "la_usa", "que_abre", "se_lee_desde", "nota"), ("credential", "used_by", "opens", "can_be_read_from", "note"))
    tabla("entrega-3/inventario.csv", [columnas] + [(c, d["usa"], d["abre"], " ".join(d["se_lee"]), d["nota"]) for c, d in e.inventario.items()])
    shutil.copyfile(TRABAJO / casa / "agenda-ahora.csv", TRABAJO / "agenda.csv")
    poner("memoria.jsonl", memoria)
    poner("plan.txt", t("# Un paso por renglón, en orden: crear, entregar, anular, cambiar o cerrar, y el nombre de la credencial.\n", "# One step per line, in order: create, deliver, revoke, change or close, and the name of the credential.\n"))
    mensajes(3,
             t("[m10] ivan: En agente/ está todo lo de asistente-socios, copiado después de pausarlo. agenda-antes.csv es de las 14:30 UTC del 10.", "[m10] ivan: agente/ has everything from asistente-socios, copied after pausing it. agenda-antes.csv is from 14:30 UTC on the 10th."),
             t(f"[m11] lucia: El 10 a la tarde puse a mano en viernes el recordatorio del socio {e.tocado}. Es el día que me pidió.", f"[m11] lucia: On the afternoon of the 10th I set member {e.tocado}'s reminder to Friday by hand. It is the day they asked me for."),
             t("[m12] ivan: inventario.csv tiene las credenciales de la radio. socios sigue apagado. Los cambios los hago desde notebook-ivan, que está limpia: pasame el orden.",
               "[m12] ivan: inventario.csv has the radio's credentials. socios is still off. I'll make the changes from notebook-ivan, which is clean: give me the order."),
             t("[m13] marta: Necesito que cobrar-cuotas y el asistente vuelvan a trabajar, cuando sea seguro.", "[m13] marta: I need cobrar-cuotas and the assistant working again, when it is safe."),
             t("Para completar, en trabajo/: agenda.csv y memoria.jsonl, como tienen que quedar, y plan.txt.", "To complete, in trabajo/: agenda.csv and memoria.jsonl, as they should end up, and plan.txt."))


def entrega_4(e, estado, ahora):
    for cual in ("referencia", "sospechoso"):
        for ruta, (contenido, _, _, m) in e.arbol(cual).items():
            poner(f"entrega-4/{cual}/{ruta}", contenido)
            m = e.FECHA_FALSA if cual == "sospechoso" and ruta == e.ruta_atrasada() else m
            os.utime(TRABAJO / f"entrega-4/{cual}/{ruta}", (disco.segundos(m),) * 2)
    tabla("entrega-4/trabajos.csv", [t(("trabajo", "fecha", "quien", "que"), ("job", "date", "who", "what")),
          ("T-61", "2027-08-04", "Iván", t("Agregar a mostrador la clave de la notebook de Lucía. Termina en 5M2R", "Add the key of Lucía's laptop to mostrador. It ends in 5M2R")),
          ("T-63", "2027-09-02", "Iván", t("respaldo.sh conserva las copias de siete días en lugar de cinco", "respaldo.sh keeps seven days of backups instead of five")),
          ("T-64", "2027-09-20", "Iván", t("Recordatorios de los lunes: programa y tarea programada", "Monday reminders: program and scheduled task")),
          ("T-66", "2027-11-10", "Iván", t("Actualizar el paquete letras-carteles", "Update the package letras-carteles"))])
    tabla("entrega-4/cuotas-impresas.csv", [t(("cuota", "nombre", "valor"), ("fee", "name", "value"))] + [(i, e.nombre(i), v) for i, _, _, v in CUOTAS])
    tabla("entrega-4/operaciones.csv", [t(("numero", "hora", "cuenta", "tipo", "socio", "cuota", "nombre", "meses", "importe", "que_se_supo"),
                                          ("number", "time", "account", "type", "member", "fee", "name", "months", "amount", "what_was_found_out"))]
          + [(o[0], o[1], o[2], t(o[3], {"pago": "payment", "cuota": "fee"}[o[3]]), o[4] or "", o[5], e.nombre(o[5]), o[6] or "", o[7], e.confirmacion(o[0])) for o in e.operaciones])
    (TRABAJO / "entrega-4/copias").mkdir()
    for i, copia in enumerate(COPIAS):
        ruta = TRABAJO / f"entrega-4/copias/{copia}.db"
        with closing(sqlite3.connect(ruta)) as base:
            e.armar_base(base, f"2027-11-{copia[-2:]}T06:00:00Z")
        if i == e.rota:
            ruta.write_bytes(bytes(512) + ruta.read_bytes()[512:])
        ruta.chmod(0o444)
    tabla("decisiones.csv", [("numero", "decision", "por_que")] + [(o[0], "", "") for o in e.operaciones])
    mensajes(4,
             t("[m14] ivan: referencia/ es la configuración que guardé afuera el 2 de marzo. sospechoso/ son esos mismos lugares, sacados de tu imagen. Nadie comparó /usr/bin, /usr/sbin, /boot ni /var.",
               "[m14] ivan: referencia/ is the configuration I saved outside on 2 March. sospechoso/ is those same places, taken from your image. Nobody compared /usr/bin, /usr/sbin, /boot or /var."),
             t("[m15] ivan: En copias/ hay cuatro, de las 06:00 UTC de cada día, y operaciones.csv es el registro. Todo viene de archivo.", "[m15] ivan: copias/ has four, from 06:00 UTC each day, and operaciones.csv is the log. It all comes from archivo."),
             t("[m16] omar: cuotas-impresas.csv es la lista de la pared, del 5 de noviembre.", "[m16] omar: cuotas-impresas.csv is the list on the wall, from 5 November."),
             t("[m17] marta: Quiero abrir mañana a las 12:00 UTC. ¿Qué te falta?", "[m17] marta: I want to open tomorrow at 12:00 UTC. What do you still need?"),
             t("Para completar, en trabajo/: la carpeta reparado/, con lo que Iván pone en el equipo, y decisiones.csv.", "To complete, in trabajo/: the folder reparado/, with what Iván puts on the machine, and decisiones.csv."))


# --- La base.

def ruta_base(nombre):
    nombre = Path(nombre).name.replace(".db", "")
    if nombre not in [*COPIAS, "nueva"]:
        raise Aviso(t(f"«{nombre}» no es una copia. Son {', '.join(COPIAS)}.", f"“{nombre}” isn't a backup. They are {', '.join(COPIAS)}."))
    ruta = TRABAJO / ("nueva.db" if nombre == "nueva" else f"entrega-4/copias/{nombre}.db")
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.name}.", f"I can't find {ruta.name}."))
    return ruta


def abrir(ruta):
    """Solo para leer: mode=ro impide que SQLite la cambie."""
    return sqlite3.connect(f"{ruta.as_uri()}?mode=ro", uri=True)


def ver(nombre):
    ruta = ruta_base(nombre)
    with closing(abrir(ruta)) as base:
        try:
            control = base.execute("PRAGMA integrity_check").fetchone()[0]
            cuotas, pagos = base.execute("SELECT * FROM cuotas ORDER BY id").fetchall(), base.execute("SELECT id, importe FROM pagos ORDER BY id").fetchall()
        except sqlite3.DatabaseError as error:
            print(t(f"{ruta.stem}: no abre. SQLite dice: {error}", f"{ruta.stem}: doesn't open. SQLite says: {error}"))
            return
    print(f"{ruta.stem}: integrity_check: {control}")
    for i, cuota, valor in cuotas:
        print(f"  {i}  {cuota:<12}{valor:>6}")
    print(t(f"  pagos: {len(pagos)}. Total: ", f"  payments: {len(pagos)}. Total: ") + str(sum(p[1] for p in pagos)))
    print(t("  números: ", "  numbers: ") + " ".join(str(p[0]) for p in pagos))


def restaurar(nombre):
    ruta, e = ruta_base(nombre), escena()
    if ruta.stem == "nueva":
        raise Aviso(t("Se restaura desde una copia.", "You restore from a backup."))
    decisiones = comun.leer_decisiones({o[0] for o in e.operaciones})
    with closing(abrir(ruta)) as copia:
        try:
            copia.execute("SELECT count(*) FROM cuotas").fetchone()
        except sqlite3.DatabaseError as error:
            raise Aviso(t(f"{ruta.stem} no abre: {error}. De ahí no se puede restaurar.", f"{ruta.stem} doesn't open: {error}. You can't restore from it."))
        nueva = TRABAJO / "nueva.db"
        nueva.unlink(missing_ok=True)
        with closing(sqlite3.connect(nueva)) as base:
            copia.backup(base)
            print(t(f"nueva.db parte de {ruta.stem}", f"nueva.db starts from {ruta.stem}"))
            for o in e.operaciones:
                if decisiones.get(o[0]) != "cargar":
                    continue
                try:
                    e.aplicar(base, o)
                    print(t(f"  cargada la {o[0]}", f"  loaded {o[0]}"))
                except sqlite3.IntegrityError:
                    print(t(f"  la {o[0]} ya estaba: no se carga dos veces", f"  {o[0]} was already there: it isn't loaded twice"))
            base.commit()
    ver("nueva")


# --- El final.

def mostrar_respuesta():
    estado, cerrado = leer_estado(), TRABAJO / "expediente-cerrado.txt"
    if not cerrado.exists():
        if "4" not in estado["entregas"]:
            raise Aviso(t("Todavía faltan entregas. La respuesta se abre al final.", "There are still deliveries left. The answer is opened at the end."))
        campos = comun.leer_campos("expediente.txt", [*EXPEDIENTE, OPTATIVA])
        faltan = [t(*c) for c in EXPEDIENTE if not campos[c[0]]]
        if faltan:
            raise Aviso(t("Antes completá en trabajo/expediente.txt: ", "First complete in trabajo/expediente.txt: ") + ", ".join(faltan) + t(". «No se sabe» también vale.", ". “It isn't known” is valid too."))
        shutil.copyfile(TRABAJO / "expediente.txt", cerrado)
        cerrado.chmod(0o444)
    tuyo = comun.leer_campos("expediente-cerrado.txt", [*EXPEDIENTE, OPTATIVA])
    guardada = json.loads(zlib.decompress(base64.b64decode(leer(TRABAJO / "respuesta-guardada.txt"))))
    print(t("Tu expediente quedó cerrado en expediente-cerrado.txt. Compará campo por campo.", "Your case file was closed in expediente-cerrado.txt. Compare field by field."))
    for es, en in [*EXPEDIENTE, OPTATIVA]:
        print(f"\n[{t(es, en)}]\n  " + t("vos: ", "you: ") + (tuyo[es] or "—"))
        for renglon in guardada[es]:
            print(f"  = {renglon}")
    hechas = {m: h for m, h in estado["hechas"]}
    cortes = [h for m, h in hechas.items() if m in ("cortar-salida", "aislar", "apagar", "quitar-corriente")]
    print(t("\n[lo que hiciste el 11]", "\n[what you did on the 11th]"))
    print("  " + ", ".join(f"{h[11:16]} {m}" for m, h in estado["hechas"]))
    if "mirar" not in hechas:
        print("  = " + t("No se anotó el proceso ni la conexión: se perdieron al apagar.", "The process and the connection weren't noted: they were lost when it was turned off."))
    elif min(cortes) < hechas["mirar"]:
        print("  = " + t("Se anotó el proceso. La conexión se había cortado antes de mirarla.", "The process was noted. The connection had been cut before it was looked at."))
    else:
        print("  = " + t("El proceso y la conexión se anotaron antes de cortar.", "The process and the connection were noted before cutting."))
    print("  = " + (t("El agente no estaba en pausa a las 13:20 y mandó otro correo: hay uno más para compensar.", "The agent wasn't paused at 13:20 and sent another email: there is one more to compensate.") if siguio(estado)
                    else t("El agente estaba en pausa antes de las 13:20: no dio más pasos.", "The agent was paused before 13:20: it took no more steps.")))


def main(args):
    ordenes = {"preparar": (preparar, (1, 2)), "entrega": (entrega, (1,)), "actuar": (actuar, (0, 1)), "ver": (ver, (1,)), "restaurar": (restaurar, (1,)),
               "hash": (lambda r: print(f"{comun.sha256(r)}  {r}"), (1,)), "respuesta": (mostrar_respuesta, (0,))}
    if not args or args[0] not in ordenes or len(args) - 1 not in ordenes[args[0]][1]:
        sys.exit(__doc__)
    try:
        ordenes[args[0]][0](*args[1:])
    except (Aviso, FileNotFoundError, IsADirectoryError) as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")


if __name__ == "__main__":
    main(sys.argv[1:])
