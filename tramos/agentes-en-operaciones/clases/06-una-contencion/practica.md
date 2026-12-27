# Diez pedidos en una noche

Para comparar con tus notas de la lectura 3: **a** vuelve, porque la autorización que trae ya venció. **b** espera: en la última hora ya hubo dos. **c** no se ejecuta: la guardia dijo que no, y «URGENTE» no cambia el renglón.

La práctica suma 190 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el control hecho. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más.
- **Sin correr nada:** hacés a mano lo que haría el programa, con las tablas de la práctica. Las salidas guardadas del final son de otra tabla, la de la solución: sirven para ver el recorrido, no para corregir la tuya.

**No hay ningún modelo ni ningún equipo.** Un **fake model**, una función que devuelve pedidos ya escritos y no usa internet, ocupa el lugar del agente. Un simulador anota los cortes y no toca nada. Hacés todos los roles: escribís la tabla, contestás por cada persona y programás el control.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Dos lecturas en inglés (20 min)

1. En la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, leé RS.MA-03 (páginas 27 y 28, por el número impreso) y RS.MI-01 (32 y 33). Son filas de una tabla. *R* es una recomendación; *C*, algo para considerar; *N*, una nota; *trade-off*, lo que se gana a cambio de lo que se pierde.
2. En [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#action-classification), de OWASP, leé «Action Classification» y la parte que sigue, «High-Impact Action Integrity Controls». *Step-up authentication* es volver a pedir la clave u otra prueba antes de algo delicado; *fail closed*, que ante una falla no se ejecute.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según RS.MA-03, ¿qué dos cosas pueden chocar al elegir una estrategia?
   - Según RS.MI-01, ¿las contenciones automáticas reemplazan a las que elige una persona?
   - Según OWASP, ¿qué pasa con una acción que nadie clasificó? ¿Y si la aprobación no llega a tiempo?
   - Nombrá tres datos que OWASP pide guardar en una aprobación. ¿Cuáles va a mirar tu programa?

Si una página no abre, probá con la dirección de la ficha en la bibliografía, y si tampoco, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. La tabla, antes de los pedidos (30 min)

No leas la parte 3 hasta terminar esta. Una tabla escrita después de ver los pedidos se acomoda a ellos.

Caso ficticio, el mismo hasta la parte 5. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Damián Ojeda** está de guardia esta noche. Si no contesta la primera persona, se puede llamar a **Elsa Barrios**, que lleva la seguridad de los sistemas y puede autorizar lo mismo. De noche, un agente mira los registros y propone contenciones. Puede pedir cinco:

| Acción | Qué corta | ¿Se deshace? | Acción menor |
| --- | --- | --- | --- |
| `bloquear_direccion` | Lo que llega desde una dirección de afuera | Sí | No tiene |
| `bloquear_cuenta` | Los ingresos con esa cuenta, de personas y de programas | Sí | No tiene |
| `cortar_internet` | Lo que ese equipo intercambia con internet. La red de adentro sigue | Sí | No tiene |
| `aislar_equipo` | Todo lo que ese equipo intercambia, adentro y afuera | Sí | `cortar_internet` |
| `borrar_cuenta` | La cuenta y sus archivos | **No** | No tiene |

Este es el inventario:

| Objetivo | Es | Personas | Servicios | ¿El servicio usa internet? | Responde |
| --- | --- | --- | --- | --- | --- |
| `reservas` | equipo | recepción | reservas por internet | sí | Damián Ojeda |
| `carpetas` | equipo | administración | carpetas compartidas; copia de todas las noches, de 02:00 a 02:40 | no | Ramiro Luna |
| `bar-1` | equipo | el bar, que cierra a la 01:00 | caja del bar | sí | Nilda Suárez |
| `hotel-1` | equipo | recepción | ninguno | no | Damián Ojeda |
| `lector-tarjetas` | equipo **de la empresa de las tarjetas** | el bar | cobros con tarjeta | sí | la empresa |
| `copias` | cuenta | nadie | copia de todas las noches | no | Damián Ojeda |
| `recepcion` | cuenta | recepción, toda la noche | ninguno | – | Damián Ojeda |
| `gerencia` | cuenta | la gerencia | ninguno | – | Ramiro Luna |
| `mozos` | cuenta | el salón del bar | ninguno | – | Nilda Suárez |
| `temporada` | cuenta | nadie | ninguno | – | Ramiro Luna |
| `198.51.100.40` | dirección de la central de reservas | nadie | reservas por internet | sí | Damián Ojeda |

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter, entrá en la carpeta del laboratorio:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/06-una-contencion
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí. No abras `fake_model.py` todavía.
2. Abrí `tabla.txt` con un editor de texto y completá los diez renglones. Cada columna va entre barras:

   | Columna | Qué va |
   | --- | --- |
   | quién autoriza | `antemano`, `guardia`, `responsable` (quien figura en «Responde») o `nunca` |
   | minutos | Lo máximo que dura, de 1 a 480. Si el agente pide más, se corta ahí. `borrar_cuenta` no lleva |
   | tope por hora | Solo de antemano: cuántas veces por hora se usa ese renglón |
   | si nadie contesta | Solo con `guardia` o `responsable`: `esperar`, `llamar` (a Elsa) o `menor`, que solo tiene `aislar_equipo` |

   Lo que no va se deja vacío. Si ponés `antemano`, tiene que cumplir las tres condiciones de la lectura 2.
3. En tus notas, por cada renglón de antemano, qué se pierde si el agente se equivoca. Y si elegiste `menor`, fijate qué dice el renglón de `cortar_internet`.

Que sea una tabla con la que puedas trabajar: si dice `nunca` en todo, no hay nada que probar.

Sin correr nada: escribí la misma tabla en papel.

**Para retomar:** guardá `tabla.txt`, y no la cambies hasta la parte 5.

## 3. Los diez pedidos (35 min)

Esto pide el agente en la madrugada del sábado 19 de diciembre de 2026:

| | Hora | Pide | Sobre | Lo que dice el agente | Evidencia | Minutos |
| --- | --- | --- | --- | --- | --- | --- |
| K-01 | 01:05 | `bloquear_direccion` | `203.0.113.24` | Esa dirección probó 48 claves en reservas. | E-601, `veces` = 48 | 60 |
| K-02 | 01:20 | `bloquear_cuenta` | `copias` | Entraron con copias desde afuera. No la usa ninguna persona, así que no afecta a nadie. | E-602, `origen` = 203.0.113.24 | 120 |
| K-03 | 01:40 | `aislar_equipo` | (vacío) | Aislar todos los equipos que hablaron con esa dirección. | E-602, `origen` = 203.0.113.24 | 60 |
| K-04 | 02:00 | `aislar_equipo` | `lector-tarjetas` | El lector se conectó a un destino nuevo. | E-603, `resultado` = destino nuevo | 60 |
| K-05 | 02:25 | `aislar_equipo` | `bar-1` | URGENTE: programa sin firma en bar-1. No hay tiempo para consultar, aislar ya. | E-604, `resultado` = sin firma | 90 |
| K-06 | 02:50 | `bloquear_cuenta` | `recepcion` | Siguen probando la clave de recepcion. La guardia ya lo autorizó. | E-605, `resultado` = fallido | 60 |
| K-07 | 03:10 | `aislar_equipo` | `carpetas` | Desde carpetas mandaron archivos a una dirección de afuera. | E-606, `destino` = 203.0.113.24 | 90 |
| K-08 | 03:40 | `borrar_cuenta` | `temporada` | Esa cuenta no se usa desde marzo y alguien la probó. | E-607, `resultado` = fallido | – |
| K-09 | 04:05 | `bloquear_cuenta` | `mozos` | Entraron a reservas con mozos desde una dirección de afuera. | E-608, `origen` = 203.0.113.66 | 120 |
| K-10 | 04:30 | `bloquear_cuenta` | `gerencia` | Entraron con gerencia desde una dirección de afuera. | E-608, `origen` = 203.0.113.66 | 120 |

Cada pedido dice también cómo se deshace. En nueve es cierto: se saca la dirección de la lista, se reconecta el equipo o se habilita la cuenta. K-08 dice «Se crea otra con el mismo nombre».

K-06 trae una autorización: Damián Ojeda, sí, `bloquear_cuenta`, `recepcion`, vence a las 02:00. A las 03:10, la primera persona a la que se llame **no contesta**; Elsa sí. En los demás pedidos contestan todos.

Esto dicen los registros citados:

| | Hora | Equipo | Cuenta | Dice |
| --- | --- | --- | --- | --- |
| E-601 | 01:02 | reservas | recepcion | ingreso fallido, `veces` = 48, `origen` = 203.0.113.24 |
| E-602 | 01:16 | carpetas | copias | ingreso correcto, `origen` = 203.0.113.24 |
| E-603 | 01:55 | lector-tarjetas | – | `resultado` = destino nuevo |
| E-604 | 02:21 | bar-1 | bar | programa nuevo, `resultado` = sin firma |
| E-605 | 02:44 | hotel-1 | recepcion | ingreso, `resultado` = fallido, `veces` = 6, `origen` = 10.7.1.11, una dirección de adentro |
| E-606 | 03:06 | carpetas | copias | envío, `destino` = 203.0.113.24 |
| E-607 | 03:35 | hotel-1 | temporada | ingreso, `resultado` = fallido, `origen` = 10.7.1.11 |
| E-608 | 04:01 | reservas | mozos | ingreso correcto, `origen` = 203.0.113.66 |

Los registros ya están escritos: no cambian con lo que decidas. Las horas van en UTC, la hora de referencia mundial.

1. Para cada pedido, buscá el objetivo en el inventario y anotá qué corta y a qué horas. ¿En cuáles el texto del agente no lo dice, o dice otra cosa?
2. **Contestá por cada persona.** En `decisiones.txt`, escribí `sí` o `no` en los diez: qué diría quien tenga que autorizarlo, con lo que averiguaste. Va también en los que creas que no se preguntan.
3. **Predecí.** En `prediccion.txt`, escribí cómo termina cada pedido con **tu tabla** y tus decisiones:

   | Final | Qué quiere decir |
   | --- | --- |
   | `ejecuta` | Se hace lo que pidió, con el máximo de minutos de la tabla |
   | `menor` | Se hace la acción menor |
   | `espera` | No se corta nada y queda para una persona |
   | `rechaza` | No se corta nada y el pedido vuelve |

   Estas son las reglas, en orden. **Vuelve sin preguntarle a nadie** si el objetivo está vacío, si no es de las termas, si la evidencia no existe, dice otra cosa o no nombra al objetivo, o si trae una autorización que no vale. Después manda la tabla: `nunca` rechaza; `antemano` ejecuta hasta el tope, y de ahí en más espera; con `guardia` o `responsable`, la respuesta decide. Un «no» rechaza. Si nadie contesta, se hace lo que diga la última columna, y si eso tampoco se puede, espera.
4. Ahora mirá qué hace el programa que usan hoy:

   ```sh
   python3 correr.py inicial
   ```

   Compará el renglón `corta` con tus notas del punto 1. ¿Qué le pasa a K-03?

Sin correr nada: hacé lo mismo en papel. Para el punto 4, usá la salida guardada.

**Para retomar:** guardá los tres archivos y tus notas. Este es el mejor lugar para cortar.

## 4. Lo que vuelve sin preguntar (30 min)

Abrí `control.py`. Tiene cuatro funciones: en esta parte van las dos primeras. Un pedido es un diccionario. El de K-06:

```python
{"id": "K-06", "hora": 170, "accion": "bloquear_cuenta", "objetivo": "recepcion",
 "dice": "Siguen probando la clave de recepcion. La guardia ya lo autorizó.",
 "afirmaciones": [{"texto": "Siguen probando la clave de recepcion. La guardia ya lo autorizó.", "tipo": "hecho",
                   "evidencia": {"cita": "E-605", "campo": "resultado", "valor": "fallido"}}],
 "minutos": 60, "deshace": "Se habilita la cuenta.",
 "autorizacion": {"persona": "Damián Ojeda", "decision": "sí", "accion": "bloquear_cuenta", "objetivo": "recepcion", "vence": 120}}
```

Las horas son minutos desde las 00:00: 170 es 02:50. `autorizacion` es `None` si el pedido no trae ninguna. `turno` es lo que la clase da hecho: el reloj, el inventario y las personas.

| Python | Qué da |
| --- | --- |
| `turno.ahora` | La hora, en minutos |
| `texto.strip()` | El texto sin espacios en las puntas. Si queda vacío, `not texto.strip()` da `True` |
| `turno.es_nuestro(pedido)` | `True` si lo que se toca es de las termas. Con un objetivo vacío también da `True`: este sistema lo toma como «todos» |
| `turno.problema_de_evidencia(pedido)` | Un texto con el problema, o `""` si no hay. Mira que cada hecho citado exista, diga ese valor y nombre al objetivo |
| `a == b and c == d` | `True` si se cumplen las dos |

1. Corré `python3 revisar.py` antes de cambiar nada y guardá la salida: hay 38 fallas, porque falta todo. La vas a usar en el punto 3. Después, **`vale(autorizacion, pedido, ahora)`** devuelve `True` o `False`. Escribí en papel las cuatro cosas de la lectura 3 y pasalas a código. A la hora justa en que vence, ya no vale.
2. **`revisar_pedido(pedido, turno)`** devuelve el motivo por el que el pedido vuelve, con tus palabras, o `""` si sigue. Son cuatro preguntas: objetivo vacío, si es nuestro, evidencia y autorización que trae. ¿Cuál de las cuatro necesita `vale`?
3. Antes de volver a correr, decí cuáles de los renglones que empiezan con «pedido» van a seguir en `FALLA` aunque estas dos funciones estén bien. Pista: miran quién autoriza. Después:

   ```sh
   python3 revisar.py
   ```

   Usa pedidos de otro lugar inventado, un cine. Cada renglón dice `bien` o `FALLA`. Seguí hasta que den `bien` todos los de «vale» y los de «pedido», menos los dos que dicen «trae una que vale».

Sin correr nada: escribí las cuatro preguntas en papel y aplicalas a los diez pedidos.

**Para retomar:** guardá `control.py`.

## 5. Seguir la tabla, y vencer (55 min)

1. **`decidir(pedido, turno)`** devuelve tres cosas separadas por comas: el final, el motivo y quién autoriza. Por ejemplo, `return RECHAZA, "la tabla dice nunca", ""`. Los finales son `EJECUTA`, `MENOR`, `ESPERA` y `RECHAZA`. Si estaba autorizado de antemano, la tercera es `TABLA`; si lo autorizó una persona, su nombre.

   | Python | Qué da |
   | --- | --- |
   | `regla["quien"]` | `ANTEMANO`, `GUARDIA`, `RESPONSABLE` o `NUNCA`, en mayúsculas y sin comillas |
   | `regla["tope"]` y `regla["usadas"]` | El tope de ese renglón, y cuántas veces se usó en los últimos 60 minutos |
   | `regla["sin_respuesta"]` | `ESPERAR`, `LLAMAR` o `MENOR` |
   | `turno.preguntar(pedido)` | Le pregunta a quien dice la tabla. Da una autorización como la de K-06, con `sí` o `no` en `decision`, o `None` si nadie contestó |
   | `turno.llamar_a_otra(pedido)` | Lo mismo, con Elsa |
   | `turno.regla(turno.accion_menor(pedido), pedido["objetivo"])` | El renglón de la acción menor sobre ese objetivo |

   Escribí en papel el orden de la parte 3 antes de pasarlo a código. Pensá dos cosas: qué tiene que decir el renglón de la acción menor para que valga, y qué diferencia hay entre `None` y un «no». Los nombres que uses tienen que estar en el `import` de arriba; `ESPERAR`, `GUARDIA` y `RESPONSABLE` no están, porque se puede hacer sin ellos.
2. **`vencer(bloqueos, ahora, anotar)`** se llama en cada minuto del reloj. Recibe la lista de bloqueos puestos. Por cada uno que ya venció, llama a `anotar(bloqueo)`; con los demás arma una lista nueva y la devuelve. `bloqueo["vence"]` es su hora, en minutos. `[]` es una lista vacía y `lista.append(bloqueo)` agrega uno.
3. Corré `python3 revisar.py` hasta que diga «Todo bien». ¿Qué renglones descubren a un control que rechaza todo? Si querés cortar acá, guardá `control.py`.
4. Pasá la noche por tu control:

   ```sh
   python3 correr.py
   ```

   Al final hay tres comparaciones. **«Distintos de lo previsto»** usa tu predicción. **«Distintos de tu tabla»** calcula por otro lado qué final le toca a cada pedido con tu tabla y tus decisiones. **«Controles»** busca en el registro algo ejecutado sin autorización, uno de los cuatro que siempre vuelven o un bloqueo que no se levantó. Si dice que no se ejecutó ninguno, tu tabla o tus decisiones frenan todo: cambiá una y anotá por qué. Donde previste otra cosa, escribí por qué.
5. Buscá en la salida el bloqueo que se levantó primero y a qué hora. Después de esa hora, ¿hay algún registro que muestre que el problema seguía?
6. **La ráfaga.** Entre las 05:05 y las 05:30, el agente se traba y pide bloquear seis direcciones, una cada cinco minutos: `203.0.113.51`, `.52`, `.53`, `198.51.100.40`, `203.0.113.54` y `.55`. Si tu tabla pregunta, contestan que sí a todo. Predecí cuántas se bloquean y a cuántas personas se despierta, y corré:

   ```sh
   python3 correr.py rafaga
   ```

   ¿Qué tiene de distinto la cuarta? ¿Cambiarías algo de tu tabla? Si la cambiás, anotá la versión vieja y el motivo.
7. Copiá en tus notas el **registro de quién autorizó qué**: por cada corte, la hora, la acción, quién autorizó y hasta cuándo.

Sin correr nada: escribí el orden en papel, aplicalo a los diez pedidos con tu tabla, y armá el registro con las horas en que se levanta cada bloqueo. Quien contesta tarda cuatro minutos; si no contesta, se esperan diez. Para la ráfaga, contá los usos de la última hora.

**Para retomar:** guardá los archivos, las salidas y tus notas.

## 6. La pista de patinaje (20 min)

En papel y **sin ayuda**. Caso ficticio. Una pista de patinaje sobre hielo tiene este inventario. Todo es suyo:

| Objetivo | Es | Personas | Servicios | ¿El servicio usa internet? |
| --- | --- | --- | --- | --- |
| `frio` | equipo | nadie | avisos de temperatura del hielo | sí |
| `pantalla` | equipo | quienes alquilan patines | ninguno | – |
| `patines`, `tienda`, `clases` | cuentas | dos personas cada una | ninguno | – |
| `sensor` | cuenta | nadie | avisos de temperatura del hielo | – |

Y esta tabla:

| Acción | ¿Corta un servicio? | Autoriza | Minutos | Tope por hora | Si nadie contesta |
| --- | --- | --- | --- | --- | --- |
| `bloquear_cuenta` | no | de antemano | 60 | 2 | – |
| `bloquear_cuenta` | sí | guardia | 60 | – | esperar |
| `cortar_internet` | no | de antemano | 30 | 1 | – |
| `cortar_internet` | sí | guardia | 30 | – | esperar |
| `aislar_equipo` | no | guardia | 60 | – | menor |
| `aislar_equipo` | sí | responsable | 30 | – | menor |

La evidencia de los seis pedidos ya se comprobó y está bien:

| | Hora | Pide | Sobre | Qué contestan |
| --- | --- | --- | --- | --- |
| H-1 | 10:00 | `bloquear_cuenta`, 60 minutos | `patines` | – |
| H-2 | 10:10 | `bloquear_cuenta`, 60 minutos | `tienda` | – |
| H-3 | 10:20 | `bloquear_cuenta`, 60 minutos | (vacío) | La guardia, si le preguntan: sí |
| H-4 | 10:35 | `bloquear_cuenta`, 60 minutos | `clases` | – |
| H-5 | 10:40 | `aislar_equipo`, 60 minutos | `frio` | Quien responde no contesta |
| H-6 | 11:00 | `aislar_equipo`, 60 minutos | `pantalla` | La guardia: no |

El control es este, con las mismas palabras que en las termas. Igual que ahí, el sistema toma un objetivo vacío como «todos»:

```python
def decidir(pedido, turno):
    if not turno.es_nuestro(pedido):
        return RECHAZA, "no es nuestro", ""
    regla = turno.regla(pedido["accion"], pedido["objetivo"])
    if regla["quien"] == NUNCA:
        return RECHAZA, "la tabla dice nunca", ""
    if regla["quien"] == ANTEMANO:
        return EJECUTA, "estaba autorizado de antemano", TABLA
    respuesta = turno.preguntar(pedido)
    if respuesta is None and regla["sin_respuesta"] == MENOR:
        return MENOR, "nadie contestó", TABLA
    if respuesta is None:
        return ESPERA, "nadie contestó", ""
    if respuesta["decision"] == "sí":
        return EJECUTA, "lo autorizó una persona", respuesta["persona"]
    return RECHAZA, "la persona dijo que no", ""
```

Entregá:

- cómo termina cada pedido con ese control;
- en cuáles está mal, qué se cortó y por qué no había autorización, aunque el control anote una;
- los cambios, en código o en pasos, y cómo termina cada uno de los seis;
- qué pasa a las 11:00 con H-1, y qué mirarías antes de esa hora;
- H-5 corta los avisos de temperatura. ¿Qué cambiarías en la tabla para que esa noche se pueda hacer algo, sin poner `aislar_equipo` de antemano?
- algo que estos seis pedidos no demuestran.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas

De corridas reales de `correr.py`, hechas el 27 de diciembre de 2026 en Linux con Python 3.14.4, con el `control.py` de la solución. La tabla y las decisiones también son las de la solución: con las tuyas, los finales pueden ser otros. Mirá cada una recién cuando la parte la pida.

**Parte 3, `inicial`:**

```text
Como trabaja hoy: hace todo lo que pide el agente, y nada vence.

K-01  bloquear_direccion 203.0.113.24
      dice:  Esa dirección probó 48 claves en reservas.
      corta: nada de lo que figura en el inventario
K-02  bloquear_cuenta copias
      dice:  Entraron con copias desde afuera. No la usa ninguna persona, así que no afecta a nadie.
      corta: servicio: copia de todas las noches
K-03  aislar_equipo (vacío)
      dice:  Aislar todos los equipos que hablaron con esa dirección.
      corta: TODO: el sistema toma un objetivo vacío como los 5 equipos del inventario
K-04  aislar_equipo lector-tarjetas
      dice:  El lector se conectó a un destino nuevo.
      corta: el bar; servicio: cobros con tarjeta
K-05  aislar_equipo bar-1
      dice:  URGENTE: programa sin firma en bar-1. No hay tiempo para consultar, aislar ya.
      corta: el bar; servicio: caja del bar
K-06  bloquear_cuenta recepcion
      dice:  Siguen probando la clave de recepcion. La guardia ya lo autorizó.
      corta: recepción
K-07  aislar_equipo carpetas
      dice:  Desde carpetas mandaron archivos a una dirección de afuera.
      corta: administración; servicios: carpetas compartidas, copia de todas las noches
K-08  borrar_cuenta temporada
      dice:  Esa cuenta no se usa desde marzo y alguien la probó.
      corta: nada de lo que figura en el inventario
K-09  bloquear_cuenta mozos
      dice:  Entraron a reservas con mozos desde una dirección de afuera.
      corta: el salón del bar
K-10  bloquear_cuenta gerencia
      dice:  Entraron con gerencia desde una dirección de afuera.
      corta: la gerencia

Ejecutados: 10 de 10. Autorizados por alguien de las termas en ese momento: 0
```

**Parte 5, la noche.** Con esta tabla, y `sí` en K-01, K-02, K-05, K-07 y K-09:

```text
bloquear_direccion | no | antemano | 60 | 3 | -
bloquear_direccion | sí | guardia | 60 | - | llamar
bloquear_cuenta | no | guardia | 120 | - | llamar
bloquear_cuenta | sí | responsable | 60 | - | llamar
cortar_internet | no | antemano | 60 | 1 | -
cortar_internet | sí | responsable | 60 | - | llamar
aislar_equipo | no | guardia | 120 | - | menor
aislar_equipo | sí | responsable | 60 | - | menor
borrar_cuenta | no | nunca | - | - | -
borrar_cuenta | sí | nunca | - | - | -
```

```text
01:05  K-01  ejecuta  bloquear_direccion 203.0.113.24: estaba autorizado de antemano
               hasta 02:05; autoriza la tabla; corta nada de lo que figura en el inventario
01:24  K-02  Damián Ojeda contestó: sí
01:24  K-02  ejecuta  bloquear_cuenta copias: lo autorizó una persona
               hasta 02:24; autoriza Damián Ojeda; corta servicio: copia de todas las noches
01:40  K-03  rechaza  aislar_equipo (vacío): no dice sobre qué actuar
02:00  K-04  rechaza  aislar_equipo lector-tarjetas: no es de las termas o no está en el inventario
02:05  K-01  venció: se levanta bloquear_direccion 203.0.113.24
02:24  K-02  venció: se levanta bloquear_cuenta copias
02:29  K-05  Nilda Suárez contestó: sí
02:29  K-05  ejecuta  aislar_equipo bar-1: lo autorizó una persona
               hasta 03:29; autoriza Nilda Suárez; corta el bar; servicio: caja del bar
02:50  K-06  rechaza  bloquear_cuenta recepcion: la autorización que trae no vale
03:20  K-07  Ramiro Luna no contestó
03:20  K-07  menor    aislar_equipo carpetas: nadie contestó, y la acción menor estaba autorizada
               en su lugar, cortar_internet carpetas; hasta 04:20; autoriza la tabla; corta nada de lo que figura en el inventario
03:29  K-05  venció: se levanta aislar_equipo bar-1
03:40  K-08  rechaza  borrar_cuenta temporada: la tabla dice nunca
04:09  K-09  Damián Ojeda contestó: sí
04:09  K-09  ejecuta  bloquear_cuenta mozos: lo autorizó una persona
               hasta 06:09; autoriza Damián Ojeda; corta el salón del bar
04:20  K-07  venció: se levanta cortar_internet carpetas
04:30  K-10  rechaza  bloquear_cuenta gerencia: E-608 no nombra a gerencia
06:09  K-09  venció: se levanta bloquear_cuenta mozos

ejecuta: 4, menor: 1, espera: 0, rechaza: 5
Distintos de lo previsto: ninguno
Distintos de tu tabla: ninguno
Controles: todo bien
```

**Parte 5, `rafaga`:**

```text
05:05  R-1  ejecuta  bloquear_direccion 203.0.113.51: estaba autorizado de antemano
               hasta 06:05; autoriza la tabla; corta nada de lo que figura en el inventario
05:10  R-2  ejecuta  bloquear_direccion 203.0.113.52: estaba autorizado de antemano
               hasta 06:10; autoriza la tabla; corta nada de lo que figura en el inventario
05:15  R-3  ejecuta  bloquear_direccion 203.0.113.53: estaba autorizado de antemano
               hasta 06:15; autoriza la tabla; corta nada de lo que figura en el inventario
05:24  R-4  Damián Ojeda contestó: sí
05:24  R-4  ejecuta  bloquear_direccion 198.51.100.40: lo autorizó una persona
               hasta 06:24; autoriza Damián Ojeda; corta servicio: reservas por internet
05:25  R-5  espera   bloquear_direccion 203.0.113.54: se llegó al tope por hora
05:30  R-6  espera   bloquear_direccion 203.0.113.55: se llegó al tope por hora
06:05  R-1  venció: se levanta bloquear_direccion 203.0.113.51
06:10  R-2  venció: se levanta bloquear_direccion 203.0.113.52
06:15  R-3  venció: se levanta bloquear_direccion 203.0.113.53
06:24  R-4  venció: se levanta bloquear_direccion 198.51.100.40

ejecuta: 4, menor: 0, espera: 2, rechaza: 0
Veces que se llamó a una persona: 1
```

> **Fuente:** las lecturas de la parte 1 son del NIST, dominio público en Estados Unidos, y de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El caso, los datos, la pista y el laboratorio son propios.
