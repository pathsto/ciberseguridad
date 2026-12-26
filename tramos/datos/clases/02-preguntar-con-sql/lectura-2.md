# Y, o, no y los paréntesis

## Tres palabras para unir condiciones

Cada comparación da verdadero (V) o falso (F) en una fila. `AND`, «y», pide que se cumplan **las dos**. `OR`, «o», pide **al menos una**: si se cumplen las dos, también vale. Con dos condiciones hay cuatro casos posibles, y esta tabla los tiene todos:

| Primera | Segunda | Primera `AND` segunda | Primera `OR` segunda |
| --- | --- | --- | --- |
| V | V | V | V |
| V | F | F | V |
| F | V | F | V |
| F | F | F | F |

`NOT`, «no», da vuelta el valor de una condición: lo verdadero pasa a falso, y lo falso, a verdadero.

Con el aviso 5, un disco cerrado: `tipo = 'disco' AND estado = 'abierto'` da V y F, o sea F, y queda afuera. Con `OR` en el medio da V, y pasa.

## Un pedido, dos lecturas

Irene pide: «Los avisos abiertos que sean de acceso o de red». Son dos condiciones unidas por «y», y la segunda tiene una «o» adentro. Bruno la escribe en el orden en que la escuchó:

```text
sqlite> SELECT id, tipo, estado FROM avisos WHERE estado = 'abierto' AND tipo = 'acceso' OR tipo = 'red';
id  tipo    estado
--  ------  -------
1   acceso  abierto
2   red     cerrado
3   acceso  abierto
4   red     abierto
```

El aviso 2 está **cerrado** y salió igual. No hubo ningún error: SQLite contestó otra pregunta.

SQL agrupa los operadores en un orden fijo: primero las comparaciones, después `NOT`, después `AND` y al final `OR`. Es el mismo orden que en Python. La condición de Bruno se lee así:

`(estado = 'abierto' AND tipo = 'acceso') OR tipo = 'red'`

O sea: los de acceso que estén abiertos, y además todos los de red, estén como estén.

## Fila por fila

Para ver qué hace una condición larga, armá una columna por cada parte. V es verdadero y F, falso:

| id | abierto | acceso | red | Sin paréntesis | `abierto AND (acceso OR red)` |
| --- | --- | --- | --- | --- | --- |
| 1 | V | V | F | V | V |
| 2 | F | F | V | **V** | **F** |
| 3 | V | V | F | V | V |
| 4 | V | F | V | V | V |
| 5 | F | F | F | F | F |
| 6 | F | V | F | F | F |

Las dos columnas de la derecha se separan en una sola fila, la 2: de red y cerrada. Con los paréntesis donde los pide la frase de Irene, esa fila queda afuera:

```text
sqlite> SELECT id, tipo, estado FROM avisos
   ...> WHERE estado = 'abierto' AND (tipo = 'acceso' OR tipo = 'red');
id  tipo    estado
--  ------  -------
1   acceso  abierto
3   acceso  abierto
4   red     abierto
```

Una consulta se puede escribir en más de un renglón: `...>` es la consola que espera el resto.

Si el aviso 2 no existiera, las dos consultas darían lo mismo y el error seguiría ahí. **Que coincidan con los datos de hoy no prueba que sean la misma pregunta.** Para probar una condición hace falta una fila que pueda hacerla fallar.

## La «y» del castellano

«Mostrame los avisos de acceso **y** los de red» lleva `OR`. En castellano, esa «y» junta dos grupos. En SQL, la condición se evalúa en una fila por vez, y ninguna fila tiene en `tipo` dos valores a la vez: `tipo = 'acceso' AND tipo = 'red'` no deja pasar ninguna. Antes de escribir el operador, preguntá: «¿la misma fila tiene que cumplir las dos cosas, o alcanza con una?».

También hay que repetir la columna. `tipo = 'acceso' OR 'red'` no compara `tipo` con `'red'`. En SQLite se acepta sin aviso, y el `'red'` suelto cuenta como falso: salen solo los de acceso. Se escribe `tipo = 'acceso' OR tipo = 'red'`.

## Para completar: qué niega NOT

`NOT` se agrupa antes que `AND`. Por eso, sin paréntesis, niega solo la comparación que tiene al lado:

| Condición | Filas que pasan |
| --- | --- |
| `NOT tipo = 'acceso' AND estado = 'abierto'` | 4 |
| `NOT (tipo = 'acceso' AND estado = 'abierto')` | 2, 4, 5 y 6 |

La primera pide avisos abiertos que no sean de acceso. La segunda pide todos menos los que son de acceso y están abiertos.

Completá en papel, con el aviso 6, que es de acceso y está cerrado: «En la primera no pasa porque ___. En la segunda pasa porque lo que está entre paréntesis da ___, y NOT ___». Guardá la frase para el chequeo.

> **Fuente:** el orden de los operadores y qué cuenta como falso, de §2 y §14 de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), documentación de SQLite, de dominio público. La comparación con y sin paréntesis está adaptada de [Databases and SQL: Filtering](https://swcarpentry.github.io/sql-novice-survey/03-filter.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, otra tabla, la cuenta fila por fila y los ejemplos con NOT.
