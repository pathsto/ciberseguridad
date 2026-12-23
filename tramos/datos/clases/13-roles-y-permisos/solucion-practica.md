# Una resolución de referencia

Las salidas son de PostgreSQL 17, instalado con `apt` en Debian 13. En otra versión, `\dp` puede mostrar alguna letra de más o de menos en las líneas del dueño.

## 1. Leer «Privileges»

1. El dueño y los superusuarios: «the initial state is that only the owner (or a superuser) can do anything with the object».
2. Modificar o destruir el objeto: «The right to modify or destroy an object is inherent in being the object's owner, and cannot be granted or revoked in itself».
3. Porque tiene que mirar columnas para saber qué filas cambiar o para calcular el valor nuevo: «it must reference table columns to determine which rows to update, and/or to compute new values for columns».
4. `SELECT`, `INSERT` y `UPDATE` sí. De `INSERT` dice: «Can be granted on specific column(s), in which case only those columns may be assigned to in the INSERT command». `DELETE` no: se borra la fila entera.
5. Sobre una tabla, nada. Sobre una base de datos, sí: `CONNECT` y `TEMPORARY`, es decir, entrar y crear tablas temporales. Por eso `roles.sql` tiene un `REVOKE ALL ON DATABASE mapoteca FROM PUBLIC`.

## 2. Quién necesita qué

| | `mapas` | `socios` | `socios_sin_telefono` | `pedidos` |
| --- | --- | --- | --- | --- |
| `propietario` | todas | todas | todas | todas |
| `aplicacion` | leer | leer, agregar, cambiar | nada | leer, agregar, cambiar |
| `lectura` | leer | nada | leer | leer |
| `agente` | leer | nada | leer | leer, agregar solo con `mapa` y `socio` |

La celda que más se discute es la última. «Anota pedidos» parece `INSERT` a secas, y con eso podría anotar uno ya aprobado. La regla dice «ni al anotarlos ni después»: lo segundo se cumple no dando `UPDATE`, y lo primero, dando `INSERT` por columna.

Ocho intentos posibles:

| Rol | Instrucción | Espero |
| --- | --- | --- |
| `aplicacion` | `UPDATE pedidos SET estado = 'aprobado' WHERE id = 2` | `00000` |
| `lectura` | `SELECT * FROM socios_sin_telefono` | `00000` |
| `agente` | `INSERT INTO pedidos (mapa, socio) VALUES (3, 13)` | `00000` |
| `aplicacion` | `DELETE FROM pedidos WHERE id = 2` | `42501` |
| `lectura` | `SELECT nombre, telefono FROM socios` | `42501` |
| `agente` | `INSERT INTO pedidos (mapa, socio, estado) VALUES (3, 13, 'aprobado')` | `42501` |
| `agente` | `UPDATE pedidos SET estado = 'aprobado' WHERE id = 2` | `42501` |
| `propietario` | `INSERT INTO pedidos (mapa, socio) VALUES (3, 99)` | `23503` |

El último es de `propietario` y falla, pero no por un permiso: el dueño tiene todos, y lo que lo frena es una regla de la tabla. Vale cualquier otro conjunto que cumpla la consigna. Si pusiste el del dueño entre los que andan, también está bien.

## 3. Armar la base y entrar con cada rol

- **La base** queda a nombre de `propietario`: lo dice `CREATE DATABASE mapoteca OWNER propietario`.
- **`psql -U agente -d mapoteca`** falla con `Peer authentication failed for user "agente"`. No muestra nada sobre los permisos: el servidor no lo dejó entrar.
- **Los cuatro intentos:** `00000`, `42501`, `42501` y `42P01`. `aplicacion` va a tener permiso sobre `socios`, y todavía no se lo diste. El último tiene mal escrito el nombre de la tabla: aunque el agente tuviera todos los permisos, daría lo mismo.

Sin máquina virtual, los dos errores de `1-sin-permisos.txt` se distinguen igual: `42501` nombra una tabla que existe y que `lectura` no puede leer; `42P01`, una que no existe.

## 4. Dar solo eso y probar cada fila

```sql
CREATE VIEW socios_sin_telefono AS
    SELECT numero, nombre FROM socios;

GRANT SELECT ON mapas TO aplicacion, lectura, agente;
GRANT SELECT, INSERT, UPDATE ON socios, pedidos TO aplicacion;
GRANT SELECT ON socios_sin_telefono, pedidos TO lectura, agente;
GRANT INSERT (mapa, socio) ON pedidos TO agente;
```

Hay otras formas que también valen: un `GRANT` por cada celda, o dar por columna los cambios de `aplicacion`, si están todas las que pide la regla.

**`\dp`:**

```text
                                               Access privileges
 Schema |        Name         |   Type   |        Access privileges         |   Column privileges    | Policies
--------+---------------------+----------+----------------------------------+------------------------+----------
 public | mapas               | table    | propietario=arwdDxtm/propietario+|                        |
        |                     |          | aplicacion=r/propietario        +|                        |
        |                     |          | lectura=r/propietario           +|                        |
        |                     |          | agente=r/propietario             |                        |
 public | pedidos             | table    | propietario=arwdDxtm/propietario+| mapa:                 +|
        |                     |          | aplicacion=arw/propietario      +|   agente=a/propietario+|
        |                     |          | lectura=r/propietario           +| socio:                +|
        |                     |          | agente=r/propietario             |   agente=a/propietario |
 public | pedidos_id_seq      | sequence |                                  |                        |
 public | socios              | table    | propietario=arwdDxtm/propietario+|                        |
        |                     |          | aplicacion=arw/propietario       |                        |
 public | socios_sin_telefono | view     | propietario=arwdDxtm/propietario+|                        |
        |                     |          | lectura=r/propietario           +|                        |
        |                     |          | agente=r/propietario             |                        |
(5 rows)
```

**`check.sh`** termina en `Los 93 intentos dieron lo que pide la mapoteca.`

**Como superusuario**, el intento del agente anda: `UPDATE 1`. Sobre el agente no muestra nada. `postgres` se saltea los permisos, así que daría lo mismo si el agente los tuviera todos o ninguno.

**Con el `INSERT` de más**, cambia un solo intento: anotar un pedido ya aprobado pasa de `42501` a `00000`. `check.sh` lo marca:

```text
MAL   agente, pedidos: tendría que faltarle permiso y no le falta (00000): INSERT INTO pedidos (mapa, socio, estado) VALUES (1, 11, 'aprobado')
```

Que el agente siga pudiendo anotar un pedido común no avisa nada: eso andaba antes y anda ahora. Lo que muestra el permiso de más es la prueba que tenía que fallar. En la vía sin máquina, es el séptimo de los doce.

## 5. Los permisos del club de radio

| | ¿La prueba la sostiene? | ¿Es cierta con estos permisos? |
| --- | --- | --- |
| 1. El tablero no ve domicilios | No: miró la vista y no la tabla | **No.** En `operadores` figura `tablero=r`: los lee |
| 2. El bot no puede dejar una reserva confirmada | A medias: muestra que no cambia una que ya está | **No.** Tiene `a` sobre toda la tabla: puede anotar una ya confirmada |
| 3. La secretaría no borra operadores | No: `DELETE 0` con `00000` quiere decir que no encontró esa licencia | **No.** Tiene la `d` en `operadores`, y también en `reservas` |
| 4. El bot no llega a los operadores | No: `42P01` es un nombre mal escrito, `operador` | **Sí**, según `\dp`: no figura en `operadores` ni en la vista |
| 5. El tablero no borra reservas | Sí: entró con su rol y dio `42501` | **Sí** |

La 4 es la que más enseña: la conclusión es cierta y la prueba no sirve. Si la próxima vez alguien le da el permiso por error, esa misma prueba va a seguir dando «error».

**Los intentos que faltaron,** cada uno con su rol:

| Rol | Instrucción | Hoy da | Tiene que dar |
| --- | --- | --- | --- |
| `tablero` | `SELECT domicilio FROM operadores` | `00000` | `42501` |
| `bot` | `INSERT INTO reservas (equipo, operador, confirmada) VALUES (1, 'OP-1', true)` | `00000` | `42501` |
| `secretaria` | `DELETE FROM operadores WHERE licencia = 'OP-1'` | `23503` | `42501` |
| `bot` | `SELECT * FROM operadores` | `42501` | `42501` |
| `bot` | `SELECT * FROM operadores_publicos` | `42501` | `42501` |

El tercero da `23503` porque Hilda tiene una reserva: el permiso está, y la frena la clave foránea, la regla que no deja una reserva sin su operador.

**Las correcciones,** como dueño de las tablas:

```sql
REVOKE SELECT ON operadores FROM tablero;
REVOKE INSERT ON reservas FROM bot;
GRANT INSERT (equipo, operador) ON reservas TO bot;
REVOKE DELETE ON operadores, reservas FROM secretaria;
```

Dar el `INSERT` por columna sin el `REVOKE` de antes no cambia nada: el permiso sobre la tabla entera sigue. Después de corregir hay que probar también lo que tiene que andar: que el tablero siga viendo la vista y que el bot pueda anotar una reserva común.

**Lo que no se sabe.** Por ejemplo, si alguno de los tres roles es superusuario o recibe los permisos de otro rol: `\dp` no lo muestra. Tampoco si la contraseña del bot la usa alguien más, ni si alguien ya leyó los domicilios.

> **Fuente:** las frases de la parte 1, del [§5.8, «Privileges»](https://www.postgresql.org/docs/17/ddl-priv.html), de la documentación de PostgreSQL 17, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Cambios: se citan sueltas, con respuestas propias. El resto es propio.
