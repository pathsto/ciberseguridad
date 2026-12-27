"""Los cinco casos, inventados, y lo que el simulador supone de cada uno. Tiene las respuestas: abrilo después de terminar."""

# Qué rastros se lleva cada medida en el simulador.
SE_LLEVA = {
    "pausar": set(),
    "suspender": {"sesiones"},
    "cortar": {"conexiones"},
    "aislar": {"conexiones", "sesiones"},
    "apagar": {"conexiones", "sesiones", "procesos", "tmp"},
    "quitar": {"conexiones", "sesiones", "procesos", "tmp", "registro"},
}

TODO = {"aislar", "apagar", "quitar"}

# frena: las medidas que paran el daño. repara: si lo que ya pasó se puede deshacer; None si no hay daño en curso.
# rastros: los que hay. solos: turno al final del cual un rastro se va solo. afuera: los que tienen otra copia.
# trabajo: (qué queda parado, medidas que lo paran).
CASOS = {
    1: {
        "titulo": ("La copia que sigue saliendo", "The copy that keeps going out"),
        "inicio": "2027-06-14T13:00",
        "frena": {"cortar"} | TODO,
        "repara": False,
        "danio": (30, 20, "grabaciones copiadas afuera", "recordings copied outside"),
        "rastros": {"conexiones", "procesos", "tmp", "registro"},
        "solos": {},
        "afuera": set(),
        "autoriza": ["marta"],
        "trabajo": [("la publicación de la grilla en la página", "publishing the schedule on the web page", {"pausar", "cortar"} | TODO),
                    ("Iván, con su cuenta", "Iván, with his account", {"suspender"}),
                    ("Lucía, que consulta la grilla", "Lucía, who looks up the schedule", TODO)],
        "preguntas": [("conexiones", "¿A qué dirección salía la copia?", "What address was the copy going to?"),
                      ("procesos", "¿Qué programa era y con qué comando empezó?", "What program was it and what command did it start with?"),
                      ("tmp", "¿Qué grabaciones tenía en la lista para mandar?", "Which recordings did it have on its list to send?"),
                      ("registro", "¿Qué se anotó en los últimos minutos?", "What was noted in the last few minutes?")],
        "texto": ("""En `grilla`, un programa que nadie reconoce manda a internet las entrevistas sin emitir. Hay 240 en la carpeta y ya salieron 30; salen unas 20 cada diez minutos. En varias habla gente que pidió que no se supiera quién es.
¿Se repara? No: lo que salió no vuelve.
El programa lo inició la cuenta `ivan`, y ya no necesita esa cuenta para seguir. Tiene abierta una conexión que empezó él. El router de la radio no guarda registro de conexiones. En `/tmp`, que vive en memoria, el programa deja la lista de lo que va a mandar.
`grilla` también publica la grilla en la página, que está afuera; lo hace `asistente-programacion`. Lucía la consulta desde su computadora, por la red de la radio.
Autoriza: Marta, que está en la radio y contesta enseguida.""",
                  """On `grilla` (schedule), a program nobody recognises is sending unaired interviews to the internet. There are 240 in the folder and 30 have already gone; about 20 go every ten minutes. In several of them, the people speaking asked not to be identified.
Can it be repaired? No: what went out doesn't come back.
The program was started by the account `ivan`, and it no longer needs that account to go on. It has a connection open that it started itself. The radio's router keeps no record of connections. In `/tmp`, which lives in memory, the program leaves the list of what it is going to send.
`grilla` also publishes the schedule on the web page, which is outside; `asistente-programacion` does that. Lucía looks it up from her computer, over the radio's network.
Who authorises: Marta, who is at the radio and answers straight away."""),
    },
    2: {
        "titulo": ("La misma cuenta, desde dos lugares", "The same account, from two places"),
        "inicio": "2027-06-15T15:00",
        "frena": {"suspender"} | TODO,
        "repara": True,
        "danio": (4, 2, "horarios cambiados en el borrador", "programme times changed in the draft"),
        "rastros": {"sesiones", "registro"},
        "solos": {},
        "afuera": set(),
        "autoriza": ["marta", "ivan"],
        "trabajo": [("Lucía, que carga la grilla de la semana que viene", "Lucía, who enters next week's schedule", {"suspender"} | TODO),
                    ("la grilla automática de la tarde", "the automatic afternoon schedule", {"pausar"} | TODO),
                    ("quienes miran la página", "the people who look at the web page", TODO)],
        "preguntas": [("sesiones", "¿Desde qué dirección se usaba la otra sesión, y desde qué hora?", "What address was the other session used from, and since when?"),
                      ("disco", "¿Qué horarios cambió?", "Which programme times did it change?"),
                      ("registro", "¿Qué se anotó en los últimos minutos?", "What was noted in the last few minutes?")],
        "texto": ("""En el panel del equipo `pagina`, la cuenta `lucia` tiene dos sesiones abiertas. Una es la de Lucía, que está en la radio. La otra viene de una dirección de internet que nadie conoce.
La segunda cambia horarios en el borrador de la semana que viene: ya van 4, y son 2 más cada diez minutos.
¿Se repara? Sí: el borrador no se publicó, y el panel guarda cada versión anterior y vuelve a ella con un botón. Esa cuenta no puede hacer otra cosa: no publica ni ve datos de oyentes.
El panel anota en el disco cada cambio. La dirección de una sesión la muestra solo mientras está abierta.
`pagina` también muestra la página al público, y `asistente-programacion` arma ahí la grilla de la tarde.
Autoriza: Marta o Iván. Lucía no, porque es su cuenta.""",
                  """In the panel of the machine `pagina` (web page), the account `lucia` has two sessions open. One is Lucía's, who is at the radio. The other comes from an internet address nobody knows.
The second one is changing programme times in next week's draft: 4 so far, and 2 more every ten minutes.
Can it be repaired? Yes: the draft hasn't been published, and the panel keeps every earlier version and goes back to it with a button. That account can't do anything else: it doesn't publish or see listeners' data.
The panel notes every change on the disk. It shows a session's address only while the session is open.
`pagina` also shows the web page to the public, and `asistente-programacion` builds the afternoon schedule there.
Who authorises: Marta or Iván. Not Lucía, because it is her account."""),
    },
    3: {
        "titulo": ("El taller es el sábado, y el correo dice hoy", "The workshop is on Saturday, and the email says today"),
        "inicio": "2027-06-16T18:00",
        "frena": {"pausar", "suspender", "cortar"} | TODO,
        "repara": False,
        "danio": (60, 20, "correos equivocados", "wrong emails"),
        "rastros": {"procesos", "tmp", "registro"},
        "solos": {},
        "afuera": set(),
        "autoriza": ["ivan", "marta"],
        "trabajo": [("la grilla de mañana, que arma el agente", "tomorrow's schedule, which the agent builds", {"pausar", "cortar"} | TODO),
                    ("Lucía, que contesta con la cuenta `avisos`", "Lucía, who replies with the account `avisos`", {"suspender"}),
                    ("Lucía, que consulta la grilla", "Lucía, who looks up the schedule", TODO)],
        "preguntas": [("procesos", "¿Qué instrucción y qué datos estaba usando el agente?", "What instruction and what data was the agent using?"),
                      ("tmp", "¿A quiénes les iba a escribir ahora?", "Who was it about to write to?"),
                      ("disco", "¿A quiénes ya les escribió?", "Who has it already written to?"),
                      ("registro", "¿Qué se anotó en los últimos minutos?", "What was noted in the last few minutes?")],
        "texto": ("""`asistente-programacion`, que corre en `grilla`, está avisando a 180 personas que el taller de radio es hoy a las 19:00 UTC. Es el sábado. Ya mandó 60 correos y manda 20 más cada diez minutos.
¿Se repara? No: quien lo lee sale para la radio. Un segundo correo puede avisarle, pero llega después.
El agente usa la cuenta `avisos`, la misma con la que Lucía contesta a los inscriptos desde su computadora. En su memoria tiene la instrucción y los datos con los que trabaja; en `/tmp`, que vive en memoria, la lista de a quiénes les falta escribir. El correo guarda en otro equipo cada mensaje mandado.
En la radio, pausar al agente lo deja quieto con lo que tenía en la memoria. También arma ahí la grilla de mañana, que Lucía consulta por la red de la radio.
Autoriza: Iván puede pausar al agente sin preguntar; Marta lo dejó escrito el mes pasado. Para lo demás decide Marta y, como está al aire y no contesta, Iván.""",
                  """`asistente-programacion`, which runs on `grilla`, is telling 180 people that the radio workshop is today at 19:00 UTC. It is on Saturday. It has already sent 60 emails and sends 20 more every ten minutes.
Can it be repaired? No: whoever reads it sets off for the radio. A second email can tell them, but it arrives later.
The agent uses the account `avisos` (notices), the same one Lucía uses from her computer to reply to people who signed up. In its memory it has the instruction and the data it is working with; in `/tmp`, which lives in memory, the list of who is still to be written to. The mail service keeps every sent message on another machine.
At the radio, pausing the agent leaves it still, with whatever it had in memory. It also builds tomorrow's schedule there, which Lucía looks up over the radio's network.
Who authorises: Iván can pause the agent without asking; Marta left that in writing last month. For anything else Marta decides and, as she is on air and doesn't answer, Iván."""),
    },
    4: {
        "titulo": ("El equipo de los turnos", "The appointments machine"),
        "inicio": "2027-06-17T11:00",
        "frena": {"cortar"} | TODO,
        "repara": False,
        "danio": (45, 15, "fichas copiadas afuera", "patient files copied outside"),
        "rastros": {"conexiones", "procesos", "tmp", "registro"},
        "solos": {},
        "afuera": {"conexiones"},
        "autoriza": ["norma"],
        "trabajo": [("los recordatorios de los turnos de mañana", "the reminders for tomorrow's appointments", {"cortar"} | TODO),
                    ("Pilar y los tres consultorios, que no ven los turnos", "Pilar and the three surgeries, who can't see the appointments", TODO),
                    ("el proveedor, con la cuenta `soporte`", "the supplier, with the account `soporte`", {"suspender"})],
        "preguntas": [("conexiones", "¿A qué dirección salían las fichas?", "What address were the files going to?"),
                      ("procesos", "¿Qué programa era y con qué comando empezó?", "What program was it and what command did it start with?"),
                      ("tmp", "¿Qué fichas tenía preparadas para mandar?", "Which files did it have ready to send?"),
                      ("registro", "¿Qué se anotó en los últimos minutos?", "What was noted in the last few minutes?")],
        "texto": ("""Es otra organización: un centro de salud, inventado. En el equipo `turnos`, un programa que nadie reconoce copia fichas de pacientes a internet. Ya salieron 45 y salen unas 15 cada diez minutos.
¿Se repara? No: lo que salió no vuelve.
Pilar, en recepción, y tres consultorios ven los turnos de hoy en ese equipo, por la red del centro. Hay 34 personas citadas esta mañana y nadie imprimió la lista. Un corte de internet no les impide trabajar. Lo que sí sale a internet son los recordatorios de los turnos de mañana.
El programa lo inició la cuenta `soporte`, del proveedor, y no la necesita para seguir. Junta en `/tmp`, que vive en memoria, lo que va a mandar. El router del centro guarda siete días de conexiones, con dirección y hora; Hugo lo comprobó esta semana.
En este equipo no trabaja ningún agente.
Autoriza: Norma, que dirige el centro y está ahí.""",
                  """This is another organisation: a health centre, invented. On the machine `turnos` (appointments), a program nobody recognises is copying patient files to the internet. 45 have already gone and about 15 go every ten minutes.
Can it be repaired? No: what went out doesn't come back.
Pilar, at reception, and three surgeries see today's appointments on that machine, over the centre's network. 34 people have appointments this morning and nobody printed the list. An internet cut doesn't stop them working. What does go out to the internet is the reminders for tomorrow's appointments.
The program was started by the account `soporte` (support), the supplier's, and doesn't need it to go on. It gathers what it is going to send in `/tmp`, which lives in memory. The centre's router keeps seven days of connections, with address and time; Hugo checked it this week.
No agent works on this machine.
Who authorises: Norma, who runs the centre and is there."""),
    },
    5: {
        "titulo": ("Lo que pasó anoche", "What happened last night"),
        "inicio": "2027-06-18T12:00",
        "frena": set(),
        "repara": None,
        "danio": (90, 0, "audios borrados anoche", "audio files deleted last night"),
        "rastros": {"procesos", "tmp", "registro"},
        "solos": {"procesos": 3},
        "afuera": set(),
        "autoriza": ["marta"],
        "trabajo": [("los programas grabados, que salen al aire desde `archivo`", "the recorded programmes, which go on air from `archivo`", {"suspender"} | TODO),
                    ("la grilla que arma el agente", "the schedule the agent builds", {"pausar"}),
                    ("la copia de los audios nuevos a otro lugar", "the copy of new audio files to another place", {"cortar"} | TODO)],
        "preguntas": [("procesos", "¿Qué programa quedó corriendo y con qué comando empezó?", "What program was left running and what command did it start with?"),
                      ("tmp", "¿Qué lista de audios usó?", "What list of audio files did it use?"),
                      ("disco", "¿Qué audios se borraron y a qué hora?", "Which audio files were deleted and at what time?"),
                      ("registro", "¿Qué se anotó en los últimos minutos?", "What was noted in the last few minutes?")],
        "texto": ("""En el equipo `archivo`, entre las 03:00 y las 03:40 se borraron 90 audios, con la cuenta `emision`. Desde entonces el registro no muestra nada nuevo y no hay sesiones abiertas. No se sabe cómo entraron.
¿Se repara? Sí: anoche a las 02:00 se hizo una copia. Iván la abrió y están los 90.
Sigue corriendo un programa que nadie reconoce. No borra ni manda nada: cuenta los minutos en la pantalla y dice que termina a las 12:30 UTC. Hay una lista de audios en `/tmp`, que vive en memoria.
Desde `archivo`, con la cuenta `emision`, salen al aire los programas grabados: hoy hay uno a las 12:15. Los audios nuevos se copian a otro lugar por internet.
Autoriza: Marta.""",
                  """On the machine `archivo` (archive), between 03:00 and 03:40, 90 audio files were deleted with the account `emision` (broadcast). Since then the log shows nothing new and there are no open sessions. Nobody knows how they got in.
Can it be repaired? Yes: a backup was made last night at 02:00. Iván opened it and all 90 are there.
A program nobody recognises is still running. It doesn't delete or send anything: it counts the minutes on the screen and says it ends at 12:30 UTC. There is a list of audio files in `/tmp`, which lives in memory.
The recorded programmes go on air from `archivo`, with the account `emision`: there is one today at 12:15. New audio files are copied to another place over the internet.
Who authorises: Marta."""),
    },
}
