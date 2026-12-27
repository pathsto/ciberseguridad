Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Una misma forma

| Archivo | Líneas | Eventos | Rechazadas | Repiten a otra |
| --- | --- | --- | --- | --- |
| `puerta.txt` | 25 | 25 | 0 | 3 |
| `ingresos.csv` | 25, sin los títulos | 25 | 0 | 0 |
| `agente.jsonl` | 10 | 9 | 1 | 0 |
| **Total** | **60** | **59** | **1** | **3** |

- **La rechazada** es la séptima de `agente.jsonl`: está cortada en `pedido_por`. La hora se alcanza a leer, 22:20:33 en la zona −03:00: es la **01:20:33 UTC del 6 de mayo**. Rechazada no quiere decir perdida: la vas a necesitar en la parte 4.
- **Las repetidas** son de `lector-camara`: la señal de las 23:00:02 UTC y las aperturas de las 23:05:40 y las 23:44:10. Llegaron otra vez a las 23:58:31. Se repite también la señal, que es una por hora: es el mismo lote otra vez, no tres hechos nuevos.
- **`bloqueado`** no está en la ficha. Va como «desconocido», o con el valor tal como vino y marcado aparte. No es un éxito, y tampoco sabemos si es un fallo.
- **La última apertura de la oficina** es la de las **03:05:00 UTC del 6 de mayo**. La última línea del archivo es de las 00:18:05: llegó tarde.

También valen las cuentas con los títulos de `ingresos.csv`, o con la rechazada contada de otra forma, si lo aclaraste.

**El objetivo 1 queda en «logrado»** si coinciden las cuentas, las tres repetidas y las dos horas, si dijiste por qué se rechaza esa línea y qué muestra que es el mismo lote, y si `bloqueado` no quedó como éxito ni como fallo.

## 2. Quién está detrás

| Identidad | Eventos, sin las señales |
| --- | --- |
| Ofelia | 9 |
| Silvio | 8 |
| Tadea | 4 |
| Ramiro | 3 |
| `pregonero` | 3 |
| **Con una identidad** | **27** |
| `caja`, compartida: queda dudoso | 1 |
| `soporte`, sin dueño conocido | 1 |
| **Total** | **29** |

El total sale de los 59 eventos menos 30 señales, contando la señal repetida. Las dos aperturas repetidas están contadas. Sin ellas son 27 en total, 8 de Ofelia y 7 de Silvio: también vale, si lo aclaraste.

**La tarjeta `T-30`** cambió de manos a las 23:30:00 UTC. La apertura de las 22:41:00 es de Ramiro. Las de las 23:52:30 y las 03:05:00 son de Tadea.

**El objetivo 2 queda en «logrado»** si las cuentas coinciden, si las tres aperturas de `T-30` son de quien corresponde y si `caja` y `soporte` no quedaron a nombre de una persona.

## 3. Los once ingresos

| Hora UTC | Equipo | Cuenta | Grupo | Motivo |
| --- | --- | --- | --- | --- |
| 22:09:30 | `balanza` | `osalas` | con apertura | Ofelia, 22:05:10 |
| 22:25:11 | `facturas` | `osalas` | sin apertura | La de las 22:05:10 quedó afuera por un segundo. Hay señal de las 22 |
| 22:50:00 | `facturas` | `rquinto` | con apertura | Ramiro, 22:41:00: la `T-30` todavía era suya |
| 23:30:20 | `facturas` | `silvio` | con apertura | Silvio, 23:10:20: 20 minutos justos |
| 23:58:00 | `balanza` | `rquinto` | sin apertura | La apertura de las 23:52:30 con `T-30` ya era de Tadea. Hay señal de las 23 |
| 00:25:00 | `facturas` | `osalas` | con apertura | Ofelia, 00:18:05 |
| 00:30:00 | `balanza` | `caja` | no se puede decidir | La cuenta es de dos personas. Ofelia había abierto y Silvio no |
| 01:12:00 | `facturas` | `silvio` | no se puede decidir | Falta la señal de la 01 |
| 02:08:00 | `balanza` | `silvio` | con apertura | Silvio, 02:03:40. Falta la señal de la 01, y no importa: la apertura está |
| 02:15:00 | `facturas` | `tmora` | no se puede decidir | Los 20 minutos empiezan a la 01:55, y de esa hora no hay datos |
| 03:20:00 | `facturas` | `soporte` | no se puede decidir | No se sabe de quién es la cuenta |

Son 5 con apertura, 2 sin apertura y 4 que no se pueden decidir. `bloqueado`, de las 02:50, y el fallo de las 22:08:50 no entran: no son ingresos con éxito.

**A las 00:50 UTC** habrías contestado «no se puede decidir» para el ingreso de las 00:25. La apertura de las 00:18:05 llegó a las 03:20:10, junto con la señal de las 00. A las 00:50 no estaba ninguna de las dos: no había datos de esa hora. Con decir una de las dos cosas alcanza: que faltaba la señal o que no había llegado ningún dato de las 00.

**Una explicación sin nada raro** para un «sin apertura»: Ramiro había abierto a las 22:41 y pudo quedarse adentro. También pudo pasar cuando otra persona abrió. El lector no anota quién sale ni cuánta gente pasa. Vale cualquier otra que el lector no pueda descartar.

### Una regla en SQL

Supone una vista `con_identidad`, con los eventos que no son señales unidos a la identidad que valía a su hora, y la columna `tipo` de `identidades.csv`:

```sql
WITH entradas AS (
  SELECT *, CAST(strftime('%s', hora) AS INTEGER) AS s FROM con_identidad
  WHERE accion = 'ingreso' AND resultado = 'éxito' AND repite IS NULL
), aperturas AS (
  SELECT *, CAST(strftime('%s', hora) AS INTEGER) AS s FROM con_identidad
  WHERE equipo = 'lector-oficina' AND accion = 'abierta'
)
SELECT n.id, n.hora, n.equipo, n.actor, n.identidad,
  CASE
    WHEN n.identidad IS NULL OR n.tipo LIKE 'compartida%' THEN 'no se puede decidir'
    WHEN EXISTS (SELECT 1 FROM aperturas AS a
                 WHERE a.identidad = n.identidad AND n.s - a.s BETWEEN 0 AND 1200) THEN 'con apertura'
    WHEN (SELECT COUNT(DISTINCT substr(v.hora, 1, 13)) FROM eventos AS v
          WHERE v.equipo = 'lector-oficina' AND v.accion = 'señal'
            AND substr(v.hora, 1, 13) IN (substr(n.hora, 1, 13), strftime('%Y-%m-%dT%H', n.hora, '-1200 seconds')))
       < CASE WHEN substr(n.hora, 1, 13) = strftime('%Y-%m-%dT%H', n.hora, '-1200 seconds') THEN 1 ELSE 2 END
      THEN 'no se puede decidir'
    ELSE 'sin apertura'
  END AS grupo
FROM entradas AS n ORDER BY n.hora;
```

En pasos también vale:

1. Tomar un ingreso con éxito. Buscar de quién es la cuenta a esa hora. Si no tiene dueño o es compartida: no se puede decidir.
2. Restar 20 minutos. Buscar una apertura de `lector-oficina` desde ahí hasta el ingreso, con los bordes, cuya tarjeta era de esa persona a la hora de la apertura. Si hay: con apertura.
3. Si no hay, mirar qué horas de reloj toca ese plazo: una o dos. Si falta la señal de `lector-oficina` de alguna: no se puede decidir. Si están todas: sin apertura.

### Probá la tuya

Otra noche, con las mismas identidades. `lector-oficina` tiene la señal de las 22, las 23, las 00 y las 02. Falta la de la 01.

| | Aperturas de `lector-oficina` | Ingreso con éxito | Grupo |
| --- | --- | --- | --- |
| A | `T-30`, 23:28:00 | `tmora`, 23:45:00 | sin apertura: a las 23:28 la tarjeta era de Ramiro |
| B | `T-21`, 22:30:00 y 22:34:00 | `osalas`, 22:40:00 | con apertura, una sola vez |
| C | `T-12`, 22:50:30 | `silvio`, 22:50:00 | sin apertura: abrió después |
| D | ninguna | `osalas`, 02:20:00 | sin apertura: los 20 minutos empiezan justo a las 02:00:00, que tiene señal |
| E | ninguna | `osalas`, 02:19:59 | no se puede decidir: el primer segundo cae en la hora sin datos |
| F | ninguna | `caja`, 23:10:00 | no se puede decidir |
| G | ninguna. En `lector-camara`, `T-12`, 22:50:00 | `silvio`, 23:00:00 | sin apertura: abrió la cámara y no la oficina |

El día es el 5 de mayo hasta las 23:59 y el 6 desde las 00:00. Cada fila es un caso separado.

**El objetivo 3 queda en «logrado»** si los once coinciden, cada uno con un motivo que se pueda ir a mirar, si tu regla da estos siete y si explicaste el ingreso de las 00:25 y el «sin apertura».

## 4. Las seis preguntas

| | Respuesta | Con qué se sostiene |
| --- | --- | --- |
| 1 | **Se puede:** 4 veces | `lector-camara`, a las 22:30:15, 23:05:40, 23:44:10 y 02:40:00. Tiene las seis señales. Con las repetidas darían 6, y está mal |
| 2 | **Se puede en parte:** `T-21`, `T-30` y `T-12` | De la hora de la 01:00 a las 02:00 no hay datos: falta la señal |
| 3 | **No se puede** | `lector-muelle` no mandó nada, ni una señal |
| 4 | **Se puede:** ninguna cuenta registrada | `balanza` tiene la señal de la 01:00:01 y ningún ingreso en esa hora |
| 5 | **Se puede en parte:** la de las 23:40:12 la pidió `tmora` | La línea rechazada muestra otra lectura del mismo archivo, a la 01:20:33, y está cortada justo donde iba quién la pidió |
| 6 | **No se puede** | Esa fuente anota lecturas y no cambios. Que no haya cambios anotados no dice nada |

Las preguntas 3 y 6 no se pueden por motivos distintos. En la 3 falta que el lector mande. En la 6 falta que alguien anote los cambios.

Si en la 4 escribiste «no entró nadie», corregilo: no hubo ingresos **registrados**. Alcanza con aclarar que hablás de lo registrado, o que esa hora tiene señal.

**El objetivo 4 queda en «logrado»** si coinciden las seis respuestas y cada una tiene su línea, su cuenta o lo que falta.

## 5. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** buscá la línea en el archivo. Vale lo que está ahí.

**Lo que esto no demuestra:** las cuentas y los once grupos se comprobaron con un programa sobre estos archivos, y también los siete casos nuevos. No prueban que la regla ande con cualquier registro: por ejemplo, supone que una señal vale por la hora entera.

> **Fuente:** el caso, los registros y las consultas son propios.
