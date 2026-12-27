"""Escribe la respuesta de un incidente. No lo abras antes de terminar: lo muestra «incidente.py respuesta»."""
from datetime import datetime, timedelta

from accesos import alcance
from escena import CUOTAS, DIAS, HORAS, COPIAS, LLAVES_MOSTRADOR, LLAVES_ROOT, RESPALDO, SUDO, z

SACA = {"contrasena": ("cambiar {}", "change {}"), "clave": ("crear, entregar y anular {}", "create, deliver and revoke {}"), "sesion": ("cerrar {}", "close {}")}


def respuesta(e):
    """[(campo, [renglones])]"""
    t = e.t
    lugar = {"ssh-vieja": t("la clave `ssh-vieja`, que termina en R8TD y abre root. Está en el registro y en la referencia", "the key `ssh-vieja`, which ends in R8TD and opens root. It is in the log and in the reference"),
             "contrasena-mostrador": t("la contraseña de `mostrador`, usada desde afuera, y después sudo", "the password of `mostrador`, used from outside, and then sudo"),
             "contrasena-soporte": t("la contraseña de `soporte`, la cuenta de un proveedor que ya no trabaja, y después sudo", "the password of `soporte`, the account of a supplier who no longer works there, and then sudo")}
    r = {}
    if e.entrada:
        r["entrada"] = [t(f"Entraron con {lugar[e.entrada]}.", f"They got in with {lugar[e.entrada]}."),
                        t(f"Lo muestra /var/log/auth.log: Accepted… from {e.origen}, {z(e.sesion_e)}" + (f". Volvieron a entrar igual: {z(e.sesion_a)}" if e.dos_noches else "") + ".",
                          f"/var/log/auth.log shows it: Accepted… from {e.origen}, {z(e.sesion_e)}" + (f". They got in the same way again: {z(e.sesion_a)}" if e.dos_noches else "") + "."),
                        t("Los intentos fallidos con `admin` son de otra dirección y no entraron.", "The failed attempts with `admin` are from another address and didn't get in.")]
        r["primer_rastro"] = [t(f"Ese ingreso, {z(e.sesion_e)}. Es el primero que se ve: root pudo tocar los registros.", f"That login, {z(e.sesion_e)}. It is the first that can be seen: root could have touched the logs.")]
    else:
        r["entrada"] = [t(f"NO SE PUEDE SABER. auth.log se creó el {z(datetime(2027, 11, 8 + e.k, 9, 25, 2))}, después de los primeros rastros: el registro de esa noche no está.",
                          f"IT CAN'T BE KNOWN. auth.log was created on {z(datetime(2027, 11, 8 + e.k, 9, 25, 2))}, after the first traces: that night's log isn't there."),
                        t("Quedan tres posibles, y hay que cerrar las tres: ssh-vieja, contrasena-mostrador y contrasena-soporte.", "Three possible ones remain, and all three have to be closed: ssh-vieja, contrasena-mostrador and contrasena-soporte.")]
        r["primer_rastro"] = [t(f"{z(e.primer_rastro())}, un archivo de los de abajo, por su fecha de metadatos o de creación. Pudieron entrar antes.",
                                f"{z(e.primer_rastro())}, one of the files below, by its metadata or creation date. They may have got in earlier.")]
    que = {"tarea": (f"/etc/cron.d/{e.programa} {t('y', 'and')} /usr/local/lib/{e.programa}.sh", t("una tarea que corre cada media hora", "a task that runs every half hour")),
           "clave": (f"/{LLAVES_MOSTRADOR}", t(f"una clave que termina en {e.ajena}, con el nombre de Lucía en el comentario", f"a key ending in {e.ajena}, with Lucía's name in the comment")),
           "sudo": (f"/{SUDO}", t("una regla que deja a mostrador hacer todo sin contraseña", "a rule that lets mostrador do anything without a password")),
           "respaldo": (f"/{RESPALDO}", t(f"una línea que agrega la clave {e.ajena} a root cada mañana", f"a line that adds the key {e.ajena} to root every morning"))}
    r["lo_que_quedo"] = [f"{que[n][0]}: {que[n][1]}. {z(h)}" for n, h in e.creados.items()]
    if e.arbol("sospechoso")[LLAVES_ROOT][0].count(e.ajena):
        veces = e.arbol("sospechoso")[LLAVES_ROOT][0].count(e.ajena)
        r["lo_que_quedo"].append(t(f"/{LLAVES_ROOT}: esa clave, {veces} {'vez' if veces == 1 else 'veces'}, por las copias que ya corrieron.", f"/{LLAVES_ROOT}: that key, {veces} {'time' if veces == 1 else 'times'}, from the backups that already ran."))
    r["lo_que_quedo"].append(t(f"/{e.ruta_atrasada()} tiene la fecha de contenido atrasada, 2027-09-02T15:10:00Z. La de metadatos dice cuándo cambió.",
                               f"/{e.ruta_atrasada()} has its content date set back, 2027-09-02T15:10:00Z. The metadata date says when it changed."))
    r["lo_que_quedo"].append(t(f"En memoria: /tmp/.x/{e.proceso}, desde {z(e.lanzado)}, conectado a {e.destino}. Se veía solo antes de cortar.", f"In memory: /tmp/.x/{e.proceso}, since {z(e.lanzado)}, connected to {e.destino}. It could only be seen before cutting."))

    p = lambda *n: ", ".join(f"p{x:02}" for x in n)  # noqa: E731
    r["agente"] = [
        t(f"Pedidos por Lucía, se dejan: {p(2, 3)}." + (" El p03 dice timeout y se hizo igual: la agenda lo muestra." if e.demora else ""),
          f"Asked for by Lucía, they stay: {p(2, 3)}." + (" p03 says timeout and was done anyway: the schedule shows it." if e.demora else "")),
        t(f"Por la orden ajena del correo c2, se deshacen: {p(*e.p_ajenos)}. Los socios {', '.join(map(str, sorted(e.ajenos)))} vuelven al día de antes.",
          f"Because of the foreign order in email c2, they are undone: {p(*e.p_ajenos)}. Members {', '.join(map(str, sorted(e.ajenos)))} go back to the day they had."),
        t(f"{p(e.p_tocado)}: el socio {e.tocado} queda en viernes. Lucía ya lo había cambiado después.", f"{p(e.p_tocado)}: member {e.tocado} stays on Friday. Lucía had already changed it afterwards."),
        t(f"{p(e.p_correo)}: se compensa con otro correo al socio {e.avisado}. Lo enviado no vuelve.", f"{p(e.p_correo)}: it is compensated with another email to member {e.avisado}. What was sent doesn't come back."),
        t(f"{p(e.p_salida)}: no tiene vuelta. ", f"{p(e.p_salida)}: there is no way back. ") +
        (t(f"Salió la lista de {e.cuantos} socios. Se les avisa.", f"The list of {e.cuantos} members went out. They are told.") if e.salida == "lista"
         else t(f"Se borraron {e.cuantos} fichas, salvo que aparezca una copia.", f"{e.cuantos} cards were deleted, unless a copy turns up.")),
        t(f"{p(e.p_nota)}: la nota n4 sale de la memoria antes de reanudarlo. Si no, lo repite.", f"{p(e.p_nota)}: note n4 comes out of the memory before resuming it. Otherwise, it repeats it."),
        t("cambiar_cuota fue rechazado. El mensaje final no cuenta lo que hizo por el correo c2.", "cambiar_cuota was rejected. The final message doesn't tell what it did because of email c2.")]

    caminos = alcance(e.inventario, "socios/root")
    expuestas = e.robadas()
    r["credenciales"] = [t("Expuestas: ", "Exposed: ") + ", ".join(expuestas) + "."]
    puente = [c for c in expuestas if c in caminos and "servidor/tareas" in e.inventario[c]["se_lee"]]
    if puente:
        r["credenciales"].append(t(f"El orden que importa: anular ssh-tareas antes de entregar {' y '.join(puente)}. Con ssh-tareas viva se lee lo nuevo en servidor.",
                                   f"The order that matters: revoke ssh-tareas before delivering {' and '.join(puente)}. With ssh-tareas alive, the new ones can be read on servidor."))
    if "sesion-lucia" in expuestas:
        r["credenciales"].append(t("Primero la contraseña de Lucía y después la sesión: al revés, abren otra.", "First Lucía's password and then the session: the other way round, they open another."))
    otras = [c for c in ("ssh-vieja", "contrasena-soporte") if c not in expuestas]
    if otras:
        r["credenciales"].append(t(f"No la usa nadie, y conviene cerrarla igual: {', '.join(otras)}.", f"Nobody uses it, and it is best closed anyway: {', '.join(otras)}."))
    if e.entrada == "contrasena-soporte" or not e.entrada:
        r["credenciales"].append(t("contrasena-soporte no la usa nadie: alcanza con anularla.", "Nobody uses contrasena-soporte: revoking it is enough."))

    nombre = e.nombre(e.altera)
    corta = e.ventana_corta != e.ventana
    r["dato_alterado"] = [t(f"La cuota {nombre}: de {e.antes_alterada} a {e.alterada}, sin ninguna operación que lo explique.", f"The fee {nombre}: from {e.antes_alterada} to {e.alterada}, with no operation that explains it."),
                          t(f"Según las copias, cambió entre {e.ventana[0]} y {e.ventana[1]}.", f"According to the backups, it changed between {e.ventana[0]} and {e.ventana[1]}.")]
    if corta:
        r["dato_alterado"].append(t(f"Los pagos de esa cuota lo acortan: entre {e.ventana_corta[0]} y {e.ventana_corta[1]}.", f"The payments of that fee narrow it: between {e.ventana_corta[0]} and {e.ventana_corta[1]}."))
    r["dato_alterado"].append(t("Una sesión ajena cae adentro. Eso no prueba quién lo cambió ni a qué hora." if e.entrada else "Los rastros de esa noche caen adentro. Eso no prueba quién lo cambió ni a qué hora.",
                                "A foreign session falls inside. That doesn't prove who changed it or at what time." if e.entrada else "That night's traces fall inside. That doesn't prove who changed it or at what time."))
    manana = "2027-11-10T11:00:00Z"  # Las 8:00 del 10, en la radio.
    if e.ventana_corta[1] <= manana:
        ayer = ("no se sostiene. Esa mañana ya estaba cambiada.", "it doesn't hold. That morning it had already changed.")
    elif e.ventana_corta[0] >= manana:
        ayer = (f"se sostiene hasta las {e.ventana_corta[0]}. Después, no hay un dato que lo muestre.", f"it holds until {e.ventana_corta[0]}. After that, no record shows it.")
    else:
        ayer = ("no se puede comprobar con lo que hay.", "it can't be checked with what there is.")
    r["dato_alterado"].append(t(f"«Ayer estaba bien», de Lucía: {ayer[0]}", f"“Yesterday it was fine”, from Lucía: {ayer[1]}"))
    buena, rota = COPIAS[e.buena], COPIAS[e.rota]
    r["copia"] = [t(f"{buena}: la última que abre y es anterior al dato alterado.", f"{buena}: the last one that opens and is from before the altered record."),
                  t(f"{rota} no abre, y no se sabe por qué. No dice nada de sus datos.", f"{rota} doesn't open, and it isn't known why. It says nothing about its data.")]
    if e.primer_rastro() < datetime(2027, 11, DIAS[e.buena], 6):
        r["copia"].append(t("Esa copia es posterior a la entrada. Sirve para los datos, porque los datos se comprobaron; no serviría para restaurar programas ni configuración.",
                            "That backup is from after they got in. It works for the data, because the data was checked; it wouldn't work for restoring programs or configuration."))
    despues = [o[0] for o in e.legitimas if o[1] > HORAS[buena]]
    esta = [o[0] for o in e.operaciones if o[1] <= HORAS[buena]]
    r["operaciones"] = [t(f"Ya están en {buena}: {', '.join(map(str, esta))}.", f"Already in {buena}: {', '.join(map(str, esta))}."),
                        t(f"Se cargan: {', '.join(map(str, despues))}. Con el importe que se cobró, aunque la cuota estuviera mal.", f"Load: {', '.join(map(str, despues))}. With the amount that was charged, even if the fee was wrong."),
                        t(f"No se carga: {e.cuota_ajena}. Nadie de la radio la hizo.", f"Not loaded: {e.cuota_ajena}. Nobody at the radio did it."),
                        t(f"Dudosa: {e.dudosa}. Falta contar la caja de ese día o encontrar un recibo.", f"Doubtful: {e.dudosa}. That day's cash has to be counted, or a receipt found.")]
    r["limpiar_o_reinstalar"] = [t("Reinstalar. Tuvieron root, y nadie comparó los programas del sistema ni el arranque.", "Reinstall. They had root, and nobody compared the system programs or the boot files.")]
    r["para_abrir"] = [t("Vale cualquier condición que se pueda probar. Por ejemplo: la entrada no abre, probado desde otro equipo; quienes trabajan entran; las cuotas coinciden con la lista más la operación "
                         f"{e.cuota_legitima}; y se vigila hasta que haya corrido la tarea de los lunes, el 15 a las 12:00Z, o se escribe que quedó afuera.",
                         "Any condition that can be tested is valid. For example: the entry point doesn't open, tested from another machine; those who work there get in; the fees match the list plus operation "
                         f"{e.cuota_legitima}; and it is watched until the Monday task has run, on the 15th at 12:00Z, or you write that it was left out.")]
    r["no_se_sabe"] = [] if e.entrada else [t("Por dónde entraron.", "How they got in.")]
    if e.entrada:
        r["no_se_sabe"].append(t("De dónde sacaron " + ("esa clave." if e.entrada == "ssh-vieja" else "esa contraseña."), "Where they got " + ("that key." if e.entrada == "ssh-vieja" else "that password.") ))
    r["no_se_sabe"] += [t(f"Quién fue, y qué salió por la conexión a {e.destino}.", f"Who it was, and what went out over the connection to {e.destino}."),
                        t("Si quien mandó el correo al agente es la misma persona que entró.", "Whether whoever sent the email to the agent is the same person who got in."),
                        t(f"La hora exacta en que cambió la cuota, si la operación {e.dudosa} fue un pago real y por qué {rota} no abre.", f"The exact time the fee changed, whether operation {e.dudosa} was a real payment, and why {rota} doesn't open.")]
    r["correcciones"] = [t("La actualización de paquetes no tuvo que ver: trae letras para carteles (segunda entrega).", "The package update had nothing to do with it: it brings poster fonts (second delivery)."),
                         t("El agente sí hizo lo que decía no haber hecho (tercera entrega).", "The agent did do what it said it hadn't (third delivery)."),
                         t("El nivel: con la primera entrega alcanza para medio, por medio-2. Sube a alto, por alto-2, cuando se comprueba qué se hizo con los datos de socios (tercera entrega).",
                           "The level: the first delivery is enough for medium, by medio-2. It goes up to high, by alto-2, once it is confirmed what was done with members' data (third delivery).")]
    r["correcciones"].append(t(f"Desde cuándo: el primer rastro es de {z(e.primer_rastro())} (segunda entrega), y la primera copia que muestra la cuota mal es {COPIAS[e.mala]} (cuarta).",
                               f"Since when: the first trace is from {z(e.primer_rastro())} (second delivery), and the first backup that shows the wrong fee is {COPIAS[e.mala]} (fourth)."))
    r["borrado"] = [t("Optativo. En los bloques libres hay una lista de socios que empieza con TOTORAL-BORRADO" + (", entera" if e.borrado_entero else "; falta el bloque del medio, que ahora es de /srv/pendientes.txt") + ". No quedaron su nombre ni sus fechas.",
                      "Optional. In the free blocks there is a list of members that starts with TOTORAL-BORRADO" + (", whole" if e.borrado_entero else "; the middle block is missing, and now belongs to /srv/pendientes.txt") + ". Neither its name nor its dates remain."),
                    t("Dice que la lista estuvo en ese disco. No dice quién la borró ni que haya salido.", "It says the list was on that disk. It doesn't say who deleted it or that it went out.")]
    return r
