# Una columna más en una tabla con filas

## El archivo que crea las tablas llega tarde

Caso ficticio. Un banco de semillas barrial anota sus sobres en una base de SQLite, un archivo con tablas. Esta es `sobres`:

| id | especie | cantidad |
| --- | --- | --- |
| 1 | Albahaca | 40 |
| 2 | Zapallo | 12 |
| 3 | Acelga | 75 |

Ahora quieren saber de dónde vino cada sobre. ¿Alcanza con sumar `origen` al `CREATE TABLE` que arma la base? Para una base nueva, sí. A la que ya existe no le hace nada: con `IF NOT EXISTS`, la instrucción ve que hay una tabla con ese nombre y termina; sin eso, falla. Borrarla y crearla de nuevo pierde los sobres.

Hace falta un programa que cambie las tablas **y conserve lo que tienen**. Eso es una **migración** (*migration*).

## Agregar la columna

```sql
ALTER TABLE sobres ADD COLUMN origen TEXT;
```

`ALTER TABLE` cambia la forma de una tabla que ya está. `ADD COLUMN` le suma una columna, siempre al final. Las tres filas siguen ahí. ¿Qué dicen en `origen`? Depende de cómo se la escriba:

| La columna nueva | Las filas viejas | Una fila nueva que no la nombra |
| --- | --- | --- |
| `origen TEXT` | `NULL`, sin valor | `NULL` |
| `origen TEXT DEFAULT 'sin dato'` | `sin dato` | `sin dato` |
| `origen TEXT NOT NULL DEFAULT 'sin dato'` | `sin dato` | `sin dato`; y si alguien manda `NULL`, la base lo rechaza |
| `origen TEXT NOT NULL` | No se agrega | |

`DEFAULT` da el valor por defecto. `NOT NULL` prohíbe que falte. En la última línea se prohíbe que falte y no se dice qué poner en las tres filas que ya están. SQLite no lo adivina:

```text
Cannot add a NOT NULL column with default value NULL
```

No cambió nada: la tabla sigue como estaba.

Y acá hay una trampa. **Si la tabla no tiene filas, esa misma instrucción funciona.** Quien prueba su migración en una base recién creada la ve pasar, y el error aparece el día que la corre sobre los datos de verdad. Una migración se prueba con filas.

## El valor por defecto también afirma algo

¿Y `DEFAULT 'propio'`? A la base le da igual. Pero desde ese día la tabla diría que la albahaca, el zapallo y la acelga son de cosecha propia, y nadie lo averiguó. El valor por defecto se escribe una vez y habla de **todas** las filas viejas. `sin dato` no inventa nada.

A veces la organización sí toma una decisión: «lo que nadie clasificó se trata como normal». Vale, y tiene un costo: después no se distingue lo que alguien miró de lo que nadie miró.

## Un número para saber por dónde va

¿Cómo sabe el programa si esa base ya tiene el cambio? SQLite guarda en cada archivo un número entero para que lo use quien quiera: `user_version`. Empieza en 0, y SQLite no lo mira ni lo cambia.

```sql
PRAGMA user_version;
PRAGMA user_version = 1;
```

La primera línea lo lee; la segunda lo cambia. Con eso las migraciones se numeran: la 1 lleva la base de la versión 0 a la 1, la siguiente, de la 1 a la 2. Cada una mira el número antes de empezar. Si su cambio ya está hecho, no hace nada.

Es una anotación, no un control. Si alguien escribe `1` sin agregar la columna, la base dice 1 y la columna no está.

## Cuando no alcanza con agregar

`ADD COLUMN` no hace todo. No puede sumar una columna `UNIQUE`, por ejemplo. SQLite también tiene instrucciones para cambiar un nombre y para quitar una columna. Para casi todo lo demás, su documentación da una receta: crear una tabla nueva con la forma buena, pasarle las filas, borrar la vieja y ponerle su nombre a la nueva, en una sola transacción. En esta clase alcanza con agregar.

> **Fuente:** qué columnas se pueden agregar, qué valor leen las filas viejas y la receta para los demás cambios, de «ALTER TABLE ADD COLUMN» y «Making Other Kinds Of Table Schema Changes», en [ALTER TABLE](https://www.sqlite.org/lang_altertable.html); `user_version`, de [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version). Los dos, del proyecto SQLite, de dominio público. Cambios: traducción, resumen y ejemplos propios. La página no hace diferencia entre una tabla vacía y una con filas; que en la vacía la instrucción funciona se comprobó en la prueba del laboratorio, con SQLite 3.45.1.
