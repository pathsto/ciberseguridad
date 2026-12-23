# El orden se pide

## La más grave primero

Irene quiere los avisos por gravedad, de mayor a menor:

```text
sqlite> SELECT id, equipo, gravedad, fecha FROM avisos ORDER BY gravedad DESC, fecha;
id  equipo    gravedad  fecha
--  --------  --------  ----------
1   consola   3         2026-03-02
5   consola   3         2026-03-11
4   boletera  2         2026-03-09
6   camaras   2         2026-03-14
2   boletera  1         2026-03-02
3   camaras   1         2026-03-05
```

`ORDER BY` ordena las filas que ya pasaron el filtro. Va de menor a mayor; con `DESC` (*descending*), de mayor a menor. `DESC` vale solo para la columna que tiene al lado: acá `gravedad` baja y `fecha` sube.

La segunda columna **desempata**. Los avisos 1 y 5 tienen gravedad 3. Con `ORDER BY gravedad DESC` y nada más, los dos irían arriba, pero SQLite no define cuál va primero.

Los textos se ordenan letra por letra, no por lo que significan. Si la gravedad fuera `'alta'`, `'media'` y `'baja'`, de menor a mayor saldría alta, baja, media.

## Quedarse con las primeras

`LIMIT 3` deja salir, como mucho, tres filas. Es lo último que se aplica: primero se filtra, después se ordena y al final se corta. Se escribe en ese mismo orden:

```text
sqlite> SELECT id, equipo, gravedad FROM avisos WHERE estado = 'abierto' ORDER BY gravedad DESC LIMIT 2;
id  equipo    gravedad
--  --------  --------
1   consola   3
4   boletera  2
```

El aviso 5 tiene gravedad 3 y no está: quedó afuera antes, por el filtro.

## LIMIT sin ORDER BY

`SELECT id FROM avisos LIMIT 3;` devuelve tres avisos. ¿Cuáles? Si lo probás, es probable que salgan 1, 2 y 3. Pero nadie lo pidió: la documentación de SQLite dice que, sin `ORDER BY`, el orden de las filas **no está definido**. El programa las entrega como le resulte más práctico leerlas, y eso puede cambiar aunque los datos sean los mismos. En la práctica lo vas a provocar.

Que la salida se vea ordenada, o que se repita cien veces igual, describe lo que pasó. No es una promesa. «Las tres primeras» necesita decir primeras **según qué**.

Lo mismo pasa con un empate en el corte. Hay dos avisos de gravedad 3. `ORDER BY gravedad DESC LIMIT 1` muestra uno, y cuál queda sin decidir. Peor: quien lee la respuesta no se entera de que había otro. Dos formas de resolverlo son agregar una columna que desempate o pedir todos los que tienen la gravedad más alta. Depende de para qué es la lista.

## Para decidir sin ayuda

Irene pregunta: «¿Cuál es el último aviso que sigue abierto?». Bruno escribe:

`SELECT id, equipo, fecha FROM avisos WHERE estado = 'abierto' ORDER BY fecha LIMIT 1;`

Antes del chequeo, buscá en la tabla qué aviso debería salir y cuál sale. Decidí si aceptás la consulta. La lectura no lo resuelve.

## Para llevarte

- `WHERE` evalúa una condición en cada fila; pasan las que dan verdadero. `SELECT` elige las columnas.
- `NOT` se agrupa primero, después `AND` y al final `OR`. Si mezclás `AND` y `OR`, poné paréntesis.
- Sin `ORDER BY` no hay orden prometido, y `LIMIT` corta sobre lo que haya. Decidí también los empates.
- Escribí qué filas esperás antes de correr la consulta, y buscá una fila que pueda hacerla fallar.

> **Fuente:** que sin ORDER BY el orden no está definido, tampoco entre filas empatadas, y qué hace LIMIT, de §4 y §5 de [SELECT](https://www.sqlite.org/lang_select.html), documentación de SQLite, de dominio público. Los ejemplos y las consultas son propios.
