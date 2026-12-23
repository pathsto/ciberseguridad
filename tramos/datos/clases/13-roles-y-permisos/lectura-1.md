# Lo que no se da, no se puede

## Cuatro maneras de usar la misma base

Caso ficticio. Una mapoteca es una biblioteca de mapas. Esta guarda sus datos en una **base de datos** con tres **tablas**. Una tabla es una lista con columnas fijas, donde cada fila dice un hecho:

| Tabla | Columnas | Una fila |
| --- | --- | --- |
| `mapas` | `id`, `titulo`, `escala` | 1, Laguna Honda, 1:50000 |
| `socios` | `numero`, `nombre`, `telefono` | 11, Amparo, 555-0141 |
| `pedidos` | `id`, `mapa`, `socio`, `estado` | 2, 2, 12, nuevo |

La usan cuatro: quien armó las tablas, el programa del mostrador, un informe mensual y un agente de IA que contesta consultas y anota pedidos. Si los cuatro entran con la misma cuenta, el agente puede ver los teléfonos y aprobar pedidos, aunque nadie se lo haya pedido.

En SQLite, una base es un archivo: quien puede abrirlo lo lee entero. **PostgreSQL**, en cambio, es un programa que queda corriendo y atiende conexiones. Cada conexión entra con un **rol** (*role*), un nombre con el que el servidor decide qué deja hacer. La mapoteca tiene cuatro: `propietario`, `aplicacion`, `lectura` y `agente`.

## El mismo pedido, con dos roles

`SELECT titulo FROM mapas` pide ver una columna de una tabla. En el laboratorio, `intentar.sh` entra con el rol que le digas, manda la instrucción y muestra la respuesta. Nadie dio todavía ningún permiso:

```text
$ bash intentar.sh propietario "SELECT titulo FROM mapas"
rol: propietario
     titulo
----------------
 Laguna Honda
 Paso del Zorro
 Sierra Baja
(3 rows)

código: 00000
```

```text
$ bash intentar.sh lectura "SELECT titulo FROM mapas"
rol: lectura
ERROR:  permission denied for table mapas
código: 42501
```

`lectura` existe, entró con su contraseña y no puede leer. No hizo falta prohibírselo: **sobre una tabla nueva pueden actuar solo su dueño (*owner*), que es el rol que la creó, y los superusuarios**. Cualquier otro necesita que se lo den. Un superusuario es un rol que se saltea estos controles; lo vas a ver en la segunda lectura.

## Tres partes de un permiso

El dueño da un **permiso** (*privilege*) con `GRANT`:

```sql
GRANT SELECT ON mapas TO lectura;
```

Dice qué acción, sobre qué tabla y a qué rol. Las cuatro acciones que más vas a usar son:

| Permiso | Deja |
| --- | --- |
| `SELECT` | leer filas |
| `INSERT` | agregar filas |
| `UPDATE` | cambiar filas que ya están |
| `DELETE` | borrar filas |

Cada una va por separado: poder cambiar no incluye poder borrar. Dos detalles traen sorpresas:

- **Cambiar «la fila 2» también es leer.** `UPDATE pedidos SET estado = 'aprobado' WHERE id = 2` tiene que mirar la columna `id` para encontrarla. Sin `SELECT`, falla aunque el rol tenga `UPDATE`.
- **`GRANT` suma.** Dar hoy solo `SELECT` no achica lo que se dio ayer. Para sacar está `REVOKE`: `REVOKE UPDATE ON pedidos FROM agente;`.

## De una necesidad a un permiso

El programa del mostrador «muestra los pedidos, agrega los nuevos y les cambia el estado; no borra ninguno». Paso por paso:

1. **Quién:** el programa entra como `aplicacion`.
2. **Sobre qué:** la tabla `pedidos`.
3. **Qué acciones pide cada verbo:** mostrar es `SELECT`; agregar, `INSERT`; cambiar, `UPDATE`, que además usa el `SELECT` para encontrar la fila.
4. **Qué queda afuera:** `DELETE`, porque nadie lo necesita.

```sql
GRANT SELECT, INSERT, UPDATE ON pedidos TO aplicacion;
```

`GRANT ALL` sería más corto, y daría también `DELETE` y `TRUNCATE`, que vacía la tabla entera. Tampoco conviene que el programa entre como `propietario`. Borrar la tabla misma, o cambiar sus columnas, no es un permiso que se dé suelto: viene con ser el dueño.

> **Fuente:** quién puede usar un objeto nuevo, qué deja cada permiso y qué queda reservado al dueño, adaptado del [§5.8, «Privileges»](https://www.postgresql.org/docs/17/ddl-priv.html), de la documentación de PostgreSQL 17, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Cambios: traducción, recorte y otro caso. Que SQLite solo tiene los permisos del archivo, de [SQL Features That SQLite Does Not Implement](https://www.sqlite.org/omitted.html), dominio público. El caso y las salidas son propios.
