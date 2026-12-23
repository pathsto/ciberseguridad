# Mostrar una parte

## Los nombres sí, los teléfonos no

El informe de la mapoteca ficticia necesita los nombres de los socios. `GRANT SELECT ON socios TO lectura` le daría la tabla entera, con los teléfonos. Una salida es una **vista** (*view*): una consulta guardada con un nombre, que se usa como si fuera una tabla. La crea `propietario`:

```sql
CREATE VIEW socios_sin_telefono AS
    SELECT numero, nombre FROM socios;

GRANT SELECT ON socios_sin_telefono TO lectura;
```

```text
$ bash intentar.sh lectura "SELECT * FROM socios_sin_telefono"
rol: lectura
 numero | nombre
--------+--------
     11 | Amparo
     12 | Ulises
     13 | Greta
(3 rows)

código: 00000
```

```text
$ bash intentar.sh lectura "SELECT nombre, telefono FROM socios"
rol: lectura
ERROR:  permission denied for table socios
código: 42501
```

`lectura` no tiene nada sobre `socios` y aun así ve los nombres. La vista lee la tabla con los permisos **de su dueño**, no con los de quien consulta. Es una ventana que abrió `propietario`, y muestra dos columnas.

## Dos maneras de romperla

- **Dar además la tabla.** `GRANT SELECT ON ALL TABLES IN SCHEMA public TO lectura` parece cómodo y también incluye `socios`. La vista sigue mostrando dos columnas, y al lado queda la puerta abierta. Probar la vista no alcanza: hay que probar la tabla. `public` es el esquema (*schema*), el grupo donde quedan las tablas si no decís otro.
- **Dar de más sobre la vista.** Por una vista tan simple como esta también se puede escribir. Con `GRANT ALL ON socios_sin_telefono`, `lectura` podría cambiar un nombre o borrar un socio en `socios`, otra vez con los permisos del dueño.

## Qué columnas se pueden escribir

El agente anota pedidos y no los aprueba. Sin `UPDATE` no puede cambiar uno que ya está. ¿Y si lo carga ya aprobado? `INSERT` se puede dar por columna:

```sql
GRANT INSERT (mapa, socio) ON pedidos TO agente;
```

```text
$ bash intentar.sh agente "INSERT INTO pedidos (mapa, socio) VALUES (3, 13)"
rol: agente
INSERT 0 1
código: 00000
```

```text
$ bash intentar.sh agente "INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')"
rol: agente
ERROR:  permission denied for table pedidos
código: 42501
```

En el primero, `estado` toma el valor que la tabla pone por defecto, `nuevo`.

## Leer lo que ya está dado

En la consola de PostgreSQL, `\dp` lista los permisos. Esta es una parte de su salida, con las columnas `Schema`, `Type` y `Policies` recortadas:

```text
        Name         |        Access privileges         |   Column privileges
---------------------+----------------------------------+------------------------
 mapas               | propietario=arwdDxtm/propietario+|
                     | aplicacion=r/propietario        +|
                     | lectura=r/propietario           +|
                     | agente=r/propietario             |
 pedidos             | propietario=arwdDxtm/propietario+| mapa:                 +
                     | aplicacion=arw/propietario      +|   agente=a/propietario+
                     | lectura=r/propietario           +| socio:                +
                     | agente=r/propietario             |   agente=a/propietario
 pedidos_id_seq      |                                  |
 socios              | propietario=arwdDxtm/propietario+|
                     | aplicacion=arw/propietario       |
 socios_sin_telefono | propietario=arwdDxtm/propietario+|
                     | lectura=r/propietario           +|
                     | agente=r/propietario             |
```

Cada línea es `rol=letras/quién lo dio`. Las letras son `r` para `SELECT` (*read*), `a` para `INSERT` (*append*), `w` para `UPDATE` (*write*) y `d` para `DELETE`. Las demás del dueño son otros permisos, como `D`, que es `TRUNCATE`. El permiso del agente para agregar no está en la primera columna, sino en la otra, con sus dos columnas. Quien mira solo la primera no lo ve.

El `+` del final avisa que la celda sigue en el renglón de abajo. `pedidos_id_seq` es el contador con el que PostgreSQL numera los pedidos: nadie recibió nada sobre él, y no hizo falta.

`\dp` dice qué está dado. La prueba dice qué pasa. Conviene tener las dos.

## Decidí vos

El agente puede leer `mapas`, `pedidos` y la vista, y agregar pedidos con mapa y socio. Antes de pasar al chequeo, decidí si puede:

- averiguar el teléfono de Greta;
- aprobar un pedido que anotó él mismo;
- decir qué mapas pidió Greta;
- anotar cien pedidos a nombre de Greta sin que ella lo sepa.

## Para llevarte

- Sobre una tabla nueva actúan solo su dueño y los superusuarios. Lo demás se da, de a una acción, con `GRANT`, y se saca con `REVOKE`.
- Un permiso denegado se muestra con el código `42501`, entrando con ese rol. Otro error, cero filas o una prueba como superusuario no lo muestran.
- Una vista esconde una columna solo si el rol no tiene también permiso sobre la tabla.
- Los permisos dicen qué puede hacer un rol. No dicen si lo que hizo con ellos estaba bien.

> **Fuente:** que la vista se revisa con los permisos de su dueño, adaptado del [§39.5, «Rules and Privileges»](https://www.postgresql.org/docs/17/rules-privileges.html); que por una vista simple se puede escribir, de [CREATE VIEW](https://www.postgresql.org/docs/17/sql-createview.html); `INSERT` por columna y las letras de `\dp`, del [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html). Todo es de la documentación de PostgreSQL 17, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Cambios: traducción, recorte y otro caso. Las salidas son propias.
