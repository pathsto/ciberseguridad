# Solución: la guía de la base

Las equivocadas son la **3**, la **7** y la **8**.

## Las tres equivocadas

**3. No avisa: crea un archivo vacío.** El error llega con la primera consulta, y dice otra cosa: `no such table: arreglos`. **Evidencia:** en la parte 2, `crear-base` creó `arreglos.db` sin que nadie lo hubiera hecho antes. **Prueba mínima:** `python -c "import sqlite3; sqlite3.connect('no-existe.db').close()"` termina sin error y deja el archivo; después, borralo. Quien siga esta frase va a buscar el problema en las tablas, cuando está en el nombre. **Qué hacía falta:** separar abrir un archivo de leer una tabla.

**7. `IF NOT EXISTS` mira el nombre y nada más.** La tabla `arreglos` ya está, así que esa instrucción no hace nada, y el comando contesta `Listo.`. **Evidencia:** la página de `CREATE TABLE` dice que, si la tabla ya existe, no tiene efecto. **Prueba mínima:** en una copia de la carpeta, agregar una columna en `esquema.sql`, correr `crear-base` y pedir esa columna: `no such column`. **Qué hacía falta:** no confundir «terminó sin error» con «quedó como dice el archivo».

**8. Sin `ORDER BY` no hay ningún orden prometido.** **Evidencia:** la documentación de SQLite dice que queda sin definir. **Prueba mínima:** sacar el `ORDER BY`, reiniciar el servidor y pedir la lista. En la prueba del laboratorio salió 7, 9, 12, 13, 15: por número, y no de la más nueva a la más vieja. Alcanza con mirar la primera: no es el 13 ni el 12, que tienen la fecha más nueva. Después, volver a ponerlo. **Qué hacía falta:** distinguir lo que pasó una vez de lo que alguien garantiza.

## Las correctas que se les parecen

- **1** es correcta, y se separa de la 3 por lo que falta: ahí faltan filas; en la 3 faltan las tablas.
- **6** habla del mismo comando que la 7 y es correcta: no borra. No borrar y actualizar son dos cosas.
- **4 y 5** son correctas las dos. Las respaldan los casos 4 y 3a.
- **2** es correcta: `conexiones.py` da 0 en la conexión suelta y 1 en la de la aplicación.
- **9** es correcta: `fetchone()` devuelve `None`, y sin el `if` saldría una página en blanco con 200.

Los atajos no sirven: hay pares con las dos correctas, la 8 no tiene pareja, y las equivocadas no son las más largas ni la más corta.

> **Fuente:** `IF NOT EXISTS`, de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), y el orden sin definir, del §4 de [SELECT](https://www.sqlite.org/lang_select.html), los dos de SQLite, de dominio público. El caso es propio.
