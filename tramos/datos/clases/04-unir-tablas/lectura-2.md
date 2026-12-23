# Que no se pierda nadie

## LEFT JOIN: la primera tabla sale entera

Seguimos con la agrupación ficticia. El INNER JOIN mostró tres préstamos y en la tabla hay cinco. Para verlos todos se cambia una palabra:

```sql
SELECT p.id, p.equipo, p.socio, s.numero, s.nombre
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero;
```

```text
┌────┬───────────────┬───────┬────────┬────────┐
│ id │    equipo     │ socio │ numero │ nombre │
├────┼───────────────┼───────┼────────┼────────┤
│ 1  │ Reflector 114 │ 11    │ 11     │ Nadia  │
│ 2  │ Refractor 70  │ 12    │ 12     │ Bruno  │
│ 3  │ Binoculares   │ 11    │ 11     │ Nadia  │
│ 4  │ Trípode       │ NULL  │ NULL   │ NULL   │
│ 5  │ Refractor 90  │ 19    │ NULL   │ NULL   │
└────┴───────────────┴───────┴────────┴────────┘
```

Un **LEFT JOIN** (unión por la izquierda) hace lo mismo que el INNER JOIN y agrega algo: cada fila de la tabla de la izquierda, la que se escribe primero, que se quedó sin pareja sale igual, una vez, con `NULL` en las columnas de la otra.

Hay dos clases de `NULL` en ese resultado. El de `p.socio` en el préstamo 4 ya estaba guardado en la tabla. Los de `numero` y `nombre` los puso la unión, para decir «no encontré pareja».

## La cuenta, antes de correrla

Con las flechas dibujadas, la cantidad de filas sale sin computadora:

- **INNER JOIN:** la cantidad de flechas.
- **LEFT JOIN:** la cantidad de flechas, **más** las filas de la primera tabla que no tienen ninguna.

Empezando por préstamos: 3 flechas + 2 préstamos sin flecha = 5 filas.

## Empezar por la otra tabla contesta otra cosa

Inés sigue sin aparecer. El LEFT JOIN de arriba cuida a los préstamos, no a los socios. Para ver a todos los socios hay que empezar por ellos:

```sql
SELECT s.numero, s.nombre, p.id, p.equipo
FROM socios AS s
LEFT JOIN prestamos AS p ON p.socio = s.numero;
```

Las flechas son las mismas tres. Cambia a quién se le agrega una fila. Completá la última línea antes de pasar al chequeo:

| Socio | Flechas | Filas que pone |
| --- | --- | --- |
| Nadia | 2 | 2: una con el reflector y otra con los binoculares |
| Bruno | 1 | 1, con el refractor 70 |
| Inés | 0 | ¿cuántas? ¿Qué dicen `id` y `equipo`? |

¿Aparecen acá los préstamos 4 y 5? Pensá de qué tabla son y cuál es la que sale entera.

## Quedarse solo con los que no encontraron

Muchas veces interesa justo lo que falta. Se agrega `WHERE`, que filtra las filas **después** de unirlas, y se buscan los `NULL` que puso la unión:

```sql
SELECT p.id, p.equipo, p.socio
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero
WHERE s.numero IS NULL;
```

```text
┌────┬──────────────┬───────┐
│ id │    equipo    │ socio │
├────┼──────────────┼───────┤
│ 4  │ Trípode      │ NULL  │
│ 5  │ Refractor 90 │ 19    │
└────┴──────────────┴───────┘
```

Dos cuidados:

- **Mirá la columna que usaste para unir, del lado de la segunda tabla.** Si encontró pareja, `s.numero` tiene un número seguro. Otra columna, como un teléfono, puede estar vacía en un socio que sí existe, y lo confundirías con uno que falta.
- **Un `WHERE` sobre la segunda tabla puede deshacer el LEFT JOIN.** Con `WHERE s.nombre <> 'Nadia'` (distinto de Nadia) sale una sola fila, la de Bruno. En los préstamos 4 y 5 el nombre es `NULL`, la comparación no da verdadero y `WHERE` los saca. Una condición puesta en `ON` decide quién es pareja de quién; una puesta en `WHERE` decide qué filas quedan al final.

> **Fuente:** qué agrega un LEFT JOIN, y que las filas con `NULL` se agregan después de `ON` y antes de `WHERE`, de los §§2.1 y 2.3 de [SELECT](https://www.sqlite.org/lang_select.html), documentación de SQLite, dominio público. Que cada fila de la izquierda sale al menos una vez, del [§2.6 del tutorial de PostgreSQL](https://www.postgresql.org/docs/17/tutorial-join.html), que solo se enlaza. El caso, la cuenta con flechas y las tablas son propios.
