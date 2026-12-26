# Tres respuestas: sí, no y no se sabe

## Una parte se sabe y la otra no

Sigue el caso ficticio del mariposario. Ahora la pregunta tiene dos partes: ¿qué días hizo frío **y** la estufa estaba apagada?

```text
sqlite> SELECT dia, grados, estufa, grados < 20 AND estufa = 'no' AS resultado FROM mediciones;
dia        grados  estufa  resultado
---------  ------  ------  ---------
lunes      24      no      0
martes     17      no      1
miércoles  -null-  no      -null-
jueves     22      no      0
viernes    19      sí      0
sábado     -null-  sí      0
domingo    25      sí      0
```

Mirá el miércoles y el sábado. A los dos les falta la temperatura, y sin embargo dan distinto:

- **Miércoles: desconocido.** La estufa estaba apagada. Si hizo 15 grados, la respuesta es sí; si hizo 23, es no. Depende del dato que falta.
- **Sábado: falso.** La estufa estaba prendida, así que la segunda parte es falsa. Haya hecho 15 o 23 grados, la respuesta es no. El dato que falta no cambia nada.

## Probar con los dos valores

De ahí sale una manera de razonarlo sin memorizar una tabla. Donde haya un «desconocido», probá con verdadero y después con falso:

- si los dos dan lo mismo, ese es el resultado;
- si dan distinto, el resultado es desconocido.

| Expresión | Si fuera verdadero | Si fuera falso | Resultado |
| --- | --- | --- | --- |
| falso `AND` desconocido | falso | falso | **falso** |
| verdadero `AND` desconocido | verdadero | falso | **desconocido** |

En la práctica vas a completar así la tabla de verdad entera, con `AND`, `OR` y `NOT`.

## Para completar

Cambiemos la «y» por una «o»: ¿qué días hizo frío **o** la estufa estaba prendida? La condición es `grados < 20 OR estufa = 'sí'`. Escribí en papel, antes de seguir:

- Miércoles: la estufa estaba apagada. Si hizo frío, da ___; si no, da ___. El resultado es ___.
- Sábado: la estufa estaba prendida. Si hizo frío, da ___; si no, da ___. El resultado es ___.
- ¿Cuál de los dos días sale con esa condición en `WHERE`?

## Negar no rescata la fila

`NOT` da vuelta la respuesta: lo verdadero pasa a falso y al revés. Lo desconocido sigue desconocido. Si no sabés si hizo frío, tampoco sabés si no hizo frío.

```text
sqlite> SELECT dia, grados FROM mediciones WHERE NOT (grados < 20);
dia      grados
-------  ------
lunes    24
jueves   22
domingo  25
```

En la tabla de la clase 2, que tiene solo verdadero y falso, negar una condición trae todos los casos que faltaban. Acá no: miércoles y sábado siguen afuera.

## Hasta dónde llega el truco

Probar con los dos valores sirve para **una operación por vez**. La base no mira la condición completa. Con `grados < 20 OR grados >= 20` vos podés decir que da verdadero para cualquier temperatura. La base resuelve primero cada parte, obtiene desconocido y desconocido, y los junta: desconocido. Salen cinco filas, no siete.

## ¿Adentro o afuera?

Si no decís nada, `WHERE` deja afuera las filas dudosas. Si eso está bien o mal no lo sabe la base: depende de la pregunta.

| Lo que necesitás | Qué hacés con lo que no se sabe | Condición |
| --- | --- | --- |
| los días en que **consta** que hizo frío | queda afuera | `grados < 20` |
| los días que hay que **revisar** porque pudo hacer frío | entra | `grados < 20 OR grados IS NULL` |

Las dos consultas están bien y contestan cosas distintas. El error es usar la primera, no ver el miércoles y concluir que ese día no hizo frío.

Si combinás esa segunda condición con otra, poné paréntesis. `AND` se resuelve antes que `OR`, así que `estufa = 'no' AND (grados < 20 OR grados IS NULL)` no pide lo mismo sin ellos.

> **Fuente:** qué dan `AND` y `OR` cuando una parte es NULL, y que `AND` va antes que `OR`, de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), del proyecto SQLite, de dominio público. PostgreSQL, otra base de datos muy usada, publica [la misma tabla](https://www.postgresql.org/docs/17/functions-logical.html) y llama «unknown» al tercer valor. Que hay que decidir si las filas dudosas entran, adaptado de [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, caso propio y el método de probar con los dos valores.
