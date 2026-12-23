# Cinco pedidos sobre una copia

**Ayuda permitida: documentación** en las partes 1 a 4: las lecturas, el `README.md` del laboratorio y las páginas de SQLite que se nombran. Sirve para buscar cómo se escribe algo, no para que te den la instrucción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 120 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». El mejor corte es después de la parte 3: contando toda la clase, quedan unas 2 h 10 min antes y 1 h 50 min después.

**Antes de cada cambio** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo, la consola `sqlite3` en su versión 3.35 o más nueva y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/datos/labs/06-cambiar-datos
sqlite3 --version
bash preparar.sh
```

La última orden arma `trabajo/` con cinco bases. `original.db` es de solo lectura: no la vas a cambiar, y es contra la que se compara todo.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `sqlite3` no aparece o es anterior a la 3.35, el `README.md` dice cómo conseguirla y qué usar en su lugar. Si no tenés Bash, también.
- Si la consola muestra `...>` y no pasa nada, falta el `;`. Escribilo y apretá Enter. Si te arrepentiste, escribí `#;` y Enter: da un error y no corre nada. Si `;` y `#;` no hacen nada, quedó una comilla sin cerrar: escribí `'#;` y Enter, y empezá de nuevo esa instrucción. No salgas con Ctrl+D: la consola corre lo que quedó a medias.
- Si dice `no such table`, abriste otro archivo o estás en otra carpeta. La consola crea una base vacía cuando el nombre no existe. Salí con `.quit` y mirá la ruta.
- Si te equivocaste en un cambio, no lo arregles con otro. Salí de la consola, cambiale el nombre a `copia.db`, corré `python3 titeres.py copiar trabajo/original.db trabajo/copia.db` y repetí los pedidos anteriores. Para eso, guardá cada instrucción que funcionó en un archivo de texto.

## 1. Qué dice la documentación (20 min)

Abrí estas tres páginas, en inglés. Tienen un diagrama largo arriba: salteálo y leé solo lo indicado.

- [UPDATE](https://www.sqlite.org/lang_update.html): el primer párrafo del §2.
- [DELETE](https://www.sqlite.org/lang_delete.html): el texto del §1, debajo del diagrama.
- [RETURNING](https://www.sqlite.org/lang_returning.html): el §2, sin entrar en el §2.1, y en el §3, los dos párrafos sobre el orden de las filas.

Para cada pregunta, copiá las cinco o seis palabras en inglés que la contestan y decilo con las tuyas:

1. ¿Qué filas toca un `UPDATE` sin `WHERE`? ¿Y un `DELETE`?
2. Si ninguna fila cumple la condición de un `UPDATE`, ¿es un error?
3. Un `DELETE` tiene condición, y para una fila esa condición da NULL, o sea «no se sabe». ¿La borra o la deja?
4. ¿`RETURNING` muestra los valores de antes o los de después? ¿En qué instrucción cambia la respuesta?
5. ¿En qué orden salen las filas de `RETURNING`?
6. ¿Qué cambios de la base **no** informa `RETURNING`?

Con la respuesta 4, escribí de qué instrucción podrías reconstruir una fila mirando solo lo que devolvió `RETURNING *`.

Si una página no abre, contestá con las lecturas y anotá qué quedó sin cotejar.

**Para retomar:** guardá las seis respuestas. La 3 te va a hacer falta en el pedido 5.

## 2. Los dos primeros pedidos (25 min)

Caso ficticio. Es el inventario de los títeres de la misma compañía. La tabla se llama `titeres`:

| Columna | Qué guarda |
| --- | --- |
| `id` | el número de cada títere; SQLite lo pone solo si no lo das |
| `nombre` | el nombre del personaje; puede repetirse entre obras |
| `obra` | `Faroles`, `Luna` o `Circo` |
| `tecnica` | cómo se maneja: `guante`, `varilla` o `hilo` |
| `caja` | el número de la caja donde se guarda |
| `estado` | `listo`, `a reparar`, `prestado` o NULL si nadie lo anotó |

1. Abrí la copia y mirá la tabla entera. Copiala o dejala a la vista:

   ```text
   sqlite3 trabajo/copia.db
   .mode column
   .nullvalue NULL
   SELECT * FROM titeres;
   ```

2. Los pedidos se cumplen **en orden**. Los dos primeros:

   > 1. Llegó un títere nuevo para Faroles: Lechuza. Es de varilla, va a la caja 3 y está a reparar.
   > 2. Todo lo de Luna que está listo pasa a la caja 7.

3. Para cada pedido, este es el ciclo:
   - marcá en papel, sobre la tabla, qué filas esperás tocar;
   - escribí el `SELECT` y anotá cuántas filas da y qué `id` tienen. En el pedido 1, buscá por nombre y obra si ya estaba;
   - armá el cambio con el mismo `WHERE`, terminalo en `RETURNING *` y releelo antes del `;`;
   - compará los `id` con los que anotaste;
   - predecí qué va a mostrar la comparación con la original y corré `.read comparar.sql`.

4. `comparar.sql` hace las dos preguntas de la lectura 2 juntas. Pone `antes` en las filas de la original que ya no están iguales y `despues` en las de tu copia que no estaban así. Leelo: es un archivo corto. Siempre compara con la original, así que **se acumula**: al terminar el pedido 2 también muestra lo del 1.

5. Anotá cada pedido en una línea de `trabajo/cuentas.txt`, con cinco números: el pedido; las filas de tu **último** `SELECT`, el que tiene el mismo `WHERE` que el cambio; las que devolvió `RETURNING`; y cuántas `despues` y cuántas `antes` muestra `comparar.sql`. En el pedido 1, el `SELECT` es el que busca si ya estaba.

En el pedido 2, ¿todas las filas que devolvió `RETURNING` aparecen en la comparación? Si falta alguna, explicá por qué antes de seguir.

**Para retomar:** guardá tus instrucciones y `cuentas.txt`.

## 3. Los otros tres (30 min)

> 3. Bruno volvió del taller: está listo.
> 4. Los de guante y los de varilla de Faroles van a la caja 2, estén como estén.
> 5. De Circo donamos los que no están prestados: esas filas salen de la tabla. Si de alguno no se sabe si está prestado, no lo saquen y avisen.

El mismo ciclo, con dos cosas más:

- Si el `SELECT` muestra más filas o menos de las que marcaste en papel, **no cambies nada**. Averiguá primero si está mal la condición o tu marca.
- En el pedido 5, después de borrar, mirá qué quedó de Circo. Escribí el aviso que pide la nota y por qué tu condición dejó esa fila sin que la nombraras.

Al terminar, una cuenta de control. Tu copia tiene que tener las 16 filas del principio, más las `despues`, menos las `antes`. Predecí el número y contá las filas.

Escribí cuántas cosas esperás tener mal y corré, fuera de la consola:

```sh
bash check.sh pedidos
```

Dice qué fila o qué número revisar. No dice cómo se arregla. Si una fila sigue mal después de tres intentos, dejá anotado qué probaste: también se entrega.

**Para retomar:** guardá las instrucciones, las cuentas y el aviso del pedido 5.

## 4. Sin WHERE, a propósito (15 min)

En **otra** copia, que después se descarta:

```sh
python3 titeres.py copiar trabajo/original.db trabajo/sin-where.db
sqlite3 trabajo/sin-where.db
```

1. Volvé a tomar el pedido 2. Escribí cuántas filas esperás tocar si le sacás el `WHERE` al `UPDATE`, y cuántas van a quedar distintas de la original. No tienen por qué ser el mismo número.
2. Corré el `UPDATE` sin `WHERE`, con `RETURNING *`, y después `.read comparar.sql`. Compará con lo que escribiste.
3. Mirando **solo** `sin-where.db` y lo que devolvió `RETURNING`, ¿podés decir en qué caja estaba Nube? ¿Dónde está ese dato?
4. Terminá la frase: «Esto lo habría frenado, antes de apretar Enter, …». Después explicá por qué un `SELECT` bien hecho podría **no** haberlo frenado.

**Para retomar:** guardá los dos números y tu frase.

## 5. El informe del museo (30 min)

**Sin ayuda.** Podés mirar las lecturas y tus instrucciones guardadas; nada más. Caso ficticio. Un museo de barrio anota sus radios en la tabla `radios`: `id`, `tipo`, `sala` y `estado` (`funciona`, `no funciona` o `en taller`). Hubo tres pedidos:

> 1. En la sala 4 no hay electricidad: todas las de esa sala quedan en «no funciona».
> 2. Volvieron del taller la 3, la 4 y la 7. Funcionan.
> 3. Las salas 2 y 3 intercambian sus radios.

Quien los cumplió entregó este informe:

> Hice todos los SELECT al empezar, para trabajar tranquilo.
>
> 1. `SELECT` con `sala = 4`: 2 filas. `UPDATE radios SET estado = 'no funciona' WHERE sala = 4 RETURNING *;` devolvió 2. Al comparar con la copia solo cambió la 12. **Falta una: hay que correrlo de nuevo.**
> 2. `SELECT` con `estado = 'en taller'`: 3 filas. `UPDATE radios SET estado = 'funciona' WHERE estado = 'en taller' RETURNING *;` devolvió 3. **Tres y tres: está bien.**
> 3. `SELECT` con `sala = 2`: 3 filas. Con `sala = 3`: 4 filas. `UPDATE radios SET sala = 3 WHERE sala = 2 RETURNING *;` devolvió 3. `UPDATE radios SET sala = 2 WHERE sala = 3 RETURNING *;` devolvió 7. **Son 3 más 4: cierra.**

`trabajo/caso-antes.db` es la base antes de los pedidos y `trabajo/caso-despues.db`, como quedó. Las dos son de solo lectura.

1. Antes de abrirlas, escribí qué conclusiones del informe te convencen y cuáles no.
2. Abrí `caso-despues.db` y compará con la otra. `comparar.sql` no sirve acá: habla de otra tabla. Escribí vos el `ATTACH` y los dos `EXCEPT`.
3. Dictaminá cada punto: qué sostiene la evidencia y qué no. Hacé la lista de las radios que quedaron mal. ¿Cuáles de ellas **no** aparecen en la comparación, y por qué?
4. Hacé una copia de `caso-antes.db` con el nombre `trabajo/caso-corregido.db`, con `titeres.py copiar`, y cumplí ahí los tres pedidos con el ciclo completo.
5. Recién entonces corré `bash check.sh caso`.
6. Escribí qué no se puede saber con lo que hay acá.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las páginas [UPDATE](https://www.sqlite.org/lang_update.html), [DELETE](https://www.sqlite.org/lang_delete.html) y [RETURNING](https://www.sqlite.org/lang_returning.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Los casos, las tablas, los pedidos, el informe y los programas son propios.
