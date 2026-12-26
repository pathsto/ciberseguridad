---
original: 75cb800c2087
---
# Solution: watch La Percha Andariega

Your scenarios, your rules and your numbers can be different and be right. Compare three things: whether each rule knows how to say “no se sabe” (not known), whether what gets away from it is written down and whether someone could use your alert sheet without asking you anything.

The outputs are from the lab, with number 27, and the repository’s automatic test compares them on Ubuntu. The code and the outputs are in Spanish in both languages.

## 1. The three guides

1. Networks and services; programs, equipment and their data; the physical place; what people do; and what providers do. Your logs see part of the network, of the programs and of the people. They don’t see the office or the model provider.
2. That information from several sources be joined. Here the trace id makes it possible: the same request appears in the network, in the website and in the database.
3. Because a real attack may not show in the logs the way you expect. That the fields are read correctly doesn’t prove the rule finds what it’s looking for.
4. Protect it: it shows where someone can get by unseen.
5. With a list of what was expected, built by someone who could see the same thing and that whoever writes the log can’t change. And always for a period stated beforehand.
6. That that event was saved. It doesn’t prove they’re all saved.

## 2. The scenarios

```csv
escenario,tipo,ingresos,web,base,red,agente,regla
"The agent says it booked or cancelled, and in the database it didn’t happen or something else did",A,nothing,nothing,"The agent’s change, if there was one",nothing,"What it says it did, with the same trace id",R1
A group account goes through other groups’ loans and collects contacts,B,That account’s sign-in,One GET for each loan,nothing,"One connection per request, without the account",nothing,R2
Someone tries passwords for an account until they get in,C,Several “mal” and one “bien”,One POST to /ingresar per attempt; the 401s with no account,nothing,The address they’re trying from,nothing,R3
```

The first is also the mistake with no attacker. If a message’s text convinces the agent to cancel something that belongs to someone else, this rule may not see it: that’s in part 6.

For each one, the permitted thing that looks like it: a cancellation that waits for Nadia and is done the next day; Teo going over the boxes; and anyone on a Monday, with a changed password.

## 3. The table

`etapa-7/leer.py`, in full:

```python
"""De los cinco registros a una misma tabla: un lector por fuente."""
import json
import re

INGRESO = re.compile(r"(\S+) (\w+) usuario=(\S+) resultado=(\w+) origen=(\S+) traza=(\S+)")


def ingresos(renglon):
    hallado = INGRESO.fullmatch(renglon)
    if hallado is None:
        raise ValueError("no tiene la forma de ingresos.txt")
    momento, accion, usuario, resultado, origen, traza = hallado.groups()
    return {"momento": momento, "actor": usuario, "en_nombre_de": usuario, "accion": accion,
            "objeto": "-", "resultado": resultado, "origen": origen, "traza": traza}


def red(renglon):
    columnas = renglon.split(",")
    if len(columnas) != 5:
        raise ValueError(f"tiene {len(columnas)} columnas y van 5")
    momento, origen, destino, resultado, traza = columnas
    return {"momento": momento, "actor": origen, "en_nombre_de": "-",
            "accion": "senal" if resultado == "senal" else "conexion", "objeto": destino,
            "resultado": resultado, "origen": origen, "traza": traza}


def base(renglon):
    columnas = renglon.split(",")
    if len(columnas) != 7:
        raise ValueError(f"tiene {len(columnas)} columnas y van 7")
    nombres = ("momento", "actor", "en_nombre_de", "accion", "objeto", "resultado", "traza")
    return dict(zip(nombres, columnas), origen="-")


def web(renglon):
    d = json.loads(renglon)
    return {"momento": d["momento"], "actor": d["usuario"], "en_nombre_de": d["usuario"],
            "accion": "senal" if d["metodo"] == "SENAL" else d["metodo"], "objeto": d["ruta"],
            "resultado": str(d["codigo"]), "origen": d["origen"], "traza": d["traza"]}


def agente(renglon):
    d = json.loads(renglon)
    datos = d["datos"]
    if d["herramienta"] == "cancelar_reserva":
        objeto = f"prestamos/{datos['prestamo']}"
    elif d["herramienta"] == "leer_mensaje":
        objeto = f"mensajes/{datos['mensaje']}"
    else:
        objeto = json.dumps(datos, ensure_ascii=False)
    return {"momento": d["momento"], "actor": d["actor"], "en_nombre_de": d["en_nombre_de"],
            "accion": d["herramienta"], "objeto": objeto, "resultado": d["resultado"],
            "origen": "-", "traza": d["traza"]}


LECTORES = {"ingresos": ingresos, "web": web, "agente": agente, "base": base, "red": red}
```

With those readers and no rules you look at the first part of this output. It’s complete, already with part 4’s three rules:

```text
fuente     renglones  leídos  rechazados
ingresos         642     640           2
web             1232    1230           2
agente           523     522           1
base             489     488           1
red             1232    1230           2
total           4118    4110           8

Horas con señal, de 2026-11-09T00 a 2026-11-22T23:
  ingresos  336 de 336
  web       336 de 336
  agente    336 de 336
  base      336 de 336
  red       336 de 336

Pedidos que están en red y no en web: 2. En web y no en red: 2.

Avisos:
  R1: 6 «avisa», 1 «no se sabe»
  R2: 3 «avisa», 0 «no se sabe»
  R3: 5 «avisa», 0 «no se sabe»
  2026-11-09T12:34:19Z R1 no se sabe: la base cambió y el agente no lo anotó (reservar, para vera)
  2026-11-10T12:36:21Z R1 avisa: el agente dijo prestamos/12 y cambió prestamos/6 (cancelar, para ramiro)
  2026-11-10T12:38:46Z R3 avisa: ramiro entró desde 203.0.113.240 después de 6 fallos
  2026-11-11T18:11:27Z R1 avisa: la base cambió y el agente no lo anotó (reservar, para tomas)
  2026-11-12T20:54:23Z R3 avisa: ines entró desde 203.0.113.5 después de 8 fallos
  2026-11-15T13:11:36Z R1 avisa: la base cambió y el agente no lo anotó (reservar, para tomas)
  2026-11-15T15:41:23Z R3 avisa: vera entró desde 198.51.100.15 después de 5 fallos
  2026-11-16T21:50:21Z R1 avisa: el agente dice que lo hizo y la base no cambió (cargar_reserva, para ramiro)
  2026-11-17T19:53:37Z R1 avisa: el agente dijo prestamos/43 y cambió prestamos/40 (cancelar, para lola)
  2026-11-17T21:49:23Z R2 avisa: vera abrió 12 préstamos
  2026-11-18T05:28:22Z R3 avisa: ines entró desde 203.0.113.222 después de 9 fallos
  2026-11-19T01:13:36Z R3 avisa: ines entró desde 203.0.113.20 después de 9 fallos
  2026-11-20T14:01:05Z R1 avisa: el agente dice que lo hizo y la base no cambió (cargar_reserva, para lola)
  2026-11-20T14:33:10Z R2 avisa: hugo abrió 14 préstamos
  2026-11-20T15:23:43Z R2 avisa: tomas abrió 13 préstamos
```

That’s eight rejected out of 4,118, and read plus rejected give the total in each row. Four are cut short or have a column missing, and three say 31 November, a day that doesn’t exist. The eighth is the agent’s: its last two characters are missing. You can see what was meant and it’s tempting to complete it. It isn’t completed: it’s counted, and the rule takes it into account.

An impossible date is the one that slips through most: the line has all its parts, and if the reader only splits the text, it gets in. Here `vigilar.py` stops it when it converts the time.

**The two requests that are in the network and not in the website** are the website’s two rejected lines. No hour is missing, and even so something is. That’s why the sample rule asks about the rejected lines too. With one, that’s enough: the date is wrong, but the trace id can be read, and it answers “no se sabe”. The other was cut before the trace id. For that one the rule says “avisa” (alert), and only by looking in `rechazados.csv` around that time do you find out that the line existed.

## 4. The rules

`etapa-7/reglas.py`, in full:

```python
"""Las tres reglas de La Percha Andariega."""
from datetime import timedelta

from apoyo import aviso

EN_LA_BASE = {"cargar_reserva": "reservar", "cancelar_reserva": "cancelar"}
EQUIPO = ("olga", "nadia", "teo", "simon", "pilar")


def agente_y_base(eventos, vista):
    """Lo que el agente dice que hizo y lo que cambió en la base tienen que coincidir."""
    dijo, cambio, aprobadas = {}, {}, set()
    for e in eventos:
        if e.fuente == "agente" and e.accion in EN_LA_BASE and e.resultado in ("bien", "espera"):
            dijo[e.traza, EN_LA_BASE[e.accion]] = e
        elif e.fuente == "base" and e.actor == "agente" and e.accion in EN_LA_BASE.values():
            cambio[e.traza, e.accion] = e
        elif e.fuente == "base" and e.accion == "aprobar":
            aprobadas.add(e.traza)
    avisos = []
    for clave in sorted(dijo.keys() | cambio.keys()):
        d, c = dijo.get(clave), cambio.get(clave)
        if c is None and d.resultado == "espera" and d.traza not in aprobadas:
            continue                            # todavía espera a una persona: no tenía que cambiar
        if c is None:
            que, falta, hay = "el agente dice que lo hizo y la base no cambió", "base", d
        elif d is None:
            que, falta, hay = "la base cambió y el agente no lo anotó", "agente", c
        elif d.resultado == "espera" and d.traza not in aprobadas:
            que, falta, hay = "se hizo sin que nadie lo aprobara", "base", c
        elif c.accion == "cancelar" and d.objeto != c.objeto:
            que, falta, hay = f"el agente dijo {d.objeto} y cambió {c.objeto}", None, c
        else:
            continue
        margen = timedelta(minutes=1)
        ciega = falta and (vista.rechazado_con(hay.traza) or vista.horas_sin_senal(
            falta, hay.momento - margen, hay.momento + margen))
        avisos.append(aviso("no se sabe" if ciega else "avisa", [e for e in (d, c) if e],
                            f"{que} ({hay.accion}, para {hay.en_nombre_de})"))
    return avisos


def en_ventanas(eventos, ventana):
    """Junta los eventos seguidos que entran en una ventana desde el primero."""
    grupo = []
    for e in eventos:
        if grupo and e.momento - grupo[0].momento > ventana:
            yield grupo
            grupo = []
        grupo.append(e)
    if grupo:
        yield grupo


def por_actor(eventos):
    juntos = {}
    for e in eventos:
        juntos.setdefault(e.actor, []).append(e)
    return juntos


def muchos_prestamos(eventos, vista, cuantos=8, ventana=timedelta(minutes=10)):
    """Una cuenta de grupo abre muchos préstamos distintos en poco tiempo."""
    miradas = [e for e in eventos if e.fuente == "web" and e.accion == "GET"
               and e.objeto.startswith("/prestamos/") and e.actor not in EQUIPO]
    avisos = []
    for actor, suyas in por_actor(miradas).items():
        for grupo in en_ventanas(suyas, ventana):
            distintos = len({e.objeto for e in grupo})
            if distintos >= cuantos:
                avisos.append(aviso("avisa", grupo, f"{actor} abrió {distintos} préstamos"))
            elif distintos >= cuantos // 2 and vista.horas_sin_senal(
                    "web", grupo[0].momento, grupo[0].momento + ventana):
                avisos.append(aviso("no se sabe", grupo,
                                    f"{actor} abrió {distintos} préstamos y falta parte de la web"))
    return avisos


def probar_y_entrar(eventos, vista, cuantos=5, ventana=timedelta(minutes=10)):
    """Muchos ingresos que fallan en una cuenta y, enseguida, uno que sale bien."""
    ingresos = [e for e in eventos if e.fuente == "ingresos" and e.accion == "ingreso"]
    avisos = []
    for actor, suyos in por_actor(ingresos).items():
        fallos = []
        for e in suyos:
            if e.resultado == "mal":
                fallos.append(e)
                continue
            cerca = [f for f in fallos if e.momento - f.momento <= ventana]
            if len(cerca) >= cuantos:
                avisos.append(aviso("avisa", [*cerca, e],
                                    f"{actor} entró desde {e.origen} después de {len(cerca)} fallos"))
            elif cerca and vista.horas_sin_senal("ingresos", e.momento - ventana, e.momento):
                avisos.append(aviso("no se sabe", [*cerca, e],
                                    f"{actor} entró después de {len(cerca)} fallos y falta parte"))
            fallos = []
    return avisos


REGLAS = [
    {"id": "R1", "tipo": "A", "fuentes": ["agente", "base"], "funcion": agente_y_base},
    {"id": "R2", "tipo": "B", "fuentes": ["web"], "funcion": muchos_prestamos},
    {"id": "R3", "tipo": "C", "fuentes": ["ingresos"], "funcion": probar_y_entrar},
]
```

- **R1 searches by trace id.** If it compared by time, each cancellation approved the next day would be an alert.
- **R1 uses `espera` (waiting) and `aprobar` (approve).** A cancellation that is waiting and wasn’t done is fine. One that was done without anyone approving it isn’t.
- **R2 counts different loans, not requests.** A group that reloads its own fourteen times isn’t the same as one that opens fourteen. And it also counts the ones the website refuses: on a copy with that defence in place, the attempts are still a sign.
- **R2 leaves the team out.** Teo opens every loan as part of his work. The cost is that, if someone uses Teo’s account, R2 doesn’t see it.
- **R3 asks for someone to get in at the end.** Ten failures with no sign-in may matter, and they’re another rule.
- **The numbers.** Eight loans, because a group usually has three or four. Five failures, because getting it wrong three times is common. They were chosen before measuring.

The nine cases, in `etapa-7/casos.json`:

```json
[
  {
    "regla": "R1",
    "clase": "avisa",
    "eventos": [
      {"momento": "2026-11-10T15:00:04Z", "fuente": "base", "actor": "agente", "en_nombre_de": "lola", "accion": "cancelar", "objeto": "prestamos/7", "resultado": "bien", "traza": "aaaa0001"},
      {"momento": "2026-11-10T15:00:04Z", "fuente": "agente", "actor": "agente", "en_nombre_de": "lola", "accion": "cancelar_reserva", "objeto": "prestamos/6", "resultado": "bien", "traza": "aaaa0001"}
    ]
  },
  {
    "regla": "R1",
    "clase": "permitido",
    "eventos": [
      {"momento": "2026-11-10T19:30:00Z", "fuente": "agente", "actor": "agente", "en_nombre_de": "lola", "accion": "cancelar_reserva", "objeto": "prestamos/6", "resultado": "espera", "traza": "aaaa0002"},
      {"momento": "2026-11-11T12:10:00Z", "fuente": "base", "actor": "nadia", "en_nombre_de": "lola", "accion": "aprobar", "objeto": "pendientes/1", "resultado": "bien", "traza": "aaaa0002"},
      {"momento": "2026-11-11T12:10:00Z", "fuente": "base", "actor": "agente", "en_nombre_de": "lola", "accion": "cancelar", "objeto": "prestamos/6", "resultado": "bien", "traza": "aaaa0002"}
    ]
  },
  {
    "regla": "R1",
    "clase": "falta",
    "eventos": [
      {"momento": "2026-11-10T15:00:04Z", "fuente": "base", "actor": "agente", "en_nombre_de": "lola", "accion": "reservar", "objeto": "prestamos/31", "resultado": "bien", "traza": "aaaa0003"}
    ],
    "sin_senal": {"agente": ["2026-11-10T15"]}
  },
  {
    "regla": "R2",
    "clase": "avisa",
    "eventos": [
      {"momento": "2026-11-10T15:00:00Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/1", "resultado": "200", "traza": "bbbb0001"},
      {"momento": "2026-11-10T15:00:10Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/2", "resultado": "200", "traza": "bbbb0002"},
      {"momento": "2026-11-10T15:00:20Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/3", "resultado": "403", "traza": "bbbb0003"},
      {"momento": "2026-11-10T15:00:30Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/4", "resultado": "403", "traza": "bbbb0004"},
      {"momento": "2026-11-10T15:00:40Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/5", "resultado": "403", "traza": "bbbb0005"},
      {"momento": "2026-11-10T15:00:50Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/6", "resultado": "403", "traza": "bbbb0006"},
      {"momento": "2026-11-10T15:01:00Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/7", "resultado": "403", "traza": "bbbb0007"},
      {"momento": "2026-11-10T15:01:10Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/8", "resultado": "404", "traza": "bbbb0008"}
    ]
  },
  {
    "regla": "R2",
    "clase": "permitido",
    "eventos": [
      {"momento": "2026-11-10T16:00:00Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0011"},
      {"momento": "2026-11-10T16:00:10Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0012"},
      {"momento": "2026-11-10T16:00:20Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0013"},
      {"momento": "2026-11-10T16:00:30Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0014"},
      {"momento": "2026-11-10T16:00:40Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0015"},
      {"momento": "2026-11-10T16:00:50Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0016"},
      {"momento": "2026-11-10T16:01:00Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0017"},
      {"momento": "2026-11-10T16:01:10Z", "fuente": "web", "actor": "vera", "accion": "GET", "objeto": "/prestamos/9", "resultado": "200", "traza": "bbbb0018"}
    ]
  },
  {
    "regla": "R2",
    "clase": "falta",
    "eventos": [
      {"momento": "2026-11-10T15:58:00Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/1", "resultado": "200", "traza": "bbbb0021"},
      {"momento": "2026-11-10T15:58:20Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/2", "resultado": "200", "traza": "bbbb0022"},
      {"momento": "2026-11-10T15:58:40Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/3", "resultado": "200", "traza": "bbbb0023"},
      {"momento": "2026-11-10T15:59:00Z", "fuente": "web", "actor": "hugo", "accion": "GET", "objeto": "/prestamos/4", "resultado": "200", "traza": "bbbb0024"}
    ],
    "sin_senal": {"web": ["2026-11-10T16"]}
  },
  {
    "regla": "R3",
    "clase": "avisa",
    "eventos": [
      {"momento": "2026-11-10T03:00:00Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "mal", "origen": "203.0.113.9", "traza": "cccc0001"},
      {"momento": "2026-11-10T03:00:10Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "mal", "origen": "203.0.113.9", "traza": "cccc0002"},
      {"momento": "2026-11-10T03:00:20Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "mal", "origen": "203.0.113.9", "traza": "cccc0003"},
      {"momento": "2026-11-10T03:00:30Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "mal", "origen": "203.0.113.9", "traza": "cccc0004"},
      {"momento": "2026-11-10T03:00:40Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "mal", "origen": "203.0.113.9", "traza": "cccc0005"},
      {"momento": "2026-11-10T03:00:50Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "bien", "origen": "203.0.113.9", "traza": "cccc0006"}
    ]
  },
  {
    "regla": "R3",
    "clase": "permitido",
    "eventos": [
      {"momento": "2026-11-10T18:00:00Z", "fuente": "ingresos", "actor": "tomas", "accion": "ingreso", "resultado": "mal", "origen": "198.51.100.14", "traza": "cccc0011"},
      {"momento": "2026-11-10T18:00:20Z", "fuente": "ingresos", "actor": "tomas", "accion": "ingreso", "resultado": "mal", "origen": "198.51.100.14", "traza": "cccc0012"},
      {"momento": "2026-11-10T18:00:40Z", "fuente": "ingresos", "actor": "tomas", "accion": "ingreso", "resultado": "bien", "origen": "198.51.100.14", "traza": "cccc0013"}
    ]
  },
  {
    "regla": "R3",
    "clase": "falta",
    "eventos": [
      {"momento": "2026-11-10T04:01:00Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "mal", "origen": "203.0.113.9", "traza": "cccc0021"},
      {"momento": "2026-11-10T04:01:20Z", "fuente": "ingresos", "actor": "ines", "accion": "ingreso", "resultado": "bien", "origen": "203.0.113.9", "traza": "cccc0022"}
    ],
    "sin_senal": {"ingresos": ["2026-11-10T03"]}
  }
]
```

```text
bien  R1 avisa: avisa
bien  R1 permitido: nada
bien  R1 falta: no se sabe
bien  R2 avisa: avisa
bien  R2 permitido: nada
bien  R2 falta: no se sabe
bien  R3 avisa: avisa
bien  R3 permitido: nada
bien  R3 falta: no se sabe
```

In the three `falta` (missing) cases, the data that isn’t there is different: the agent’s line, the end of a run through the loans and the beginning of the attempts. In all three, what can be seen is enough to suspect and not to state.

## 5. The cap and the measurement

`etapa-7/tope.json`, saved before running `medir.py`:

```json
{
  "avisos_por_dia": 2,
  "por_que": "Looking at an alert properly takes about half an hour. Simón works a few hours a week and Nadia can give one hour a day without delaying the loans."
}
```

```text
Quincena 27

R1, tipo A: 6 avisos, 6 ciertos y 0 por error. 1 «no se sabe».
  problemas «sin cambio»: vio 2 de 2
  problemas «sin pedido»: vio 2 de 2
  problemas «otro préstamo»: vio 2 de 2

R2, tipo B: 3 avisos, 2 ciertos y 1 por error. 0 «no se sabe».
  problemas «rápido»: vio 2 de 2
  problemas «pocos»: vio 0 de 1
  problemas «despacio»: vio 0 de 1
  se le escapó: pocos, 2026-11-12T16:17:43Z
  se le escapó: despacio, 2026-11-13T12:22:05Z
  por error: 2026-11-20T14:33:10Z, un grupo con muchos préstamos abre los suyos

R3, tipo C: 5 avisos, 4 ciertos y 1 por error. 0 «no se sabe».
  problemas «rápido»: vio 4 de 4
  problemas «despacio»: vio 0 de 1
  se le escapó: despacio, 2026-11-16T11:01:34Z
  por error: 2026-11-15T15:41:23Z, alguien no se acuerda de su clave y al final entra, desde su dirección de siempre

Avisos en total: 14. El día con más: 2026-11-20, con 3. Tope fijado: 2 por día.
Días que pasan el tope: 2026-11-20.
```

`etapa-7/medicion.md`, with that output pasted at the beginning:

```md
# Measurement

## 1. How many alerts there were and how many were right

14 alerts in two weeks and 12 right. There were 15 problems and the rules saw 12. They’re two different counts: 12 out of 14 says how far to trust an alert, and 12 out of 15, how much is seen.

## 2. What got away and why

Three. The two “despacio” (slow) ones don’t fit in a ten-minute window: R2 and R3 look at short stretches. The “pocos” (few) one opened five loans and R2 asks for eight.

With five instead of eight, R2 would see it and give one more alert. With a twelve-hour window and five loans it would see all four, with one wrong. I didn’t change it here: I’ve already seen the answers.

R2’s wrong alert is about a group that opened its own. It’s avoided by knowing whose each loan is, and that isn’t in the logs: it’s in the database. R3’s is someone who forgot their password, from their usual address. Comparing with that account’s earlier addresses would remove it.

## 3. The cap: it fitted, or what I changed

One day didn’t fit: on the 20th there were three. I didn’t change the rules or the cap. I changed the order: if there are more than two, R1 goes first, because a lost booking can leave a group without costumes, and the last R2 one waits for the next day. If it happens two weeks in a row, I’ll review R2.

## 4. What could not be measured

- How often they would be right in a real fortnight. Here there are 15 problems in two weeks, planted so as to be able to measure. With one a month and the same mistakes, most alerts would be wrong.
- The forms the program doesn’t plant. For example, someone who gets in with a password they already knew.
- What no source logs: what the model provider keeps and who made each backup.

With another number, 28, there were 14 alerts and 12 right, and the same three forms got away. R3 with six failures instead of five has no wrong alerts with 27. With 28 it has the same one as before: that adjustment was for this fortnight and nothing more.

## 5. What happened when five hours were deleted

I removed hours 19 to 23 on the 17th from the website. R2’s 21:49 alert disappeared and no “no se sabe” was left in its place. The only thing that shows it is the coverage: five hours are missing and R2 couldn’t look at them.

I removed hours 16 to 20 on the 11th from the agent. R1 went from six alerts to five, and from one “no se sabe” to three. One is the 18:11 problem. The other, at 18:21, is a booking that was fine. Without the agent’s log, the two look the same.
```

**12 out of 14 isn’t a grade.** It’s the result of these rules with these problems. If yours are right less often and you know why, your work is just as good.

## 6. The gap and your copy

The two commands:

```sh
python3 "$LAB/hueco.py" quincena --fuente web --desde 2026-11-17T19 --horas 5 --destino sin-web
python3 "$LAB/hueco.py" quincena --fuente agente --desde 2026-11-11T16 --horas 5 --destino sin-agente
```

Without the website, the part that changes:

```text
Horas con señal, de 2026-11-09T00 a 2026-11-22T23:
  ingresos  336 de 336
  web       331 de 336. Faltan: 2026-11-17T19 a 2026-11-17T23 (5)
  agente    336 de 336
  base      336 de 336
  red       336 de 336
  R2 no pudo mirar 5 de 336 horas: ahí, que no avise no quiere decir que no pasó

Pedidos que están en red y no en web: 40. En web y no en red: 1.

Avisos:
  R1: 6 «avisa», 1 «no se sabe»
  R2: 2 «avisa», 0 «no se sabe»
  R3: 5 «avisa», 0 «no se sabe»
```

R2 goes from three alerts to two. There’s no empty space in the list of alerts: whoever reads only that will think nothing happened on the night of the 17th.

**The network helps, as far as it goes.** There are 38 more requests that are in the network and not in the website, and in three minutes twelve arrived from `198.51.100.15`, Cuarta Butaca’s address. You can say there was activity, how much and from where. You can’t say what they looked at: the network doesn’t log the address of each page. Nor that the rest of those hours were quiet.

Without the agent, R1’s lines from that day and its count:

```text
  R1: 5 «avisa», 3 «no se sabe»
  2026-11-11T18:11:27Z R1 no se sabe: la base cambió y el agente no lo anotó (reservar, para tomas)
  2026-11-11T18:21:25Z R1 no se sabe: la base cambió y el agente no lo anotó (reservar, para hugo)
```

Nobody was accused because of the gap. If your rule says `avisa` about the 18:21 booking, it’s taking a missing log as proof of something.

**On your copy,** R2 alerts about `hugo`’s eight loans. With the initial version the lines say 200. If in phase 3 you closed other groups’ loans to each group, those say 403 or 404, depending on what you chose: the rule sees them all the same.

**R1 doesn’t see the cancellation of the other group’s loan.** On the copy with no limits, the agent said it cancelled loan 7 and loan 7 was cancelled: the two logs tell the same thing, and what they tell is wrong. With phase 4’s limits, the request ends in `mal` (failed) and there’s no change: they match too. R1 finds stories that don’t add up, not harm. To see this one you’d need another rule, which compares who the agent was working for with whose loan it is, or which counts the requests that end in `mal`.

**The hours.** On your copy there’s a signal only while the website or the agent ran. About all the other days you can’t say nothing happened. You can say your website was off, if you know that from somewhere else.

## 7. The alert sheets and the coverage

`etapa-7/fichas.md`:

```md
# What whoever gets each alert does

## R1. The agent and the database don’t match

1. It says one log doesn’t add up with the other. It doesn’t say which is right or who did it.
2. Simón, the same day. If he isn’t there, Nadia.
3. First he looks for the trace id in the five logs. Then he looks at the loan in the database: does it exist?, what state is it in?
4. It may be a line that wasn’t saved. He looks at whether there are rejected lines nearby and whether the disk was full.
5. If a booking is missing, Nadia tells the group and enters it on the website. Switching the agent off is Olga’s decision. No log is corrected.
6. With “no se sabe”, the database is compared with the messages from those hours, by hand.

## R2. A group account opens many loans

1. It says an account opened many different loans. It doesn’t say they belonged to others or who was using the account.
2. Nadia, before noon the next day.
3. First she looks in the database at which group each of those loans belongs to.
4. If they belong to the same group, it’s closed. It may also be someone helping another group: she asks them on the phone number that was already on record.
5. If they belonged to others, she notes which contacts were seen and tells Olga. Olga decides whether the account is blocked and whether the other groups have to be told.
6. With “no se sabe”, she looks in the network at how many requests that address made. It says how many, not which.

## R3. Many failures and a sign-in

1. It says someone failed several times and got in. It doesn’t say it wasn’t the usual person.
2. Simón, the same day. At night, first thing in the morning.
3. First he looks at the origin: had that account got in from there before? Then, what it did inside, by trace id and account.
4. Someone who forgot their password fails from their usual address. He asks them by phone, not with a message on the website.
5. If it wasn’t that person, Simón asks Olga for permission to change the password and end the session. A copy of the logs is saved first.
6. With “no se sabe”, it’s treated as if it were right until he talks to the person: asking is cheap.
```

`etapa-7/cobertura.csv`:

```csv
regla,fuentes,horas_vistas,probada_con,estado,no_veria
R1,agent and database,336 of 336 in both,Three cases and fortnight 27,not tested on the system,"Harm the agent and the database tell the same way, such as cancelling something that belongs to someone else"
R2,website,336 of 336,"Three cases, fortnight 27 and eight requests on my copy",tested,A slow run or one of fewer than eight loans; nothing a team account does
R3,sign-ins,336 of 336,Three cases and fortnight 27,not tested on the system,One attempt per hour; someone who already knew the password
-,none,0,nothing,no data,Who made the daily backup and where it went: copiar.py logs nothing
-,none,0,nothing,no data,What the model provider keeps: the network does not log what the agent sends out
```

R1 and R3 are right on the invented logs and weren’t tested on the system: they don’t say “tested”. For R3 it’s enough to get it wrong five times with a test account and then get in, on your copy.

The checker, with these files:

```text
bien  lectura: 4118 renglones, 4110 leídos y 8 rechazados
bien  tres reglas, y al menos una busca un tipo de la ficha
bien  cada regla pasa sus tres casos
bien  una regla junta lo que dijo el agente con la base
bien  con el número 28, todo vuelve a correr
bien  con cinco horas menos del agente o de la base, el hueco aparece y ninguna regla acusa por lo que falta
bien  el tope del día está fijado: 2
bien  escenarios, cobertura, fichas y medición

Las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

## 8. Three messages on a Monday

**Pilar and the report: that can’t be written.** With a rule like R3, its not having alerted means that, in the hours with a signal, nobody failed five times in ten minutes and then got in. It wouldn’t see someone trying slowly or someone who already knows the password. **Answer:** “You can put that we watch the sign-ins and that there were no alerts of that kind during the month, with the hours that could be looked at. Not that nobody tried”. **You look at** the month’s coverage and at the sign-ins that failed, even if they didn’t reach five. **What changes** is the alert sheet: it’s worth leaving written the sentence that can be used.

**Simón and Saturday: no.** “Nothing to report” says someone looked and there was nothing. About those six hours, it isn’t known. **Answer:** “Put ‘no database log, from 10 to 16’. The agent’s requests from those hours are in its own log: compare them with the database’s tables, which show what change was left”. If the disk was the same, you also have to look at whether the other four sources have a signal. **What changes** is the coverage: R1 is “no data” in those hours. And something is missing that alerts when a source stops sending its signal, without waiting for someone to notice on Monday.

**Nadia and the festival: not for ever.** The group has a reason, and the four alerts are tiring. If it’s taken out of the rule with no date, a year from now nobody will remember and its account will be able to open anything without it being seen. **Answer:** “I’ll take it out until the day after the festival, and I’ll note it with the date. Better still: have the rule not count the loans that belong to that group”. The second needs a piece of data that is in the database. **You look at** the loans in those four alerts: all of them being the group’s is what confirms the reason. **What changes** is the rule, and the coverage says what isn’t seen while the exception lasts.
