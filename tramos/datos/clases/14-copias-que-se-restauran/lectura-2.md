# Restaurar es la prueba

## Un archivo no es una recuperación

El club ficticio ya copia bien su base. ¿Puede decir que está cubierto? Todavía no. Tiene un archivo. Lo que va a necesitar el día malo es una base **andando**, con sus datos y sus reglas. La única forma de saber si el archivo da eso es **restaurarlo**: armar una base a partir de la copia.

Hay una regla para el ensayo y para el día malo: **se restaura en una base nueva, nunca sobre la original**. Si la copia resulta mala, la original sigue ahí. Y aunque la original esté dañada, puede tener filas que la copia no tiene.

## Las mismas filas no son la misma base

El club pasó su base a **PostgreSQL**. A diferencia de SQLite, es un servidor: un programa que atiende a otros por una conexión y guarda muchas bases a la vez. Cada quien se conecta con un **rol**, una cuenta del servidor, y cada tabla tiene un dueño y una lista de permisos que dice qué puede hacer cada rol.

La copia se hace con `pg_dump`, que escribe un archivo con las instrucciones para volver a armar la base:

```sh
pg_dump club > club.sql
createdb -T template0 ensayo
psql -X ensayo < club.sql
```

La primera línea copia. La segunda crea una base vacía, `ensayo`; `template0` es una plantilla sin agregados. La tercera corre el archivo adentro. `pg_dump` da una foto coherente aunque haya gente trabajando.

Después de restaurar se comparan **tres cosas**, porque cada una puede fallar sola:

| Qué | Cómo | Qué se escapa si no se mira |
| --- | --- | --- |
| Filas | El contenido, no solo la cantidad | Una fila de menos y otra de más dan el mismo total |
| Restricciones | Leer la definición y probar una fila mala | Los datos están, pero la base ya no rechaza errores |
| Permisos | Conectarse con cada rol y probar | Quien tenía que entrar no puede, o entra quien no debía |

Una **restricción** es una regla que la base hace cumplir: que una clave no se repita, que el equipo prestado exista.

## Lo que no viaja

`pg_dump` copia **una base**. Los roles son del servidor entero, así que no van en el archivo. Lo que sí va es la orden «esta tabla es de `club_duenio`» o «`club_lectura` puede leerla».

Si se restaura en un servidor recién instalado, esos roles no existen. Cada una de esas órdenes falla:

```text
ERROR:  role "club_duenio" does not exist
```

Y acá está la trampa: por defecto, `psql` **sigue** después de un error y termina con código 0, que en la terminal quiere decir «sin problemas». Las tablas se crean y las filas entran. Un script que mire solo el código de salida va a anotar «restauración correcta».

Se corrige en dos partes:

1. **Crear los roles antes de restaurar.** `pg_dumpall --roles-only` escribe los roles de todo el servidor. Ese archivo incluye los hash de las contraseñas, que son lo que el servidor guarda para comprobarlas: hay que cuidarlo como a una contraseña.
2. **Pedirle a `psql` que pare:** `psql -X -v ON_ERROR_STOP=1 -1 ensayo < club.sql`. Con `ON_ERROR_STOP` corta en el primer error y sale con código 3. Con `-1`, todo va en una sola transacción: entra completo o no entra nada.

## Completalo vos

Alguien del club restauró en un servidor nuevo, sin crear los roles. Entró con el rol administrador, que puede todo, y anotó esta tabla. Le falta la última conclusión:

| Lo que miró | Lo que vio | Qué puede afirmar |
| --- | --- | --- |
| El contenido de `equipos` en las dos bases | Idéntico | Las filas de esa tabla viajaron |
| Una fila repetida, probada en `ensayo` | La base la rechazó | Esa clave viajó |
| Una consulta con el rol administrador | Devolvió filas | ¿Qué dice de los permisos del club? |

Pensá quién hizo esa consulta y a quién le hace caso la lista de permisos. Lo retomás en el chequeo.

> **Fuente:** el uso de `pg_dump`, `template0`, `ON_ERROR_STOP` y `-1`, y que los roles no van en la copia, adaptado del [§25.1](https://www.postgresql.org/docs/17/backup-dump.html) de la documentación de PostgreSQL 17, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: resumen, traducción y otro caso. Los códigos 0 y 3, de la [página de psql](https://www.postgresql.org/docs/17/app-psql.html), y que se copian las contraseñas de los roles, de la de [pg_dumpall](https://www.postgresql.org/docs/17/app-pg-dumpall.html), con la misma licencia. Que importa el procedimiento de restaurar y no el de copiar, de [Security-in-a-Box](https://securityinabox.org/es/files/backup/), Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), resumido. El caso y las tablas son propios.
