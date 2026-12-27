# Que no se repita nadie

## Dos préstamos, dos filas

La misma agrupación ficticia tiene un cuaderno viejo, donde cada préstamo se anotaba con el **nombre** del socio y no con su número. Alguien lo pasó a dos tablas chicas:

| Préstamo | Equipo | Anotado |
| --- | --- | --- |
| 31 | Refractor 60 | Bruno |
| 32 | Reflector 76 | Carla |

| Número | Nombre |
| --- | --- |
| 41 | Bruno |
| 42 | Bruno |

Las unió por el nombre, con `ON p.anotado = s.nombre`, y contó: había dos préstamos y salieron dos filas. Dijo «están todos». Este es el resultado:

```text
┌────┬──────────────┬─────────┬────────┬────────┐
│ id │    equipo    │ anotado │ numero │ nombre │
├────┼──────────────┼─────────┼────────┼────────┤
│ 31 │ Refractor 60 │ Bruno   │ 41     │ Bruno  │
│ 31 │ Refractor 60 │ Bruno   │ 42     │ Bruno  │
└────┴──────────────┴─────────┴────────┴────────┘
```

Mirá la columna `id` antes de seguir y decidí si tiene razón.

## De dónde sale una fila repetida

Una fila de una unión no es «un préstamo»: es **una pareja**. Si un préstamo tiene dos flechas, sale dos veces.

Que algo salga más de una vez no siempre es un error. En la primera lectura Nadia aparecía en dos filas, y estaba bien: tenía dos préstamos. Para distinguir los casos, preguntate qué se repite y si en el mundo real puede repetirse:

- Un **socio** puede tener varios préstamos. Que se repita es esperable.
- Un **préstamo** se le hace a un socio. Si se repite, la unión encontró más de uno para el mismo.

Para que un préstamo tenga como mucho una flecha, la columna usada para unir tiene que ser **única** del lado de los socios: que ningún valor esté en dos filas. El número lo es, porque es la **clave** de la tabla, la columna que dice de qué fila se habla, y la base no deja cargar dos iguales. El nombre no lo es: nada impide que haya dos Bruno.

## La cuenta de control

Comparar totales no alcanza. Uno que se pierde y uno que se repite se compensan. Hacen falta tres números:

| Qué se cuenta | Cómo se obtiene |
| --- | --- |
| Préstamos con socio | filas del INNER JOIN |
| Préstamos sin socio | filas del LEFT JOIN desde préstamos con `WHERE s.numero IS NULL` |
| Todos los préstamos | filas de la tabla `prestamos` |

**Si cada préstamo tiene como mucho un socio, los dos primeros suman el tercero.** En la primera lectura: 3 + 2 = 5. Si la suma se pasa, alguno salió repetido.

Hacé la cuenta con el cuaderno viejo. Los tres números están a la vista en esta página.

## Lo que la cuenta no dice

- **No se lee al revés.** Una regla «si pasa A, pasa B» no dice que, si pasó B, haya pasado A.
- **No dice si la pareja es la correcta.** Si alguien une por una columna equivocada y cada préstamo encuentra justo una fila, la cuenta cierra igual. Para eso hay que mirar qué significa la condición y revisar algunas filas contra el papel.
- **No arregla nada.** Existe `SELECT DISTINCT`, que saca del resultado las filas iguales. Usarlo para que la cuenta dé es esconder el síntoma: el préstamo 31 seguiría sin decir a cuál de los dos Bruno se le prestó.

## Para llevarte

- Una unión arma parejas y se queda con las que cumplen `ON`. Una fila del resultado es una pareja.
- INNER JOIN pierde en silencio lo que no encontró pareja. LEFT JOIN conserva entera la primera tabla, y solo esa.
- Una fila se repite cuando la columna usada para unir no es única del otro lado.
- Los que encontraron más los que no encontraron tienen que dar todos. Hacé la cuenta antes de usar el resultado.

> **Fuente:** qué es una clave primaria y para qué se usa al unir, adaptado de [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), de Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y otro caso. `DISTINCT`, del §2.6 de [SELECT](https://www.sqlite.org/lang_select.html), documentación de SQLite, dominio público. El caso, las tablas y la cuenta de control son propios.
