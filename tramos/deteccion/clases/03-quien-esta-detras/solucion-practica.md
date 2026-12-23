# Solución de referencia

Tus frases pueden ser otras. Lo que tiene que coincidir son las filas, los números y qué dato decide cada caso. Las salidas son reales, de macOS con Python 3.14.3, el 23 de diciembre de 2026.

**El club de remo, de la lectura 3.** Se sostiene que los 340 eventos salieron una vez cada uno y que los grupos suman. No se sostiene que las 310 atribuciones sean correctas: la cuenta no lo mira. Primero, averiguar en qué zona está la baja de las 18:00 y revisar los eventos de esa cuenta cercanos a esa hora.

## 1. La lectura y los papeles

- **Qué se anota de cada préstamo:** la dirección IP, la dirección MAC, que identifica a la placa de red, y la hora.
- **Hasta dónde llega:** hasta un equipo. No nombra a una persona ni a una cuenta.
- **Qué cuidado pide:** alguien dentro de la red pudo falsificar su MAC o su dirección IP.
- **Las predicciones:** tres nombres llevan a Irene: `ipaz` en los ingresos, `irene` en la base y `P-21` en el agente. `fichas` significa cosas distintas en los ingresos y en la base: es una persona en los primeros y el agente en la segunda.

## 2. La tabla

Son 17 filas: las tres que venían y 14 nuevas. El orden no importa.

```text
identidad,fuente,nombre,desde,hasta
irene-paz,ingresos,ipaz,2026-03-02T12:00:00Z,
tomas-luna,ingresos,tluna,2026-03-02T12:00:00Z,
mostrador (compartida),ingresos,mostrador,2026-03-02T12:00:00Z,
copias,ingresos,copias,2026-03-02T12:00:00Z,
rocio-vera,ingresos,fichas,2026-08-03T12:00:00Z,2026-12-02T13:00:00Z
tomas-luna,ingresos,fichas,2026-12-02T13:00:00Z,
irene-paz,base,irene,2026-03-02T12:00:00Z,
rocio-vera,base,rocio,2026-03-02T12:00:00Z,2026-12-02T21:00:00Z
asistente-catalogo,base,fichas,2026-10-01T12:00:00Z,
puesto-1,flujos,10.6.1.20,2026-11-30T11:00:00Z,2026-12-01T21:00:00Z
bibliobus,flujos,10.6.1.20,2026-12-01T22:30:00Z,2026-12-03T15:00:00Z
puesto-1,flujos,10.6.1.21,2026-12-01T22:40:00Z,
bibliobus,flujos,10.6.1.22,2026-12-03T15:05:00Z,
asistente-catalogo,agente,asistente-catalogo,2026-10-01T12:00:00Z,
irene-paz,agente,P-21,2026-12-01T13:00:00Z,2026-12-01T15:00:00Z
tomas-luna,agente,P-22,2026-12-03T13:00:00Z,2026-12-03T14:00:00Z
mostrador (compartida),agente,P-23,2026-12-02T17:00:00Z,2026-12-02T18:00:00Z
```

Las que más se prestan a error:

- **`fichas`, en los ingresos.** La baja de Rocío (`M10`) y el alta de Tomás (`M11`) son a las 10:00 locales: 13:00 UTC. La misma hora va en el «hasta» de una fila y en el «desde» de la otra, y no se pisan, porque «hasta» no entra.
- **`fichas`, en la base.** Es la cuenta del agente (`M8`). Se llama igual que la otra y no tiene nada que ver.
- **`rocio`, en la base.** `M12` la da de baja a las 18:00 locales: 21:00 UTC.
- **`mostrador`.** Una sola fila, marcada. `P-23` se pidió desde esa cuenta, así que lleva la misma identidad.
- **`10.6.1.20`.** Entre las 21:00 y las 22:30 del 1 de diciembre no la tenía nadie. No se completa ese rato con el equipo anterior ni con el que sigue.
- **Las direcciones llevan a equipos.** Los papeles no dicen quién usaba cada computadora.

`fichas` no va marcada porque la usó una persona por vez, y se sabe a qué hora cambió. Lo que hace compartida a `mostrador` es que nadie anotó quién la usaba en cada momento.

## 3. Las doce predicciones

| Evento | Quién actuó | A pedido de quién | Grupo | Qué lo decide |
| --- | --- | --- | --- | --- |
| `ingresos.log:41` | irene-paz | | una identidad | `ipaz` es de Irene desde marzo |
| `base.csv:15` | irene-paz | | una identidad | `irene` en la base, vigente |
| `ingresos.log:48` | mostrador (compartida) | | dudoso | La usan tres personas, sin anotar cuándo |
| `agente.jsonl:16` | asistente-catalogo | irene-paz | una identidad | `P-21` estaba vigente a las 14:30 |
| `base.csv:17` | asistente-catalogo | | una identidad | En la base, `fichas` es del agente. Esa fuente no dice a pedido de quién |
| `flujos.csv:22` | puesto-1 | | una identidad | `D1` termina a las 21:00, diez minutos después |
| `flujos.csv:24` | ninguna | | sin identidad | Cae entre `D1` y `D2` |
| `ingresos.log:115` | rocio-vera | | una identidad | A las 12:41 todavía no había cambiado de dueño. La línea trae también una dirección, pero quien actuó es la cuenta |
| `ingresos.log:119` | tomas-luna | | una identidad | Las 13:00:00 justas ya son del segundo período |
| `flujos.csv:42` | bibliobus | | una identidad | `D2`. Es la misma dirección que en `flujos.csv:22`, con otro equipo |
| `agente.jsonl:44` | asistente-catalogo | mostrador (compartida) | una identidad | Actuó el agente; lo dudoso es quién lo pidió |
| `base.csv:64` | ninguna | | sin identidad | La cuenta `rocio` estaba dada de baja desde el día anterior |

De los doce, nueve tienen una identidad, dos no tienen ninguna y uno es dudoso.

`agente.jsonl:16` y `base.csv:17` parecen contar el mismo cambio: la misma ficha, con cinco segundos de diferencia. Es una buena sospecha, pero sale de la cercanía en el tiempo, no de la tabla de identidades. Por eso no se copia a Irene en `base.csv:17`.

## 4. La unión

Las dos uniones completas:

```sql
LEFT JOIN identidades AS a
    ON a.fuente = e.fuente
    AND a.nombre = COALESCE(e.actor, e.origen)
    AND a.desde <= e.hora
    AND (a.hasta IS NULL OR e.hora < a.hasta)
LEFT JOIN identidades AS p
    ON p.fuente = e.fuente
    AND p.nombre = e.en_nombre_de
    AND p.desde <= e.hora
    AND (p.hasta IS NULL OR e.hora < p.hasta)
```

**Sin completar**, la consulta une cada evento con todas las identidades de su fuente:

```text
filas  eventos
92     20
(1 fila)
```

**Completa**, da esto:

```text
id                quien                   a_pedido_de             grupo
ingresos.log:19   copias                  NULL                    una identidad
ingresos.log:41   irene-paz               NULL                    una identidad
base.csv:15       irene-paz               NULL                    una identidad
ingresos.log:48   mostrador (compartida)  NULL                    dudoso
agente.jsonl:16   asistente-catalogo      irene-paz               una identidad
base.csv:17       asistente-catalogo      NULL                    una identidad
flujos.csv:22     puesto-1                NULL                    una identidad
flujos.csv:24     NULL                    NULL                    sin identidad
ingresos.log:115  rocio-vera              NULL                    una identidad
ingresos.log:119  tomas-luna              NULL                    una identidad
flujos.csv:42     bibliobus               NULL                    una identidad
agente.jsonl:44   asistente-catalogo      mostrador (compartida)  una identidad
ingresos.log:168  copias                  NULL                    una identidad
ingresos.log:169  copias                  NULL                    una identidad
base.csv:61       NULL                    NULL                    sin identidad
base.csv:64       NULL                    NULL                    sin identidad
agente.jsonl:65   asistente-catalogo      tomas-luna              una identidad
agente.jsonl:66   asistente-catalogo      NULL                    una identidad
flujos.csv:68     puesto-1                NULL                    una identidad
ingresos.log:209  mostrador (compartida)  NULL                    dudoso
(20 filas)
```

**La cuenta de control:**

```text
eventos
20
(1 fila)
filas  eventos
20     20
(1 fila)
grupo          eventos
dudoso         2
sin identidad  3
una identidad  15
(3 filas)
```

15 + 3 + 2 = 20, y hay tantas filas como eventos distintos. Al terminar las partes 2, 3 y 4, `bash check.sh` muestra:

```text
Tabla: todos los nombres y los períodos coinciden con los papeles.
Predicción: los doce eventos coinciden.
Unión: cada evento sale una vez y con quien corresponde, en Amancay y en 40 bases más.
```

**Lo que lleva a Irene:**

```text
id               hora                  fuente    actor               a_pedido_de
ingresos.log:41  2026-12-01T12:05:10Z  ingresos  ipaz                NULL
base.csv:15      2026-12-01T13:40:00Z  base      irene               NULL
agente.jsonl:16  2026-12-01T14:30:00Z  agente    asistente-catalogo  irene-paz
(3 filas)
```

De las dos primeras se puede escribir que lo hizo la cuenta de Irene. De `agente.jsonl:16`, no: lo hizo el agente, con un permiso que pidió Irene.

### Lo que pasa al romperla

**Con `<=`**, `ingresos.log:119` sale dos veces, porque las 13:00:00 entran en los dos períodos:

```text
filas  eventos
21     20
(1 fila)
```

**Sin `a.hasta IS NULL OR`**, todo lo vigente queda sin identidad:

```text
grupo          eventos
sin identidad  17
una identidad  3
(2 filas)
```

Es el que no se nota comparando filas con eventos: siguen siendo 20 y 20. Se nota en los grupos, y al buscar un evento que uno ya conoce.

**Sin la fuente**, tres eventos salen dos veces, porque `fichas` existe en los ingresos y en la base:

```text
filas  eventos
23     20
(1 fila)
id                veces
base.csv:17       2
ingresos.log:115  2
ingresos.log:119  2
(3 filas)
id           quien
base.csv:17  asistente-catalogo
base.csv:17  rocio-vera
(2 filas)
```

`base.csv:17` lo hizo el agente. Sin esa condición, también figura Rocío.

## 5. Romper la tabla

**Con la hora sin convertir**, la cuenta de control da lo mismo que antes, 20 y 20, y Rocío desaparece:

```text
id                quien
ingresos.log:115  tomas-luna
ingresos.log:119  tomas-luna
(2 filas)
```

`ingresos.log:115` es de las 12:41 UTC. Con el cambio puesto a las 10:00 UTC, ya le toca a Tomás. Nada avisa: `pisados.sql` tampoco da filas para `fichas`, porque los dos períodos se movieron juntos.

**Sin la baja de Rocío**, `ingresos.log:119` sale dos veces, y la cuenta da 21 filas para 20 eventos:

```text
id                quien
ingresos.log:115  rocio-vera
ingresos.log:119  rocio-vera
ingresos.log:119  tomas-luna
(3 filas)
```

`pisados.sql` muestra el par:

```text
fuente    nombre  una         otra
ingresos  fichas  rocio-vera  tomas-luna
(1 fila)
```

Si nadie hubiera usado `fichas` después del cambio, la cuenta de control habría cerrado igual. `pisados.sql` lo encuentra sin necesitar un evento. Con la tabla buena, no da ninguna fila:

```text
fuente  nombre  una  otra
(0 filas)
```

**En dos frases, por ejemplo:** la cuenta de control encuentra eventos perdidos o repetidos, y `pisados.sql`, períodos que se pisan aunque no haya eventos. Ninguno de los dos encuentra una hora mal copiada, una cuenta compartida sin marcar o un papel que dice algo falso.

## 6. El observatorio de aves

**1. Las filas.** Son cuatro: tres períodos para la tarjeta y una sola fila para la cuenta.

| identidad | fuente | nombre | desde | hasta |
| --- | --- | --- | --- | --- |
| delia | puerta | tarjeta 30 | 2026-09-21T10:00:00Z | 2026-09-21T11:00:00Z |
| ada | puerta | tarjeta 30 | 2026-09-21T13:00:00Z | 2026-09-21T14:30:00Z |
| bruno | puerta | tarjeta 30 | 2026-09-21T14:00:00Z | 2026-09-21T15:00:00Z |
| bruno (compartida) | estación | `bruno` | marzo de 2026 | |

**2. Los eventos.**

| | Quién actuó | A pedido de quién | Grupo | Qué lo decide |
| --- | --- | --- | --- | --- |
| 1 | delia | | una identidad | Firmó de 10:00 a 11:00 |
| 2 | bruno (compartida) | | dudoso | La usan los tres, sin anotar |
| 3 | ninguna | | sin identidad | Bruno la devolvió a las 12:00 justas, y Ada la recibió a las 15:00 |
| 4 | avisador | delia | una identidad | `K-3` valía hasta las 13:00 |
| 5 | ada o bruno | | dudoso | Los dos períodos se pisan de 14:00 a 14:30 |
| 6 | avisador | ninguna | una identidad | Se sabe quién actuó. `K-3` ya había terminado |
| 7 | delia | | una identidad | La cuenta es solo suya y está vigente |

**3. La cuenta de control.** Una identidad: 4 (1, 4, 6 y 7). Sin identidad: 1 (3). Dudosos: 2 (2 y 5). 4 + 1 + 2 = 7.

**4. El evento 5.** La unión daría dos filas, una con Ada y otra con Bruno, y la cuenta dejaría de cerrar: 8 filas para 7 eventos. Habría que preguntar a qué hora devolvió Ada la tarjeta y a qué hora la tomó Bruno, y corregir el cuaderno si se puede. Si no, va una sola vez a los dudosos, con los dos nombres como candidatos. No se elige al último que firmó.

**5. El evento 7.** «A las 16:05, la cuenta `delia` cambió el conteo 9». La licencia no cambia la tabla: la cuenta seguía siendo suya. Tampoco prueba que no haya sido ella, porque pudo entrar igual. Es un motivo para preguntar.

**6. El comentario.** Es al revés. A la tarjeta 30 la usan varias personas, de a una y con firma, así que casi siempre se sabe quién la tenía. `bruno` lleva el nombre de una persona, y la usan tres sin anotar. No decide lo que dice la etiqueta, sino si se puede separar cuándo la tuvo cada uno.

## La reserva 52

Leé esto después de volver a tu respuesta, en la entrega.

No se sabe quién la borró: la cuenta `rocio` estaba dada de baja desde el día anterior. `fichas` entró en el ómnibus cuando ya era de Tomás. `mostrador` la usan tres personas. `10.6.1.20` fue de `puesto-1` y después de `bibliobus`: sin la hora no se sabe de cuál. Lo primero es averiguar si la baja de `rocio` se hizo de verdad.
