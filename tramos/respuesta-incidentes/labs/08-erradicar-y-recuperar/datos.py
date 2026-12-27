"""Los dos árboles de archivos, las copias y los registros. Todo es inventado. Tiene la escena completa: miralo al terminar.

Para tu proyecto: copiá este archivo, cambiá los datos y dejá armar() como está.
"""
import csv
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

# Las claves de SSH son textos de ejemplo: no sirven para entrar en ningún lado.
CLAVES = {"W3PN": "ivan@notebook-vieja", "2B6H": "ivan@notebook-ivan", "4F8T": "lucia@notebook", "7Q2M": "lucia@escritorio", "K9XD": "lucia@notebook"}


def clave(fin):
    return f"ssh-ed25519 EJEMPLO-CLAVE-{fin} {CLAVES[fin]}"


LLAVES_ROOT, LLAVES_LUCIA = "root/.ssh/authorized_keys", "home/lucia/.ssh/authorized_keys"
CONF, SUDO = "etc/tienda.conf", "etc/sudoers.d/tienda"
RESPALDO, REPORTE, SINCRONIZAR = "usr/local/bin/respaldo.sh", "usr/local/bin/reporte-semanal.sh", "usr/local/lib/sincronizar.sh"
T_RESPALDO, T_REPORTE, T_AVISO, T_SINCRONIZAR = (f"etc/cron.d/{n}" for n in ("respaldo", "reporte-semanal", "aviso-viejo", "sincronizar"))
REINICIAR, RECARGAR = "/usr/bin/systemctl restart tienda", "/usr/bin/systemctl reload tienda"
LINEA_AJENA = f"echo '{clave('K9XD')}' >> /root/.ssh/authorized_keys"


def respaldo(dias, extra=""):
    return f"""#!/bin/sh
set -eu
dia=$(date -u +%d)
sqlite3 /srv/tienda/tienda.db ".backup /srv/copias/copia-$dia.db"
{extra}find /srv/copias -name 'copia-*.db' -mtime +{dias} -delete
"""


# {archivo: (contenido, fecha de contenido)}. Las horas van en UTC.
REFERENCIA = {
    "etc/hostname": ("tienda\n", "2027-03-02 13:00:00"),
    "etc/ssh/sshd_config": ("PasswordAuthentication no\nPermitRootLogin prohibit-password\n", "2027-03-02 13:05:00"),
    CONF: ("nombre = Tienda de la radio\navisos_a = lucia\n", "2027-03-02 13:20:00"),
    SUDO: (f"lucia ALL=(root) {REINICIAR}\n", "2027-03-02 13:25:00"),
    T_RESPALDO: (f"0 6 * * * root /{RESPALDO}\n", "2027-03-02 13:30:00"),
    T_AVISO: ("0 12 * * * tienda logger 'Hora de abrir la tienda'\n", "2027-03-02 13:31:00"),
    RESPALDO: (respaldo(5), "2027-03-02 13:30:00"),
    LLAVES_ROOT: (clave("W3PN") + "\n" + clave("2B6H") + "\n", "2027-03-02 13:10:00"),
    LLAVES_LUCIA: (clave("4F8T") + "\n", "2027-03-02 13:12:00"),
}
# Lo que explica la lista de trabajos. Con None, el archivo se borró.
LEGITIMOS = {
    CONF: ("nombre = Tienda de la radio\navisos_a = lucia, omar\n", "2027-05-12 14:00:00"),
    RESPALDO: (respaldo(7), "2027-05-20 15:10:00"),
    REPORTE: ("#!/bin/sh\nset -eu\nsqlite3 /srv/tienda/tienda.db 'SELECT count(*) FROM ventas' > /srv/tienda/reporte.txt\n", "2027-06-03 16:00:00"),
    T_REPORTE: (f"0 11 * * 1 tienda /{REPORTE}\n", "2027-06-03 16:05:00"),
    LLAVES_LUCIA: (clave("4F8T") + "\n" + clave("7Q2M") + "\n", "2027-06-28 12:30:00"),
    T_AVISO: None,
    SUDO: (f"lucia ALL=(root) {REINICIAR}, {RECARGAR}\n", "2027-07-22 18:40:00"),
}
# Lo que dejó quien entró, encima de lo anterior.
AJENOS = {
    SUDO: (f"lucia ALL=(root) {REINICIAR}, {RECARGAR}\nlucia ALL=(ALL) NOPASSWD: ALL\n", "2027-08-14 22:46:30"),
    SINCRONIZAR: ("# TOTORAL-RASTRO\n# Texto inofensivo de la practica. No es un programa y no hace nada.\n"
                  "# En el caso, ocupa el lugar de un programa que nadie de la radio reconoce.\n", "2027-08-14 22:49:05"),
    T_SINCRONIZAR: (f"*/30 * * * * root /{SINCRONIZAR}\n", "2027-08-14 22:49:40"),
    LLAVES_LUCIA: (clave("4F8T") + "\n" + clave("7Q2M") + "\n" + clave("K9XD") + "\n", "2027-08-14 22:52:41"),
    RESPALDO: (respaldo(7, LINEA_AJENA + "\n"), "2027-05-20 15:10:00"),  # La fecha de contenido está atrasada.
    # Ese script corrió tres noches antes de que se aislara el equipo.
    LLAVES_ROOT: (clave("W3PN") + "\n" + clave("2B6H") + "\n" + (clave("K9XD") + "\n") * 3, "2027-08-17 06:00:01"),
}
ATRASADO = "2027-08-14 22:55:18"  # Su fecha de metadatos.


def juntar(*capas):
    arbol = {}
    for capa in capas:
        arbol.update(capa)
    return {ruta: datos for ruta, datos in sorted(arbol.items()) if datos}


DEBIDO, SOSPECHOSO = juntar(REFERENCIA, LEGITIMOS), juntar(REFERENCIA, LEGITIMOS, AJENOS)
# A qué trabajo corresponde cada cambio de cada archivo. None: a ninguno.
CAMBIOS = {CONF: {"T-31"}, RESPALDO: {"T-33", None}, REPORTE: {"T-34"}, T_REPORTE: {"T-34"}, LLAVES_LUCIA: {"T-36", None}, T_AVISO: {"T-38"},
           SUDO: {"T-39", None}, SINCRONIZAR: {None}, T_SINCRONIZAR: {None}, LLAVES_ROOT: {None}}

TRABAJOS = [("trabajo,fecha,quien,que", "job,date,who,what"),
            ("T-31,2027-05-12,Iván,Los avisos de la tienda llegan también a Omar", "T-31,2027-05-12,Iván,The shop's notices also go to Omar"),
            ("T-33,2027-05-20,Iván,respaldo.sh conserva las copias de siete días en lugar de cinco", "T-33,2027-05-20,Iván,respaldo.sh keeps seven days of backups instead of five"),
            ("T-34,2027-06-03,Iván,Reporte de ventas de los lunes: programa y tarea programada", "T-34,2027-06-03,Iván,Monday sales report: program and scheduled task"),
            ("T-35,2027-06-10,Iván,Actualizar los paquetes de Debian", "T-35,2027-06-10,Iván,Update the Debian packages"),
            ("T-36,2027-06-28,Iván,Agregar la clave de la computadora de escritorio de Lucía. Termina en 7Q2M", "T-36,2027-06-28,Iván,Add the key for Lucía's desktop computer. It ends in 7Q2M"),
            ("T-38,2027-07-15,Iván,Borrar la tarea aviso-viejo", "T-38,2027-07-15,Iván,Delete the task aviso-viejo"),
            ("T-39,2027-07-22,Iván,Lucía puede recargar la tienda además de reiniciarla", "T-39,2027-07-22,Iván,Lucía can reload the shop as well as restart it")]
ALCANCE = ("""Lo que está en referencia/ y en sospechoso/, y se puede comparar:
  /etc, /usr/local, /root/.ssh y /home

Lo que no está, y nadie miró:
  los programas del sistema, en /usr/bin, /usr/sbin y /usr/lib
  el arranque y el kernel, en /boot
  /var y /tmp
  los dueños y los permisos de cada archivo
  lo que había en la memoria: el equipo ya se apagó
""", """What is in referencia/ and in sospechoso/, and can be compared:
  /etc, /usr/local, /root/.ssh and /home

What isn't there, and nobody looked at:
  the system programs, in /usr/bin, /usr/sbin and /usr/lib
  the boot files and the kernel, in /boot
  /var and /tmp
  the owner and permissions of each file
  what was in memory: the machine has already been turned off
""")
LINEA = [("numero,hora,hecho,fuente,se_deduce,falta", "number,time,fact,source,deduced,missing"),
         ("1,2027-08-14T22:40:12Z,Entra root desde 203.0.113.80 con la clave que termina en W3PN,registro de ingresos,Es el primer ingreso ajeno que se ve. Nadie de la radio entró esa noche,Quién era y de dónde sacó la clave",
          "1,2027-08-14T22:40:12Z,root logs in from 203.0.113.80 with the key ending in W3PN,login log,It is the first foreign login that can be seen. Nobody from the radio logged in that night,Who it was and where the key came from"),
         ("2,2027-08-14T23:31:40Z,Se cierra esa sesión,registro de ingresos,Duró 51 minutos con permisos de root,Todo lo que hizo",
          "2,2027-08-14T23:31:40Z,That session closes,login log,It lasted 51 minutes with root permissions,Everything it did"),
         ("3,2027-08-16T02:05:33Z,Entra root otra vez con la misma clave y desde la misma dirección,registro de ingresos,La clave seguía sirviendo,Si hubo otros ingresos: root puede cambiar ese registro",
          "3,2027-08-16T02:05:33Z,root logs in again with the same key and from the same address,login log,The key still worked,Whether there were other logins: root can change that log"),
         ("4,2027-08-16T02:31:02Z,Se cierra esa sesión,registro de ingresos,,Todo lo que hizo", "4,2027-08-16T02:31:02Z,That session closes,login log,,Everything it did"),
         ("5,2027-08-17T13:05:00Z,Iván aísla tienda. Después copia su disco y la apaga,bitácora,,", "5,2027-08-17T13:05:00Z,Iván isolates tienda. Then copies its disk and turns it off,incident log,,")]
CREDENCIALES = [("credencial,que_abre,expuesta,estado", "credential,opens,exposed,status"),
                ("ssh-notebook-vieja (termina en W3PN),tienda/root,si: la notebook se regaló en marzo sin borrar el disco,FALTA ANULAR. Nadie de la radio la usa", "ssh-notebook-vieja (ends in W3PN),tienda/root,yes: the laptop was given away in March without wiping the disk,STILL TO BE REVOKED. Nobody at the radio uses it"),
                ("ssh-ivan (termina en 2B6H),tienda/root,no: está solo en notebook-ivan,sigue igual", "ssh-ivan (ends in 2B6H),tienda/root,no: it is only on notebook-ivan,stays the same"),
                ("ssh-lucia (terminan en 4F8T y 7Q2M),tienda/lucia,no: cada una está solo en su equipo,siguen iguales", "ssh-lucia (they end in 4F8T and 7Q2M),tienda/lucia,no: each one is only on its own machine,stay the same"),
                ("contrasena-lucia,el panel de la tienda,si: se leía en tienda,cambiada el 17 a las 15:00Z con las sesiones cerradas", "contrasena-lucia,the shop's panel,yes: it could be read on tienda,changed on the 17th at 15:00Z with the sessions closed"),
                ("token-pagos,el servicio de cobros,si: se leía en tienda,cambiado el 17 a las 15:20Z", "token-pagos,the payment service,yes: it could be read on tienda,changed on the 17th at 15:20Z")]

PRODUCTOS = [(1, "Remera", 18000), (2, "Bolsa de tela", 8000), (3, "Cuaderno", 5000), (4, "Taza", 6000), (5, "Disco de coplas", 12000), (6, "Calco", 900)]
VENTAS = [(97, "2027-08-10T15:00:00Z", 1, 1, 18000), (98, "2027-08-11T13:40:00Z", 2, 1, 8000), (99, "2027-08-11T18:15:00Z", 3, 1, 5000), (100, "2027-08-12T17:20:00Z", 5, 1, 12000)]
# numero, hora, cuenta, tipo, producto, cantidad, precio, y el nombre si es un producto nuevo
OPERACIONES = [
    (101, "2027-08-13T14:10:00Z", "lucia", "venta", 1, 1, 18000), (102, "2027-08-13T19:30:00Z", "omar", "venta", 3, 2, 5000),
    (103, "2027-08-14T05:50:00Z", "pagina", "venta", 6, 10, 900), (104, "2027-08-14T13:20:00Z", "lucia", "venta", 2, 2, 8000),
    (105, "2027-08-14T16:45:00Z", "lucia", "precio", 3, None, 5500), (106, "2027-08-14T18:05:00Z", "omar", "venta", 3, 4, 5500),
    (107, "2027-08-14T23:05:00Z", "lucia", "venta", 1, 3, 18000), (108, "2027-08-15T14:30:00Z", "pagina", "venta", 4, 2, 600),
    (109, "2027-08-15T20:10:00Z", "omar", "venta", 5, 1, 12000), (110, "2027-08-16T02:15:00Z", "lucia", "precio", 5, None, 1200),
    (111, "2027-08-16T11:00:00Z", "lucia", "alta", 7, None, 9500, "Gorra"), (112, "2027-08-16T15:25:00Z", "pagina", "venta", 5, 2, 1200),
    (113, "2027-08-16T17:40:00Z", "omar", "venta", 7, 1, 9500), (114, "2027-08-17T12:10:00Z", "lucia", "venta", 2, 1, 8000),
]
YA_ESTAN, DUDOSA, AJENA = {101, 102, 103}, 107, 110
LEGITIMAS = {n for n, *_ in OPERACIONES} - YA_ESTAN - {DUDOSA, AJENA}
# Los cambios que alguien hizo directo en la base, sin pasar por el registro: (hora, producto, precio)
DIRECTOS = [("2027-08-14T23:20:00Z", 4, 600), ("2027-08-16T02:22:00Z", 1, 1800)]
COPIAS = {f"copia-{d}": f"2027-08-{d}T06:00:00Z" for d in (14, 15, 16, 17)}
ROTA = "copia-16"
CONFIRMACIONES = {
    101: ("El servicio de cobros: pago recibido", "The payment service: payment received"), 104: ("El servicio de cobros: pago recibido", "The payment service: payment received"),
    105: ("Lucía: lo cambié yo", "Lucía: I changed it"),
    107: ("El servicio de cobros no tiene ese pago. Pudo ser en efectivo: la caja de ese día no se contó. Lucía no se acuerda", "The payment service doesn't have that payment. It may have been cash: that day's till wasn't counted. Lucía doesn't remember"),
    110: ("Lucía: no fui yo. El panel la registró desde 203.0.113.80", "Lucía: it wasn't me. The panel recorded it from 203.0.113.80"), 111: ("Lucía: la agregué yo", "Lucía: I added it"),
    114: ("El servicio de cobros: pago recibido", "The payment service: payment received"),
}

INFORME = [("entrada", "entry"), ("no_se_miro", "not_looked_at"), ("radio", "radio"), ("club", "club"),
           ("dudosa", "doubtful"), ("para_abrir", "to_open"), ("vuelvo_atras_si", "go_back_if"), ("se_vigila_hasta", "watch_until")]
COLUMNAS_CAMBIOS = [("archivo", "que_cambio", "trabajo", "por_que"), ("file", "what_changed", "job", "why")]
COLUMNAS_COPIAS = [("copia", "abre", "integridad", "dato_alterado", "sirve"), ("backup", "opens", "integrity", "altered_data", "usable")]
COLUMNAS_DECISIONES = [("numero", "decision", "por_que"), ("number", "decision", "why")]
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]


def aplicar(base, operacion):
    """Vuelve a hacer una operación del registro en una base abierta."""
    numero, hora, _, tipo, producto, cantidad, precio, *nombre = operacion
    if tipo == "venta":
        base.execute("INSERT INTO ventas VALUES (?, ?, ?, ?, ?)", (numero, hora, producto, cantidad, precio))
    elif tipo == "alta":
        base.execute("INSERT INTO productos VALUES (?, ?, ?)", (producto, nombre[0], precio))
    else:
        base.execute("UPDATE productos SET precio = ? WHERE id = ?", (precio, producto))


def armar_copias(carpeta):
    hechos = sorted([(o[1], o) for o in OPERACIONES] + [(h, (p, precio)) for h, p, precio in DIRECTOS], key=lambda x: x[0])
    for nombre, momento in COPIAS.items():
        with closing(sqlite3.connect(carpeta / f"{nombre}.db")) as base:
            base.execute("CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, precio INTEGER NOT NULL)")
            base.execute("CREATE TABLE ventas (id INTEGER PRIMARY KEY, hora TEXT NOT NULL, producto INTEGER NOT NULL, cantidad INTEGER NOT NULL, precio INTEGER NOT NULL)")
            base.executemany("INSERT INTO productos VALUES (?, ?, ?)", PRODUCTOS)
            base.executemany("INSERT INTO ventas VALUES (?, ?, ?, ?, ?)", VENTAS)
            for hora, hecho in hechos:
                if hora < momento and len(hecho) == 2:
                    base.execute("UPDATE productos SET precio = ? WHERE id = ?", (hecho[1], hecho[0]))
                elif hora < momento:
                    aplicar(base, hecho)
            base.commit()
    rota = carpeta / f"{ROTA}.db"
    rota.write_bytes(bytes(512) + rota.read_bytes()[512:])  # Sin su comienzo, SQLite no la reconoce.


def armar_arbol(raiz, arbol):
    for ruta, (contenido, fecha) in arbol.items():
        archivo = raiz / ruta
        archivo.parent.mkdir(parents=True, exist_ok=True)
        archivo.write_bytes(contenido.encode())
        segundos = datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp()
        os.utime(archivo, (segundos, segundos))


def armar(trabajo, en=False):
    """Crea todo lo que recibe quien hace la práctica."""
    i = 1 if en else 0
    caso = trabajo / "caso"
    (trabajo / "copias").mkdir(parents=True)
    caso.mkdir()
    armar_arbol(trabajo / "referencia", REFERENCIA)
    armar_arbol(trabajo / "sospechoso", SOSPECHOSO)
    armar_copias(trabajo / "copias")

    def poner(nombre, texto):
        (trabajo / nombre).write_bytes(texto.encode())

    def tabla(nombre, filas):
        with open(caso / nombre, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(filas)

    poner("idioma.txt", ("es", "en")[i] + "\n")
    poner("caso/alcance.txt", ALCANCE[i])
    for nombre, filas in (("trabajos.csv", TRABAJOS), ("linea-de-tiempo.csv", LINEA), ("credenciales.csv", CREDENCIALES)):
        poner(f"caso/{nombre}", "\n".join(f[i] for f in filas) + "\n")
    iso = lambda fecha: fecha.replace(" ", "T") + "Z"  # noqa: E731
    tabla("fechas.csv", [(("archivo", "contenido", "metadatos"), ("file", "content", "metadata"))[i]] +
          [("/" + ruta, iso(fecha), iso(ATRASADO if ruta == RESPALDO else fecha)) for ruta, (_, fecha) in SOSPECHOSO.items()])
    nombres = {p: n for p, n, _ in PRODUCTOS}
    nombres.update({o[4]: o[7] for o in OPERACIONES if len(o) > 7})
    tabla("lista-de-precios.csv", [(("producto", "nombre", "precio"), ("product", "name", "price"))[i]] + PRODUCTOS)
    tipos = {"venta": "sale", "precio": "price", "alta": "new"} if en else {}
    pago = ("El servicio de cobros: pago recibido", "The payment service: payment received")
    tabla("operaciones.csv", [(("numero", "hora", "cuenta", "tipo", "producto", "nombre", "cantidad", "precio"), ("number", "time", "account", "type", "product", "name", "quantity", "price"))[i]] +
          [(o[0], o[1], o[2], tipos.get(o[3], o[3]), o[4], nombres[o[4]], "" if o[5] is None else o[5], o[6]) for o in OPERACIONES])
    tabla("confirmaciones.csv", [(("numero", "que_se_supo"), ("number", "what_was_found_out"))[i]] + [(o[0], CONFIRMACIONES.get(o[0], pago)[i]) for o in OPERACIONES])

    poner("cambios.csv", ",".join(COLUMNAS_CAMBIOS[i]) + "\n")
    poner("copias.csv", ",".join(COLUMNAS_COPIAS[i]) + "\n" + "".join(f"{c},,,,\n" for c in COPIAS))
    poner("decisiones.csv", ",".join(COLUMNAS_DECISIONES[i]) + "\n" + "".join(f"{o[0]},,\n" for o in OPERACIONES))
    poner("bitacora.csv", ",".join(COLUMNAS) + "\n")
    poner("informe.txt", "".join(f"{campo[i]}:\n" for campo in INFORME))
