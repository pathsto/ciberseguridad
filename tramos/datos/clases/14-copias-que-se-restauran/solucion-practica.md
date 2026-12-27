# Una resolución de referencia

La parte de SQLite se corrió con la consola 3.51.0 y con la 3.45.1. La de PostgreSQL, con la versión 16.16 en Ubuntu, con las órdenes de `postgres/salidas.txt`. **No se corrió en Debian 13**, que trae PostgreSQL 17: ahí la lista de permisos del dueño muestra además una `m`.

## 1. Leer cómo se arruina una copia

1. Una parte de antes de la transacción y otra de después.
2. `sqlite3_rsync`, `VACUUM INTO` y la API de copia. Copiar el archivo a secas es seguro si no hay ninguna transacción en curso mientras se copia.
3. Si la última escritura falló, por ejemplo por un corte de luz: ahí el archivo vecino tiene lo que hace falta para volver a un estado bueno.
4. «Copying a database file without also copying its journal»: copiar la base sin su journal.

## 2. Tres momentos de una escritura

| Copia | Rondas que dio | ¿Existió para la base? |
| --- | --- | --- |
| Momento 1, `cp` | 600 en la 7 | Sí, es el estado anterior |
| Momento 1, `VACUUM INTO` | 600 en la 7 | Sí |
| Momento 2, `cp` | 265 en la 7 y 335 en la 8 | **No** |
| Momento 2, `VACUUM INTO` | No hay copia: `database is locked` | — |
| Momento 3, `cp` | 600 en la 8 | Sí |

El reparto del momento 2 puede darte otros números. Lo que importa es que aparecen las dos rondas.

En el momento 2 hay un archivo nuevo, `orquideario.db-journal`: es lo que SQLite usaría para volver atrás. `trabajo/copia-2.db` no se crea.

Esta es la salida de `mirar.sql` sobre `cp-2.db`:

```text
ok
plantas|600
floraciones|40
ronda|7|265
ronda|8|335
```

- **Qué se ve normal:** las tres primeras líneas. La estructura está bien y no falta ninguna fila. La delatan las dos rondas, y solo para quien conoce la regla de la casa: una ronda abona todas las plantas en una transacción.
- **`cp-1.db` no prueba que `cp` sirva.** En el momento 1 los cambios todavía estaban en la memoria del programa. El que copia no eligió ese momento ni tiene cómo saber en cuál está.
- **El script que usa `cp` si `VACUUM INTO` falla** copia a secas justo cuando la base avisó que está escribiendo. Tendría que esperar, volver a probar y, si no puede, avisar que no hay copia.

## 3. Restaurar y contar lo que falta

1. La original es `-rw-------` y la copia nació `-rw-r--r--`, si tu `umask` es la habitual, 022. Las otras cuentas de la máquina que puedan llegar a la carpeta leen la copia, y no la original. Con `umask 077` nace cerrada.
2. Porque `copia-1.db` está terminada y nadie escribe en ella. Es la condición del §1.2.
3. Las dos filas se rechazan: las reglas viajaron.

   ```text
   Error: stepping, CHECK constraint failed: sala IN ('norte', 'sur') (19)
   Error: stepping, FOREIGN KEY constraint failed (19)
   ```

   Si la segunda entró, faltó el `PRAGMA` en esa misma conexión. Borrala con `DELETE FROM floraciones WHERE id = 70;`.
4. Las plantas pasaron de 600 a 601, y de la ronda 7 a la 8. Floraciones hay 40 en las dos. **No** se puede afirmar que esa tabla no cambió: un total igual puede esconder una fila de menos y otra de más.
5. En floraciones:

   ```text
   12d11
   < 12|156|2026-09-12
   40a40
   > 41|601|2026-10-03
   ```

   Si `restaurada.db` reemplazara a la original:
   - se perdería la ronda 8 de las 600 plantas, la planta 601 y su floración 41;
   - **volvería** la floración 12, que alguien había borrado.
6. Tres líneas que empiezan con `bien`.

## 4. La sidrería

| Archivo | `integrity_check` | Litros en total | Variedades distintas | Mediciones |
| --- | --- | --- | --- | --- |
| `lunes.db` | `ok` | 6000 | 3 | 40 |
| `martes.db` | `ok` | 5200 | 3 | 46 |
| `miercoles.db` | `ok` | 6000 | 1 | 49 |
| `hoy.db` | `ok` | 6000 | 1 | 52 |

El total sale de sumar los litros de `tanques` y los de `barricas`.

- **`miercoles.db`** es la más nueva y cierra perfecto. No sirve para recuperar las variedades: se hizo después del error y lo tiene adentro. Es una buena copia de una base equivocada.
- **`martes.db`** es una mezcla. Faltan justo 800 litros: el tanque 1 ya los había entregado y las barricas 1 a 8 siguen en 0. No se puede restaurar entera. Su columna de variedades coincide con la del lunes, pero eso se sabe recién al compararla con una copia coherente.
- **`lunes.db`** cierra en 6000, tiene las tres variedades y es de antes del error. **Es la que restauraría**, en una base nueva y sin tocar `hoy.db`.

**Si reemplazara entera a `hoy.db`** se perderían las doce mediciones de la 41 a la 52 y el pasaje de los 800 litros: la base diría que siguen en el tanque 1.

**Una reparación que pierde menos:** el error tocó solo la columna `manzana` de `barricas`. Con el programa cerrado, para que no entre nada en el medio, hacer una copia de `hoy.db` con `VACUUM INTO` y, en esa copia, volver a poner la variedad de cada barrica según `lunes.db`, por su `id`. Después comprobar que hay tres variedades, 6000 litros y 52 mediciones, y recién ahí ponerla en uso. Restaurar y volver a cargar a mano lo que falta también es válido si se dice cuánto hay que cargar.

**Qué queda sin probar:** si alguien cambió bien la variedad de otra barrica entre el lunes a la noche y el miércoles a las 10, y cuál era la corrección de la barrica 14. Eso no está en ninguna copia: hay que preguntarlo.

## 5. Dos servidores de práctica

1. Los roles que son dueños de algo o que recibieron permisos. Si no están, los objetos no recuperan su dueño ni sus permisos.
2. Sigue. Con `ON_ERROR_STOP` corta en el primer error y sale con 3, pero lo que ya entró queda. Con `-1` todo va en una transacción: si algo falla, no queda nada.
3. Los roles y los *tablespaces* (dónde guarda cada cosa el servidor), que son del servidor entero, y todas las bases.
4. Los permisos:

| Rol | `plantas` | `floraciones` |
| --- | --- | --- |
| `orq_duenio` | Todos, por ser el dueño | Todos, por ser el dueño |
| `orq_app` | leer, agregar, modificar | leer, agregar, borrar |
| `orq_lectura` | leer | nada |

5. Nada: `taller` tiene `UPDATE` sobre la tabla entera, así que sigue cambiando precios.
6. La tabla completa, porque la línea sin nombre se la da a todos los roles. También la vista.
7. Se rompe marcar un arreglo como listo: `WHERE id = 7` necesita leer `id`, y da `42501`. También deja de leer. Agregar arreglos sigue andando.
8. Las órdenes:

   ```sql
   REVOKE SELECT ON arreglos FROM reparto, PUBLIC;
   REVOKE INSERT, UPDATE ON arreglos FROM taller;
   GRANT INSERT (id, prenda, precio), UPDATE (listo) ON arreglos TO taller;
   ```

   `taller` conserva `SELECT`. Si le dejaste `INSERT` sobre toda la tabla, puede agregar un arreglo ya listo.

   Vale otro camino que deje los mismos permisos. Por ejemplo, quitarle todo a `taller` con `REVOKE ALL` y volver a darle `SELECT` junto con los permisos por columna. La primera orden hace falta igual.
9. Por ejemplo:

   | Rol | Intento | Código |
   | --- | --- | --- |
   | `taller` | `UPDATE arreglos SET precio = 1 WHERE id = 7` | `42501` |
   | `taller` | `UPDATE arreglos SET listo = true WHERE id = 7` | `00000` |
   | `reparto` | `SELECT * FROM arreglos` | `42501` |
   | `reparto` | `SELECT * FROM arreglos_listos` | `00000` |
10. No. Tenía permiso para agregar, y el valor no cumplió la regla. Si faltara el permiso, daría `42501`.

## 6. Restaurar en una máquina sin historia

1. El archivo tiene las órdenes para crear las tablas y, a continuación de cada `COPY`, **las filas a la vista**. Quien lo consiga tiene los datos sin pasar por ningún permiso.
2. Fallan cinco órdenes y el código es 0. El script diría que salió bien.

   ```text
   ERROR:  role "orq_duenio" does not exist
   ERROR:  role "orq_duenio" does not exist
   ERROR:  role "orq_app" does not exist
   ERROR:  role "orq_app" does not exist
   ERROR:  role "orq_lectura" does not exist
   ```

3. `diff` no muestra nada: las filas son iguales.
4. `\d floraciones` da lo mismo y la fila mala se rechaza: `violates foreign key constraint "floraciones_planta_fkey"`.
5. En `ensayo`, el dueño de las dos tablas es `postgres` y la columna de permisos está vacía. `orq_lectura` ni siquiera entra: `role "orq_lectura" does not exist`.
6. Viajaron las filas y las restricciones. No viajó el dueño, porque fallaron las dos `OWNER TO`. No viajaron los permisos, porque fallaron las tres `GRANT`.

## 7. Restaurar bien y decir qué se perdió

1. La línea de `orq_app` tiene su contraseña como hash, `SCRAM-SHA-256$…`. No es la contraseña, pero quien tiene el hash puede probar contraseñas en su máquina, sin límite de intentos.
2. No puede: `permission denied for table plantas`. El mensaje cambió porque ahora el rol existe. Las `GRANT` que habían fallado no se repiten solas.
3. Código 0 y ningún `ERROR`. Dueños y permisos son los de la original, y `orq_lectura` cuenta 6 plantas. Si pide `floraciones`, recibe `permission denied`, igual que en la original. Quién puede conectarse a la base es otro permiso: `pg_dump` lo copia solo con `--create`.
4. Siete líneas que empiezan con `bien`.
5. Las diferencias:

   ```text
   2c2
   < 2|Miltonia|norte
   ---
   > 2|Miltonia|sur
   6a7
   > 7|Miltonia|sur
   ```

   ```text
   4d3
   < 4|5|2026-09-21
   5a5
   > 6|7|2026-10-03
   ```

   Se perderían la mudanza de la planta 2, la planta 7 y su floración 6. Volvería la floración 4, que se había borrado. Las floraciones son 5 en las dos bases.
6. Los tiempos dependen de tu máquina. No sirven para prometer nada, por lo menos por dos razones: la base real tiene otro tamaño, y el reloj no contó instalar el servidor, crear los roles, comprobar ni volver a conectar los programas.

**Lo que esto no demuestra:** que la copia de mañana vaya a servir. Se probó una copia, una vez. Tampoco dice si el archivo sobreviviría a la rotura del disco: está en el mismo.

> **Fuente:** las respuestas de la parte 1, de [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html), documentación de SQLite, dominio público. Las de la parte 5, del [§25.1](https://www.postgresql.org/docs/17/backup-dump.html), y lo que agrega `--create`, de la página de [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html), © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). El resto es propio.
