# Reparar sin romper otra cosa

**Lo que quedó para completar:** `LEFT` y `c.nombre IS NULL`. Conviene correrla porque SQLite solo cuida la clave foránea en las conexiones que la activan.

## Dos arreglos que apagan la misma alarma

Seguimos en la salina ficticia. La venta 6 dice `pagada` y no tiene cobro. Hay dos maneras de que la consulta deje de mostrarla:

- anotar el cobro que falta;
- pasar la venta a `pendiente`.

Con cualquiera de las dos, la consulta queda vacía. **Una sola cuenta lo que pasó.** La otra deja la base ordenada y falsa, y encima borra la pista.

Con las dos tablas no se puede decidir: se contradicen, y ninguna vale más por estar primera. Hace falta algo de afuera. En la salina miran el cuaderno de la caja, y ahí están los 50 de Elvio. Falta el cobro.

## Un arreglo escrito antes de hacerlo

| Qué | Antes | Qué espero después |
| --- | --- | --- |
| La fila que falta | `cobros` tiene 3 filas | 4 filas; la nueva es (6, 50) |
| La regla 2 | la consulta muestra la venta 6 | no muestra nada |
| Lo que no toco | 6 ventas | las mismas 6, iguales |

Escribirlo antes sirve para darse cuenta. Si después hay 5 cobros, algo salió mal aunque la regla se cumpla.

El cambio va en una transacción, con `RETURNING` para ver qué se tocó. Si algo sorprende, se deshace.

## La regla que faltaba

El remito repetido se arregla borrando una fila. ¿Cuál? La 2 tiene su cobro y la 5 no. Si borrás la 2, dejás un cobro de una venta que no existe.

Con eso la base queda bien hoy. Para que no vuelva a pasar, la regla la tiene que hacer cumplir la base, y el **orden** importa: mientras haya dos filas con el remito 802, una regla `UNIQUE` sobre esa columna no se puede agregar. La base la rechaza. Primero se limpia y después se pone la regla, todo en la misma transacción.

La regla 2 es distinta. «Una venta pagada tiene su cobro» habla de dos tablas, y ninguna de las restricciones que viste la expresa. La cuida el programa, si hace los dos cambios juntos, y tu consulta, si alguien la corre.

## Lo que andaba tiene que seguir andando

Una reparación se prueba con tres preguntas:

1. **¿La falla ya no está?** La consulta de la regla no devuelve nada.
2. **¿No vuelve a entrar?** Intentá cargarla de nuevo, en una copia. La base la tiene que rechazar.
3. **¿Lo demás sigue igual?** Hacé lo que se hace todos los días, antes y después. Tiene que dar lo mismo.

La tercera es la que más se saltea. Imaginá que alguien, para frenar el remito repetido, pone `UNIQUE (cliente, bolsas)`. Ya sin la fila 5, la base la acepta sin quejas. Mañana Nerea vuelve a comprar 10 bolsas y el mostrador no la puede anotar.

## Para completar

La salina agregó `UNIQUE (remito)`. A las ventas que se hacen en la tranquera no se les da remito: quedan con `NULL`. Completá la segunda columna:

| Prueba, en una copia | Qué espero |
| --- | --- |
| Cargar otra venta con el remito 804 | … |
| Cargar una venta a Nerea, de 10 bolsas, con el remito 806 | … |
| Cargar dos ventas sin remito | … |

> **Fuente:** repasa las clases 6, 8 y 9 de este tramo, donde están las fuentes de cada idea. El caso y las tablas son propios. Que la base rechaza la regla mientras haya repetidos se comprueba en el laboratorio de la clase, en SQLite y en PostgreSQL.
