# Qué dice una anotación

## Un árbol seco

Caso ficticio. Haydée tiene una guardería de bonsáis: la gente le deja sus árboles cuando viaja. En una **tabla**, una lista con columnas fijas, anota cada árbol y cada cuántos días hay que regarlo. La guarda en PostgreSQL, un programa que maneja bases de datos y atiende a varias personas y programas a la vez.

Hoy el junípero está seco. Haydée mira la tabla:

```text
 id |  nombre  | riego 
----+----------+-------
  1 | Olmo     |     2
  2 | Ficus    |     4
  3 | Junípero |    12
  4 | Arce     |     2
(4 rows)
```

Dice que se riega cada 12 días. Haydée está segura de que lo trajeron con otro número. ¿Quién lo cambió? ¿Qué decía antes? La tabla no puede contestar: guarda cómo están las cosas ahora, y cada cambio pisa el valor anterior.

## Una fila por cada cambio

Por suerte, la base tiene otra tabla, `cambios`. Es un **registro de auditoría** (*audit log*): cada fila cuenta un cambio que se hizo en `arboles`. Esta es una parte de sus columnas:

```text
 id |  rol   | operacion | arbol | riego_antes | riego_despues 
----+--------+-----------+-------+-------------+---------------
  1 | app    | UPDATE    |     3 |           3 |             2
  2 | app    | UPDATE    |     2 |           4 |             4
  4 | app    | INSERT    |     5 |        NULL |             1
  5 | app    | DELETE    |     5 |           1 |          NULL
  6 | agente | UPDATE    |     3 |           2 |            12
(5 rows)
```

- `operacion` dice qué se hizo: `INSERT` agrega una fila, `UPDATE` cambia una que ya está y `DELETE` la borra. Donde no había valor, o ya no lo hay, dice `NULL`.
- `rol` dice con qué **rol** se conectó quien hizo el cambio. Un rol es una cuenta de la base, con sus permisos. Acá hay tres: `app`, que usa la página de la guardería; `agente`, un programa que lee los mensajes de los clientes y ajusta los riegos, y `duena`, la dueña de las tablas.
- `riego_antes` y `riego_despues` son el valor anterior y el nuevo.

## Volver atrás, paso por paso

Para saber qué decía la tabla antes, se empieza por hoy y se retrocede. Solo importan las anotaciones del árbol 3, la 6 y la 1:

| Paso | Qué miro | Qué concluyo |
| --- | --- | --- |
| 1 | La tabla dice 12 | Es el valor de hoy |
| 2 | La 6 termina en 12 | Encaja con hoy. Antes de la 6 había 2, y la hizo `agente` |
| 3 | La 1 termina en 2 | Encaja con el comienzo de la 6. Antes de la 1 había 3, y la hizo `app` |
| 4 | No hay otra anterior | El junípero empezó en 3 |

En cada paso hay un control: **el «después» de una anotación tiene que ser el «antes» de la siguiente**, y el último «después», el valor de hoy. Si no encaja, algo pasó que el registro no cuenta.

Haydée tiene además una copia de la tabla de esa mañana, hecha antes de los cambios. Ahí el junípero dice 3. La copia y el registro se hicieron por caminos distintos y coinciden: eso vale más que cualquiera de los dos solo.

## Cuándo, dónde, quién y qué

La guía de OWASP, una organización que publica recomendaciones de seguridad, pide que cada anotación diga cuándo, dónde, quién y qué. En `cambios`:

- **cuándo** es la columna `cuando`, con fecha, hora y zona horaria;
- **quién** es `rol`;
- **qué** son la operación, el árbol y los dos valores;
- **dónde** no está: esta guardería tiene una sola base. Con varias, habría que anotar cuál.

Tampoco dice **por qué**. El agente puso 12 y no sabemos qué mensaje leyó.

## Lo que no se copia

La anotación 2 parece inútil: el riego pasó de 4 a 4. Es que cambió otra cosa. La tabla `arboles` guarda también el teléfono de quien dejó el árbol, y el registro tiene una columna, `telefono_cambio`, que solo dice sí o no.

Es a propósito. OWASP recomienda no copiar datos personales sensibles a un registro, y tratar con cuidado los demás, como un teléfono. Un registro se guarda mucho tiempo y lo lee gente que quizás no tendría que ver ese dato. Tiene un costo: con este registro se sabe que el teléfono cambió, pero no cuál era. Para eso hace falta la copia.

> **Fuentes:** la idea de una tabla con una fila por cada cambio es del ejemplo 41.4 de [Trigger Functions](https://www.postgresql.org/docs/17/plpgsql-trigger.html), documentación de PostgreSQL 17, en inglés, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: otro caso, y se agregan el valor anterior y la columna del teléfono. Cuándo, dónde, quién y qué, y lo que conviene no copiar, se resumieron de «Event attributes» y «Data to exclude» en [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y síntesis. El caso y las tablas son propios.
