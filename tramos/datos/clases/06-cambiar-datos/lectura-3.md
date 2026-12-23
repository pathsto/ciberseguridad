# Lo que falta cuando falta WHERE

## Seis filas en vez de dos

La utilería del principio, otra vez. Pedido: «Lo de Circo va a la caja 6». El `SELECT` muestra dos filas, el aro y el balde de Circo. Después, la persona escribe el cambio de memoria:

```text
sqlite> UPDATE utileria SET caja = 6 RETURNING *;
id  objeto          obra     caja  cantidad
--  --------------  -------  ----  --------
1   farol de chapa  Faroles  6     3
2   escalera corta  Faroles  6     1
3   luna de tela    Luna     6     1
4   balde           Luna     6     2
5   aro             Circo    6     4
6   balde           Circo    6     1
```

Faltó `WHERE`, y sin `WHERE` un `UPDATE` toca todas las filas. Un `DELETE` las borra todas. SQLite no pregunta ni avisa: para él es una instrucción correcta.

Las cajas de Faroles y de Luna ya no están en esta base. `RETURNING` mostró seis y el `SELECT` había mostrado dos, así que la diferencia se ve. Pero se ve **tarde**.

## Qué frena antes y qué avisa después

La persona hizo el `SELECT`, y no la salvó. Lo escribió bien y después escribió **otra cosa**. El `SELECT` de antes frena un error solo si el cambio se arma a partir de él:

1. Escribí el `SELECT` y ajustalo hasta que muestre las filas del pedido.
2. Copiá su línea `WHERE` entera. No la vuelvas a escribir.
3. Escribí el cambio en varias líneas y poné el `;` recién al final.

```text
sqlite> UPDATE utileria SET caja = 6
   ...> WHERE obra = 'Circo'
   ...> RETURNING *;
```

Mientras no hay `;`, la consola espera: Enter no ejecuta nada. Es el momento de leer si está el `WHERE` y si es el mismo. Si te arrepentís, `#;` y Enter: el `#` no es SQL válido, así que da un error y no corre nada. Si quedó una comilla abierta, es `'#;`. Ctrl+C no borra lo escrito, y Ctrl+D es peor: cierra la consola y **corre** lo que había, aunque le falte el `;`.

Si el `SELECT` tampoco tiene `WHERE`, también sirve: muestra seis filas y el pedido hablaba de las de Circo. Para eso hay que saber, **antes** de mirar, cuántas esperás o al menos cuáles no tendrían que estar.

`RETURNING` y la comparación con la copia avisan después. No frenan nada, pero sin ellos nadie se entera.

## Si ya pasó

- **Pará.** Otro cambio encima complica saber qué fue de cada uno.
- **No lo «des vuelta» a ojo.** `SET caja = 3` para todas no devuelve lo que había: cada fila tenía su valor.
- **Volvé a la copia de antes.** En esta clase se trabaja siempre sobre una copia, así que alcanza con descartarla y empezar de nuevo. En una base en uso, volver a la copia pierde también los cambios buenos hechos después: ahí se recuperan solo las filas dañadas.

Hay otra red, que tiene su propia clase: una **transacción** permite hacer un cambio, mirarlo y deshacerlo antes de confirmarlo. No reemplaza a ninguna de las comprobaciones: da la posibilidad de volver atrás si las hacés a tiempo.

## Lo que estas cuentas no ven

- **Otra persona en el medio.** Si alguien más escribe en la base entre tu `SELECT` y tu `UPDATE`, los números pueden diferir sin que te hayas equivocado, o coincidir con otras filas. En la práctica, la copia es solo tuya.
- **Cambios que hace la base sola.** Una base puede tener reglas que, al borrar una fila, borran o cambian otras. `RETURNING` informa solo las que tocó tu instrucción. La comparación con la copia sí las muestra, si comparás también esas otras tablas.
- **Filas que quedan sueltas.** Si otra tabla nombra la fila que borraste, puede quedar apuntando a nada. La cuenta va a dar bien igual.

## Para decidir sin ayuda

Caso ficticio. Un club tiene una tabla `accesos` con las credenciales que abren el depósito. Pedido: «Las tres personas del turno noche ya no entran más: sacá sus credenciales». El `SELECT` con `turno = 'noche'` muestra cuatro filas.

Antes del chequeo escribí: si borrarías, qué mirarías en esas cuatro filas, a quién le preguntarías y qué guardarías antes de tocar algo. La lectura no lo resuelve.

## Para llevarte

- Antes de cambiar, un `SELECT` con la misma condición. Anotá cuántas filas y cuáles.
- El cambio se arma copiando ese `WHERE`, no de memoria.
- `RETURNING` dice qué se tocó. La copia de antes dice qué era distinto. Son dos respuestas.
- Que los números coincidan no dice que sean las filas del pedido.

> **Fuente:** qué pasa sin `WHERE`, del §2 de [UPDATE](https://www.sqlite.org/lang_update.html) y el §1 de [DELETE](https://www.sqlite.org/lang_delete.html); que `RETURNING` no informa los cambios de un trigger o de una clave foránea, del §2 de [RETURNING](https://www.sqlite.org/lang_returning.html); los tres del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html); cambios: resumen, traducción y ejemplos propios. La fila que queda apuntando a nada, adaptado de [Databases and SQL: Creating and Modifying Data](https://swcarpentry.github.io/sql-novice-survey/09-create.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: resumen y ejemplo propio. Las salidas son de SQLite 3.51.0. Lo que hacen `#;`, Ctrl+C y Ctrl+D se probó en las consolas 3.51.0 y 3.53.4, en macOS.
