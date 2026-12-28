# Que corra no dice que conteste

## Lo que revisa la base y lo que no

Que una consulta corra dice que está bien escrita para esa base y que tenía permiso. La base no conoce tu pregunta. Si la consulta mira otro horario, contesta sobre ese otro horario, sin avisar.

Por eso se compara la pregunta con la consulta en cuatro puntos:

| Punto | Qué mirar | Cómo falla sin dar error |
| --- | --- | --- |
| **El período** | En qué hora está la pregunta y en qué hora está la base | La pregunta usa la hora del lugar y la base guarda **UTC**, la hora común de referencia |
| **Qué es una fila** | Si cada fila del resultado es una cosa de las que se cuentan | Al unir con otra tabla, una fila sale repetida por cada pareja que encuentra |
| **Los vacíos** | Qué pasa con las filas que no tienen ese dato | `NULL` quiere decir «no se sabe». Una comparación con `NULL` no es verdadera, y la fila queda afuera |
| **Dónde termina** | Si algo corta la lista | Un `LIMIT` devuelve esa cantidad y nada más, aunque haya otras |

Ninguna de esas cosas es un error por sí sola. Un `LIMIT 1` está bien si preguntaste por el último. Sacar repetidos está bien si preguntaste por cuentas distintas. Depende de la pregunta.

## La prueba: pocas filas contadas a mano

Mirar el SQL no alcanza, porque se lee lo que uno espera. Se elige un período con pocas filas, se cuenta a mano **antes** de ver el resultado, y se compara.

Si no coinciden, algo está mal en la consulta o en tu cuenta. Si coinciden, la consulta pasó esa prueba, con esas filas. Puede fallar con otras, por ejemplo si ninguna tenía un vacío.

## Un caso resuelto

Caso ficticio. En la fábrica de barriletes la hora local va tres horas atrás de UTC. Preguntan: **¿cuántas veces se abrió el depósito el lunes 7 de 19:00 a 21:00?**

| id | hora (UTC) | puerta | tarjeta |
| --- | --- | --- | --- |
| 1 | 7, 21:40 | depósito | T-4 |
| 2 | 7, 22:15 | depósito | T-2 |
| 3 | 7, 23:05 | oficina | T-4 |
| 4 | 7, 23:50 | depósito | T-4 |
| 5 | 8, 00:30 | depósito | T-9 |

**A mano:** de 19:00 a 21:00 es de 22:00 a 00:00 en UTC. Entran la 2 y la 4: son **2**.

**Primera consulta del agente:** busca el depósito de 19:00 a 21:00, sin convertir. Da **0**. En UTC, a esas horas no hubo nada. Es una respuesta correcta a otra pregunta.

**Segunda consulta:** convierte bien, y une con la tabla de tarjetas para mostrar el nombre. Da **3**. La tarjeta T-4 la comparten dos personas, así que la apertura 4 sale dos veces.

**Corrección:** el período en UTC y sin unir, porque para contar aperturas no hace falta el nombre. Da 2.

## Uno para completar

Preguntan: **¿cuántas aperturas del depósito no fueron con la tarjeta T-9? Las que no tienen tarjeta anotada también cuentan.** El agente escribió:

```sql
SELECT id FROM aperturas
WHERE puerta = 'depósito' AND tarjeta <> 'T-9'
```

`<>` quiere decir «distinto de». Las filas son estas:

| id | puerta | tarjeta |
| --- | --- | --- |
| 21 | depósito | T-4 |
| 22 | depósito | (vacío) |
| 23 | depósito | T-9 |
| 24 | depósito | (vacío) |
| 25 | depósito | T-2 |

Completá en tus notas: «A mano son…. La consulta da…, porque…. Le agrego…».

> **Fuente:** los cuatro puntos, los casos y los ejemplos son propios.
