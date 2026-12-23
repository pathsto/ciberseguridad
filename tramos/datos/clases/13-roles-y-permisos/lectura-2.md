# Qué demuestra un intento

## Un error no siempre es un «no podés»

Seguimos en la mapoteca ficticia, ahora con los permisos ya dados. El agente puede leer y agregar pedidos, y no puede cambiarlos. Mirá tres intentos que salieron mal:

```text
$ bash intentar.sh agente "UPDATE pedidos SET estado = 'aprobado' WHERE id = 2"
rol: agente
ERROR:  permission denied for table pedidos
código: 42501
```

```text
$ bash intentar.sh agente "INSERT INTO pedidos (mapa, socio) VALUES (3, 99)"
rol: agente
ERROR:  insert or update on table "pedidos" violates foreign key constraint "pedidos_socio_fkey"
DETAIL:  Key (socio)=(99) is not present in table "socios".
código: 23503
```

```text
$ bash intentar.sh lectura "SELECT titulo FROM mapa"
rol: lectura
ERROR:  relation "mapa" does not exist
LINE 1: SELECT titulo FROM mapa
                           ^
código: 42P01
```

Los tres dicen `ERROR`. Solo el primero habla de permisos. En el segundo, el agente **sí** pudo agregar: PostgreSQL revisó el permiso, siguió, y recién entonces una regla de la tabla rechazó un pedido para un socio que no existe. En el tercero, alguien escribió `mapa` en vez de `mapas`.

Para no depender del texto, que puede salir en otro idioma, cada respuesta tiene un código de cinco caracteres, el **SQLSTATE**:

| Código | Qué pasó | Qué muestra sobre el permiso |
| --- | --- | --- |
| `00000` | anduvo | que lo tiene |
| `42501` | falta un permiso | que le falta al menos uno de los que pide esa instrucción |
| `23503`, `23514` | una regla de la tabla rechazó el dato | que lo tiene: el intento llegó hasta la regla |
| `42P01` | no encuentra esa tabla | nada |

Con `42501`, fijate cuál falta. Si el rol tampoco puede leer la tabla, un `UPDATE` o un `DELETE` con `WHERE` falla por `SELECT`, y no sabés si tiene el otro. En la mapoteca, el agente sí puede leer `pedidos`: lo que le falta es `UPDATE`.

## «No borró nada» tampoco es un «no podés»

El programa del mostrador sí puede cambiar pedidos. Alguien prueba con uno que no existe:

```text
$ bash intentar.sh aplicacion "UPDATE pedidos SET estado = 'aprobado' WHERE id = 99"
rol: aplicacion
UPDATE 0
código: 00000
```

`UPDATE 0` quiere decir que encontró cero filas para cambiar. El código es `00000`: el permiso está. Con un rol que no lo tiene, la misma instrucción da `42501`, aunque el pedido 99 no exista, porque el permiso se revisa antes de buscar las filas.

## Con quién entraste

Este intento es el mismo del principio, hecho con el superusuario `postgres`:

```text
$ sudo -u postgres psql -X -d mapoteca -c "BEGIN; UPDATE pedidos SET estado = 'aprobado' WHERE id = 2; ROLLBACK;"
BEGIN
UPDATE 1
ROLLBACK
```

`BEGIN` y `ROLLBACK` hacen que el cambio se deshaga. Anduvo, y no dice nada del agente: **un superusuario se saltea todos los controles de permisos**. Con él anda lo que tiene que andar y también lo que tendría que fallar.

Desde ahí se puede pasar a otro rol con `SET ROLE`:

```text
$ sudo -u postgres psql -X -d mapoteca -c "SET ROLE agente; SELECT session_user, current_user;"
SET
 session_user | current_user
--------------+--------------
 postgres     | agente
(1 row)
```

Los permisos sobre las tablas pasan a ser los de `current_user`. Pero quien entró sigue siendo `postgres`: no se probó que el agente pueda entrar ni con qué contraseña, y con `RESET ROLE` se vuelve atrás. Por eso, en esta clase **cada prueba entra con el rol que se quiere probar**.

## Antes de los permisos está la puerta

PostgreSQL primero decide si te deja entrar. En Debian, sin decirle a dónde conectarse, pasa esto:

```text
$ psql -U agente -d mapoteca
psql: error: connection to server on socket "/var/run/postgresql/.s.PGSQL.5432" failed: FATAL:  Peer authentication failed for user "agente"
```

El método **peer** compara tu usuario de Linux con el rol que pedís. No sos el usuario de Linux `agente`, así que no entrás. Nadie llegó a mirar los permisos: este error no muestra que al agente le falte alguno. Con `-h localhost`, la conexión va por la red interna de la máquina y PostgreSQL pide la contraseña del rol.

## Armar una prueba

Para mostrar que el agente no puede aprobar pedidos hacen falta dos intentos con **la misma instrucción**:

1. Con un rol que sí puede, da `00000`: la instrucción está bien escrita.
2. Con `agente`, da `42501`.

Ahora completá vos la última celda:

| Rol | Instrucción | Código | ¿Tiene el permiso? |
| --- | --- | --- | --- |
| `aplicacion` | `DELETE FROM pedidos WHERE id = 2` | `42501` | no |
| `propietario` | `DELETE FROM mapas WHERE id = 1` | `23503`, hay pedidos de ese mapa | … |

> **Fuente:** los códigos y el consejo de mirar el código y no el texto, del [apéndice A, «PostgreSQL Error Codes»](https://www.postgresql.org/docs/17/errcodes-appendix.html); que el superusuario se saltea los controles, del [§21.2, «Role Attributes»](https://www.postgresql.org/docs/17/role-attributes.html); `SET ROLE`, de [su página](https://www.postgresql.org/docs/17/sql-set-role.html), y peer, del [§20.9](https://www.postgresql.org/docs/17/auth-peer.html). Todo es de la documentación de PostgreSQL 17, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Cambios: resumen y otro caso. Las salidas son propias.
