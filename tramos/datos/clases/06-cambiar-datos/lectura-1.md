# Mirar primero, cambiar después

## Una caja mal anotada

Caso ficticio. Una compañía de títeres guarda su utilería, los objetos que usa en escena, en una base de datos: un archivo con tablas que se consultan y se cambian con un lenguaje, SQL. El programa que la maneja es SQLite. Esta es la tabla `utileria`, tal como la muestra la consola:

```text
sqlite> SELECT * FROM utileria;
id  objeto          obra     caja  cantidad
--  --------------  -------  ----  --------
1   farol de chapa  Faroles  1     3
2   escalera corta  Faroles  2     1
3   luna de tela    Luna     2     1
4   balde           Luna     3     2
5   aro             Circo    3     4
6   balde           Circo    4     1
```

Lo que necesitás para seguir:

- Cada **fila** es un objeto. La columna `id` tiene un número distinto en cada una y sirve para nombrarla sin confusión.
- `SELECT * FROM utileria` muestra filas. No cambia nada. El `*` quiere decir «todas las columnas».
- `WHERE` pone una condición, y quedan solo las filas que la cumplen. Los textos van entre comillas simples.
- Cada instrucción termina con `;`.

Llega un pedido: «El balde de Luna pasa a la caja 2».

## Primero, qué se va a tocar

La persona que carga los datos busca el balde antes de cambiarlo:

```text
sqlite> SELECT * FROM utileria WHERE objeto = 'balde';
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
4   balde   Luna   3     2
6   balde   Circo  4     1
```

Dos filas, y el pedido hablaba de una. Todavía no pasó nada: solo miró. Ajusta la condición:

```text
sqlite> SELECT * FROM utileria WHERE objeto = 'balde' AND obra = 'Luna';
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  3     2
```

Una fila, y es la del pedido. Anota **1** y escribe el cambio con **la misma condición**:

```text
sqlite> UPDATE utileria SET caja = 2 WHERE objeto = 'balde' AND obra = 'Luna' RETURNING *;
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  2     2
```

`UPDATE` cambia filas que ya están. `SET` dice qué columna y con qué valor. `RETURNING *` es un agregado al final: pide que la instrucción muestre las filas que tocó. Sin eso, la consola no dice nada. Volvió una fila, la que esperaba.

## Sacar y sumar

El aro se rompió y sale del inventario. El mismo orden: mirar, anotar, borrar.

```text
sqlite> SELECT * FROM utileria WHERE obra = 'Circo' AND objeto = 'aro';
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
5   aro     Circo  3     4
sqlite> DELETE FROM utileria WHERE obra = 'Circo' AND objeto = 'aro' RETURNING *;
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
5   aro     Circo  3     4
```

`DELETE` saca filas enteras. Acá `RETURNING` muestra cómo eran, porque ya no están.

Entra una soga y nadie contó cuántas hay:

```text
sqlite> INSERT INTO utileria (objeto, obra, caja) VALUES ('soga', 'Circo', 4) RETURNING *;
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
7   soga    Circo  4
```

`INSERT` suma una fila. Los valores van en el mismo orden que las columnas que nombraste. En esta tabla, el `id` lo puso SQLite. `cantidad` quedó vacía: guarda **NULL**, la marca de «no se sabe», que no es lo mismo que cero. Para que la consola la escriba en vez de dejar un hueco, está la orden `.nullvalue NULL`.

Un alta no tiene filas que mirar antes, pero sí una pregunta: ¿no estará ya? Se contesta con otro `SELECT`.

## Cuando nadie cumple la condición

```text
sqlite> UPDATE utileria SET caja = 9 WHERE objeto = 'trompeta' RETURNING *;
sqlite>
```

Ni filas ni error. Para SQLite no es una falla: ninguna fila cumplía la condición y tocó cero. Si esperabas una, el silencio es tu aviso.

> **Fuente:** qué hacen `UPDATE`, `DELETE`, `INSERT` y `RETURNING`, adaptado de [UPDATE](https://www.sqlite.org/lang_update.html), [DELETE](https://www.sqlite.org/lang_delete.html), [INSERT](https://www.sqlite.org/lang_insert.html) y [RETURNING](https://www.sqlite.org/lang_returning.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html); cambios: resumen, traducción y ejemplos propios. El caso y la tabla son propios. Las salidas son de SQLite 3.51.0, con `.mode column`. Otra versión puede alinear distinto las columnas o mostrar otro texto antes de lo que escribís.
