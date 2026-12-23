# Qué no cambia y qué cuesta

## Las mismas filas, quizás en otro orden

Un índice cambia el camino, no la respuesta: si la consulta devuelve todas las filas que cumplen la condición, salen las mismas con índice o sin él. Si alguna vez no pasa, algo está roto. `LIMIT 2` es distinto, porque corta después de dos filas: si no pediste un orden, el índice puede cambiar cuáles dos salen.

Lo que sí puede cambiar es el **orden**. Esta es la consulta del pase P07 sin el índice de dos columnas y con él:

```text
1|09:02|M03
5|09:20|M01
8|09:08|M12
```

```text
1|09:02|M03
8|09:08|M12
5|09:20|M01
```

Sin índice salieron como están en la tabla, por `id`. Con el índice, como están en el índice: por momento. La consulta no pidió ningún orden, así que las dos respuestas están bien. **Sin `ORDER BY`, el orden no está prometido**, aunque hoy salga justo como querías. Si te importa, pedilo: `ORDER BY momento, id`.

De acá sale una regla para comprobar: para saber si dos resultados tienen las mismas filas, primero ordenalos los dos igual.

## SEARCH dice cómo, no cuánto

Pasemos a la tabla de la práctica: 300 000 pasadas, con 291 146 que dicen `paso` y 8 854 que dicen `rechazado`. Creamos un índice sobre `resultado`, y las dos búsquedas pasan de SCAN a SEARCH. Contamos los **pasos**, las instrucciones que ejecuta SQLite por dentro, y el tiempo:

| Se busca | Sin índice | Con índice |
| --- | --- | --- |
| `paso` | 2 064 625 pasos, 13,7 ms | 2 038 036 pasos, 17,2 ms |
| `rechazado` | 935 429 pasos, 8,9 ms | 61 991 pasos, 3,3 ms |

Con `rechazado`, el índice deja afuera 97 de cada 100 filas. Con `paso`, «una parte» es casi todo, y además hay que volver a la tabla por cada fila. Esa vez tardó **más** que recorrerla. Los tiempos son de una sola máquina: en la tuya van a ser otros.

También pasa al revés. Un plan puede decir `SCAN pasadas USING COVERING INDEX …`. Nombra un índice, pero es un SCAN: lo recorre **entero**. Lo usa porque trae todas las columnas que pide la consulta (*covering index*) y es más chico que la tabla. Mirá la primera palabra, no el nombre que viene después.

## Lo que se paga

Un índice es una lista que alguien tiene que mantener ordenada, y ese alguien es la base:

- **Espacio.** Cada índice repite sus columnas y el `id` de todas las filas.
- **Tiempo al escribir.** Por cada fila nueva hay que ubicar también un renglón en cada índice. Borrar una fila los toca a todos. Cambiar un valor toca los que lo incluyen.

Quien consulta gana; quien escribe paga. Un registro de eventos escribe todo el día y se consulta de vez en cuando, así que el costo se nota ahí. Y se puede arrepentir: `DROP INDEX` borra el índice y no toca la tabla. La documentación de PostgreSQL aconseja sacar los que casi no se usan.

Antes de crear uno, tres preguntas:

1. ¿Qué consulta concreta mejora, y quién la espera?
2. ¿Qué parte de la tabla deja sin leer?
3. ¿Cada cuánto se escribe en esa tabla?

Un índice tampoco es un control: no decide quién puede leer una fila. En una investigación ayuda a encontrar rápido qué hizo un pase, y a leer los datos completos en lugar de abandonar una consulta que tarda.

## Para llevarte

- Sin orden hay que leer todo. Un índice es una lista ordenada que lleva a las filas.
- Un índice de dos columnas sirve desde la izquierda.
- SCAN y SEARCH dicen cómo se llega. Cuánto se lee depende de cuántas filas quedan en esa parte.
- Las filas son las mismas; el orden, solo si lo pedís. El costo lo paga quien escribe.

> **Fuente:** que un índice nunca cambia la respuesta y qué es un covering index, de los §§1.5 y 1.7 de [Query Planning](https://www.sqlite.org/queryplanner.html); que SCAN incluye recorrer un índice entero, del §1.1 de [EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html); que sin ORDER BY el orden no está definido, del §4 de [SELECT](https://www.sqlite.org/lang_select.html). Son del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). El costo de mantener un índice y el consejo de sacar los que no se usan, del [§11.1 de la documentación de PostgreSQL 17](https://www.postgresql.org/docs/17/indexes-intro.html), de The PostgreSQL Global Development Group, con [licencia PostgreSQL](https://www.postgresql.org/about/licence/). Cambios: traducción y resumen. Las mediciones son propias, con SQLite 3.53.4: `resultado.sql`, en el laboratorio, las repite.
