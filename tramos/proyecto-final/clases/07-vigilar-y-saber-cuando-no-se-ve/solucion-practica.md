# Solución: vigilar La Percha Andariega

Tus escenarios, tus reglas y tus números pueden ser distintos y estar bien. Compará tres cosas: si cada regla sabe decir «no se sabe», si lo que se le escapa está escrito y si alguien podría usar tu ficha sin preguntarte nada.

Las salidas son del laboratorio, con el número 27, y las compara la prueba automática del repositorio en Ubuntu.

## 1. Las tres guías

1. Redes y servicios; programas, equipos y sus datos; el lugar físico; lo que hacen las personas; y lo que hacen los proveedores. Tus registros ven parte de la red, de los programas y de las personas. No ven la oficina ni al proveedor del modelo.
2. Que se junte información de varias fuentes. Acá lo permite la traza: el mismo pedido aparece en la red, en la web y en la base.
3. Porque un ataque real puede no verse en los registros como uno espera. Que los campos se lean bien no prueba que la regla encuentre lo que busca.
4. Protegerla: muestra por dónde se puede pasar sin ser visto.
5. Contra una lista de lo que se esperaba, armada por alguien que pudo ver lo mismo y que quien escribe el registro no puede cambiar. Y siempre para un período dicho de antemano.
6. Que ese evento se guardó. No demuestra que se guarden todos.

## 2. Los escenarios

```csv
escenario,tipo,ingresos,web,base,red,agente,regla
"El agente dice que reservó o canceló, y en la base no pasó o pasó otra cosa",A,nada,nada,"El cambio del agente, si lo hubo",nada,"Lo que dice que hizo, con la misma traza",R1
Una cuenta de grupo recorre los préstamos de los demás y junta contactos,B,El ingreso de esa cuenta,Un GET por cada préstamo,nada,"Una conexión por pedido, sin la cuenta",nada,R2
Alguien prueba claves de una cuenta hasta que entra,C,Varios «mal» y un «bien»,Un POST a /ingresar por intento; los 401 sin cuenta,nada,La dirección desde la que prueba,nada,R3
```

El primero es también el error sin atacante. Si el texto de un mensaje convence al agente de cancelar algo ajeno, esta regla puede no verlo: está en la parte 6.

Para cada uno, lo permitido que se le parece: una cancelación que espera a Nadia y se hace al otro día; Teo repasando las cajas; y cualquiera un lunes, con la clave cambiada.

## 3. La tabla

`etapa-7/leer.py`, entero:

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

Con esos lectores y sin reglas mirás la primera parte de esta salida. Está entera, ya con las tres reglas de la parte 4:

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

Son ocho rechazados entre 4118, y leídos más rechazados dan el total en cada fila. Cuatro están cortados o tienen una columna de menos, y tres dicen 31 de noviembre, un día que no existe. El octavo es del agente: le faltan los dos últimos caracteres. Se ve la intención y da ganas de completarlo. No se completa: se cuenta, y la regla lo tiene en cuenta.

Una fecha imposible es la que más se escapa: el renglón tiene todas sus partes, y si el lector solo corta el texto, entra. Acá la frena `vigilar.py` al convertir el momento.

**Los dos pedidos que están en red y no en web** son los dos renglones rechazados de la web. No falta ninguna hora, y así y todo falta algo. Por eso la regla de ejemplo pregunta también por los rechazados. Con uno le alcanza: la fecha está mal, pero la traza se lee, y responde «no se sabe». El otro se cortó antes de la traza. Para ese la regla dice «avisa», y solo mirando `rechazados.csv` a esa hora se entiende que el registro existía.

## 4. Las reglas

`etapa-7/reglas.py`, entero:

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

- **R1 busca por la traza.** Si comparara por la hora, cada cancelación aprobada al otro día sería un aviso.
- **R1 usa `espera` y `aprobar`.** Una cancelación que espera y no se hizo está bien. Una que se hizo sin que nadie la aprobara, no.
- **R2 cuenta préstamos distintos, no pedidos.** Un grupo que recarga catorce veces el suyo no es lo mismo que uno que abre catorce. Y cuenta también los que la web rechaza: en una copia con esa defensa puesta, los intentos siguen siendo una señal.
- **R2 deja afuera al equipo.** Teo abre todos los préstamos por su trabajo. El costo es que, si alguien usa la cuenta de Teo, R2 no lo ve.
- **R3 pide que al final se entre.** Diez fallos sin ingreso pueden importar, y son otra regla.
- **Los números.** Ocho préstamos, porque un grupo suele tener tres o cuatro. Cinco fallos, porque equivocarse tres veces es común. Se eligieron antes de medir.

Los nueve casos, en `etapa-7/casos.json`:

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

En los tres `falta`, el dato que no está es distinto: el renglón del agente, el final de una recorrida y el comienzo de los intentos. En los tres, lo que se ve alcanza para sospechar y no para afirmar.

## 5. El tope y la medición

`etapa-7/tope.json`, guardado antes de correr `medir.py`:

```json
{
  "avisos_por_dia": 2,
  "por_que": "Mirar bien un aviso lleva cerca de media hora. Simón trabaja unas horas por semana y Nadia puede dar una hora por día sin atrasar los préstamos."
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

`etapa-7/medicion.md`, con esa salida pegada al comienzo:

```md
# Medición

## 1. Cuántos avisos hubo y cuántos eran ciertos

14 avisos en dos semanas y 12 ciertos. Hubo 15 problemas y las reglas vieron 12. Son dos cuentas distintas: 12 de 14 dice cuánto confiar en un aviso, y 12 de 15, cuánto se ve.

## 2. Qué se escapó y por qué

Tres. Los dos «despacio» no entran en una ventana de diez minutos: R2 y R3 miran de a ratos. El de «pocos» abrió cinco préstamos y R2 pide ocho.

Con cinco en lugar de ocho, R2 lo vería y daría un aviso más. Con una ventana de doce horas y cinco préstamos vería los cuatro, con uno por error. No lo cambié acá: ya vi las respuestas.

El aviso por error de R2 es de un grupo que abrió los suyos. Se evita sabiendo de quién es cada préstamo, y ese dato no está en los registros: está en la base. El de R3 es alguien que se olvidó la clave, desde su dirección de siempre. Comparar con las direcciones anteriores de esa cuenta lo sacaría.

## 3. El tope: entró, o qué cambié

No entró un día: el 20 hubo tres. No cambié las reglas ni el tope. Cambié el orden: si hay más de dos, primero va R1, porque una reserva perdida puede dejar a un grupo sin vestuario, y el último de R2 queda para el día siguiente. Si pasa dos semanas seguidas, reviso R2.

## 4. Qué no se pudo medir

- Cuánto acertarían en una quincena de verdad. Acá hay 15 problemas en dos semanas, puestos para poder medir. Con uno por mes y los mismos errores, la mayoría de los avisos serían por error.
- Las formas que el programa no pone. Por ejemplo, alguien que entra con una clave que ya conocía.
- Lo que ninguna fuente anota: qué guarda el proveedor del modelo y quién hizo cada copia.

Con otro número, el 28, hubo 14 avisos y 12 ciertos, y se escaparon las mismas tres formas. R3 con seis fallos en lugar de cinco no tiene ningún error con el 27. Con el 28 tiene el mismo que antes: ese ajuste era para esta quincena y nada más.

## 5. Qué pasó al borrar cinco horas

Saqué de la web las horas 19 a 23 del 17. El aviso de R2 de las 21:49 desapareció y no quedó ningún «no se sabe» en su lugar. Lo único que lo muestra es la cobertura: faltan cinco horas y R2 no pudo mirarlas.

Saqué del agente las horas 16 a 20 del 11. R1 pasó de seis avisos a cinco, y de un «no se sabe» a tres. Uno es el problema de las 18:11. El otro, de las 18:21, es una reserva que estaba bien. Sin el registro del agente, los dos se ven iguales.
```

**12 de 14 no es una nota.** Es el resultado de estas reglas con estos problemas. Si las tuyas aciertan menos y sabés por qué, tu trabajo está igual de bien.

## 6. El hueco y tu copia

Los dos comandos:

```sh
python3 "$LAB/hueco.py" quincena --fuente web --desde 2026-11-17T19 --horas 5 --destino sin-web
python3 "$LAB/hueco.py" quincena --fuente agente --desde 2026-11-11T16 --horas 5 --destino sin-agente
```

Sin la web, la parte que cambia:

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

R2 pasa de tres avisos a dos. En la lista de avisos no hay ningún lugar vacío: quien lea solo eso va a creer que el 17 a la noche no pasó nada.

**La red ayuda, hasta donde llega.** Hay 38 pedidos de más que están en red y no en web, y en tres minutos llegaron doce desde `198.51.100.15`, la dirección de Cuarta Butaca. Se puede decir que hubo actividad, cuánta y desde dónde. No se puede decir qué miró: la red no anota la dirección de cada página. Tampoco que el resto de las horas estuvo tranquilo.

Sin el agente, los renglones de R1 de ese día y su cuenta:

```text
  R1: 5 «avisa», 3 «no se sabe»
  2026-11-11T18:11:27Z R1 no se sabe: la base cambió y el agente no lo anotó (reservar, para tomas)
  2026-11-11T18:21:25Z R1 no se sabe: la base cambió y el agente no lo anotó (reservar, para hugo)
```

Nadie quedó acusado por el hueco. Si tu regla dice `avisa` por la reserva de las 18:21, está tomando un registro que falta como prueba de algo.

**En tu copia,** R2 avisa por los ocho préstamos de `hugo`. Con la versión inicial los renglones dicen 200. Si en la etapa 3 le cerraste a cada grupo los préstamos ajenos, esos dicen 403 o 404, según lo que elegiste: la regla los ve igual.

**R1 no ve la cancelación ajena.** En la copia sin límites, el agente dijo que canceló el préstamo 7 y el préstamo 7 se canceló: los dos registros cuentan lo mismo, y lo que cuentan está mal. Con los límites de la etapa 4, el pedido termina en `mal` y no hay cambio: también coinciden. R1 encuentra relatos que no cierran, no daños. Para ver este haría falta otra regla, que compare para quién trabajaba el agente con de quién es el préstamo, o que cuente los pedidos que terminan en `mal`.

**Las horas.** En tu copia hay señal solo mientras la web o el agente corrieron. De todos los otros días no se puede decir que no pasó nada. Se puede decir que tu web estaba apagada, si lo sabés por otro lado.

## 7. Las fichas y la cobertura

`etapa-7/fichas.md`:

```md
# Qué hace quien recibe cada aviso

## R1. El agente y la base no coinciden

1. Dice que un registro no cierra con el otro. No dice cuál tiene razón ni quién lo hizo.
2. Simón, el mismo día. Si no está, Nadia.
3. Primero busca la traza en los cinco registros. Después mira el préstamo en la base: ¿existe?, ¿qué estado tiene?
4. Puede ser un renglón que no se guardó. Se mira si hay rechazados cerca y si el disco estaba lleno.
5. Si falta una reserva, Nadia le avisa al grupo y la carga por la web. Apagar el agente lo decide Olga. No se corrige ningún registro.
6. Con «no se sabe», se compara la base con los mensajes de esas horas, a mano.

## R2. Una cuenta de grupo abre muchos préstamos

1. Dice que una cuenta abrió muchos préstamos distintos. No dice que fueran ajenos ni quién estaba usando la cuenta.
2. Nadia, antes del mediodía siguiente.
3. Primero mira en la base de qué grupo es cada uno de esos préstamos.
4. Si son del mismo grupo, se cierra. También puede ser alguien que ayuda a otro grupo: se le pregunta por el teléfono que ya estaba anotado.
5. Si eran ajenos, se anota qué contactos vio y se le avisa a Olga. Ella decide si se bloquea la cuenta y si hay que avisar a los otros grupos.
6. Con «no se sabe», se mira en la red cuántos pedidos hizo esa dirección. Dice cuántos, no cuáles.

## R3. Muchos fallos y un ingreso

1. Dice que alguien falló varias veces y entró. No dice que no fuera la persona de siempre.
2. Simón, el mismo día. De noche, a primera hora.
3. Primero mira el origen: ¿esa cuenta ya había entrado desde ahí? Después, qué hizo adentro, por la traza y la cuenta.
4. Alguien que se olvidó la clave falla desde su dirección de siempre. Se le pregunta por teléfono, no por un mensaje de la web.
5. Si no fue esa persona, Simón le pide permiso a Olga para cambiar la clave y cortar la sesión. Se guarda una copia de los registros antes.
6. Con «no se sabe», se trata como si fuera cierto hasta hablar con la persona: preguntar es barato.
```

`etapa-7/cobertura.csv`:

```csv
regla,fuentes,horas_vistas,probada_con,estado,no_veria
R1,agente y base,336 de 336 en las dos,Tres casos y la quincena 27,sin probar en el sistema,"Un daño que el agente y la base cuentan igual, como cancelar algo ajeno"
R2,web,336 de 336,"Tres casos, la quincena 27 y ocho pedidos en mi copia",probada,Una recorrida lenta o de menos de ocho préstamos; nada de lo que haga una cuenta del equipo
R3,ingresos,336 de 336,Tres casos y la quincena 27,sin probar en el sistema,Un intento por hora; alguien que ya sabía la clave
-,ninguna,0,nada,sin dato,Quién hizo la copia del día y adónde fue: copiar.py no anota nada
-,ninguna,0,nada,sin dato,Qué guarda el proveedor del modelo: la red no anota las salidas del agente
```

R1 y R3 aciertan en los registros inventados y no se probaron en el sistema: no dicen «probada». Para R3 alcanza con equivocarse cinco veces con una cuenta de prueba y después entrar, en tu copia.

El verificador, con estos archivos:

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

## 8. Tres mensajes de un lunes

**Pilar y el informe: no se puede escribir eso.** Con una regla como R3, que no haya avisado quiere decir que, en las horas con señal, nadie falló cinco veces en diez minutos y después entró. No vería a alguien que prueba despacio ni a quien ya sabe la clave. **Respuesta:** «Podés poner que vigilamos los ingresos y que en el mes no hubo avisos de ese tipo, con las horas que se pudieron mirar. No que nadie lo intentó». **Se mira en** la cobertura del mes y en los ingresos que fallaron, aunque no hayan llegado a cinco. **Cambia** la ficha: conviene dejar escrita la frase que sí se puede usar.

**Simón y el sábado: no.** «Sin novedades» dice que se miró y no hubo nada. De esas seis horas no se sabe. **Respuesta:** «Poné “sin registro de la base, de 10 a 16”. Los pedidos del agente de esas horas están en su registro: comparalos con las tablas de la base, que muestran qué cambio quedó». Si el disco era el mismo, hay que mirar también si las otras cuatro fuentes tienen señal. **Cambia** la cobertura: R1 queda «sin dato» en esas horas. Y falta algo que avise cuando una fuente deja de mandar su señal, sin esperar a que alguien lo note el lunes.

**Nadia y el festival: no para siempre.** El grupo tiene un motivo, y los cuatro avisos cansan. Si se lo saca de la regla sin fecha, dentro de un año nadie se va a acordar y su cuenta va a poder abrir cualquier cosa sin que se vea. **Respuesta:** «Lo saco hasta el día después del festival, y lo anoto con la fecha. Mejor todavía: que la regla no cuente los préstamos que son de ese grupo». Lo segundo necesita un dato que está en la base. **Se mira en** los préstamos de esos cuatro avisos: que sean todos del grupo es lo que confirma el motivo. **Cambia** la regla, y en la cobertura va qué no se ve mientras dure la excepción.
