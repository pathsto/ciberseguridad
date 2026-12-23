# Lo que las filas no muestran

**Lo que quedó para completar:** el 804 se rechaza; el 806 entra, aunque Nerea ya haya comprado 10 bolsas; las dos ventas sin remito entran, porque dos `NULL` no cuentan como iguales.

## Un permiso no deja huella hasta que se usa

La salina pasó su base a PostgreSQL. Un rol `informe` arma los resúmenes y, sin que nadie lo pidiera, también puede borrar cobros. Todas las filas están bien. Ninguna consulta sobre las ventas lo va a mostrar.

Para encontrarlo hacen falta dos listas: **qué necesita cada rol**, escrita con quien usa la base, y **qué tiene dado**, que muestra `\dp`. Lo que está en la segunda y no en la primera sobra. Después se prueba, entrando con ese rol.

Si además falta un cobro, es tentador unir las dos cosas. Cuidado: el permiso dice que `informe` **podía**. No dice que lo hizo. Para eso haría falta un registro que `informe` no pueda tocar, y la salina no tiene.

## Una copia tampoco avisa

La copia de anoche se restauró en una base nueva. Terminó con código 0, sin un solo error, y las ventas son idénticas. ¿Está completa?

Solo se sabe comparando **desde la original**. Si hacés la lista de tablas de la copia y revisás una por una, van a estar todas bien: las que faltan no están en tu lista.

## La prueba y la conclusión son dos cosas

Alguien anota: «`informe` no puede ver los teléfonos: probé `SELECT telefono FROM cliente` y dio error». La tabla se llama `clientes`. El error fue `42P01`, no existe esa tabla.

La prueba no sirve. Pero la conclusión puede ser cierta igual. Hay tres respuestas posibles, no dos:

| | Qué hay |
| --- | --- |
| **Probada** | Un intento que solo puede dar eso si la afirmación es cierta |
| **Refutada** | Algo que la contradice |
| **Sin probar** | Ni una cosa ni la otra. Se dice qué prueba falta |

«Sin probar» no es una respuesta floja. Es la que evita borrar un permiso que hacía falta o acusar a quien no fue.

## Una lista ajena

En la práctica vas a usar una lista de OWASP para revisar permisos. Una lista así sirve para no olvidarte de mirar algo. No conoce tu caso. Dice, por ejemplo, que a la mayoría de las aplicaciones les alcanza con `SELECT`, `UPDATE` y `DELETE`. Un mostrador que anota ventas necesita además `INSERT`, y quizás no necesite `DELETE`. Cada punto termina en una de tres: **cumple**, **no cumple** o **desde acá no se ve**.

## Cerrar el tramo

Te quedan dos cosas, y las validás vos, sin esperar a nadie:

- **El proyecto:** la base de una organización ficticia donde trabajan dos personas y un agente, con sus roles, su registro de cambios y su copia restaurada. [Validá tu proyecto](https://github.com/pathsto/ciberseguridad/blob/main/tramos/datos/evaluacion/validar-proyecto.md) trae un prompt para revisarlo con tu propio agente y una lista para hacerlo sin él.
- **La evaluación sin ayuda:** varios días después, tres tareas al azar sobre una copia restaurada de tu base.

Las dos están en la página del tramo. La [evaluación del tramo](https://github.com/pathsto/ciberseguridad/blob/main/tramos/datos/evaluacion/README.md) tiene además casos en papel para prepararte. En todas las tareas se pide lo mismo que hoy: escribir qué esperás ver, hacerlo y decir qué no demuestra el resultado.

## Decidí sin ayuda

Caso ficticio. En una tienda de imanes, el rol `web` tenía permiso para borrar pedidos y nadie lo había pedido. Se lo sacaron con `REVOKE ALL ON pedidos FROM web`. Después intentaron borrar un pedido como `web` y dio `42501`. Anotaron: «Reparado y comprobado».

Antes del chequeo escribí qué parte de esa nota está probada, qué falta probar y qué puede haberse roto.

## Para llevarte

- Convertí cada regla en una consulta que busque lo que la rompe. Una respuesta vacía vale si mostraste que podía no serlo.
- Si dos tablas se contradicen, buscá afuera cuál dice la verdad. Las dos reparaciones apagan la alarma.
- Primero se limpia y después se pone la regla. Al final se prueba también lo que ya andaba.
- Un permiso dice qué se podía hacer, no qué se hizo.
- Una prueba que no sirve no vuelve falsa la conclusión: la deja sin probar.

> **Fuente:** la lista que se comenta es «Creating Secure Permissions», de la [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen de un punto y comentario propio. Los códigos `42501` y `42P01`, del [apéndice A](https://www.postgresql.org/docs/17/errcodes-appendix.html) de la documentación de PostgreSQL 17, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). El proyecto y la evaluación salen del [plan del tramo](https://github.com/pathsto/ciberseguridad/blob/main/tramos/datos/tramo.json). Los casos son propios.
