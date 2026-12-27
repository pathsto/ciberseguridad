# Solución de referencia

Las salidas son de la consola de SQLite 3.51.0, con `.mode column` y `.nullvalue -null-`. En otra versión puede cambiar la alineación; los valores son los mismos. Tus consultas pueden estar escritas de otra manera: lo que importa es qué filas traen, y por qué.

## 1. La fuente y la tabla de verdad

Las que no se sostienen son la **b** y la **d**.

- **a)** Se sostiene: «the only records kept by a WHERE are those for which the test is true».
- **b)** No. La página muestra esa consulta y dice que no produce salida: «produces no output, and neither does». Para traer las que tienen fecha se usa `IS NOT NULL`.
- **c)** Se sostiene: las funciones como min, max o avg «ignore null values».
- **d)** No: «null is not zero, False, or the empty string».
- **e)** Se sostiene: «We still have to decide whether this is the right thing to do or not».

| A | B | A `AND` B | A `OR` B |
| --- | --- | --- | --- |
| V | V | V | V |
| V | F | F | V |
| V | D | **D** | **V** |
| F | V | F | V |
| F | F | F | F |
| F | D | **F** | **D** |
| D | V | **D** | **V** |
| D | F | **F** | **D** |
| D | D | **D** | **D** |

`NOT` V es F, `NOT` F es V y `NOT` D es **D**.

El error más común es poner D en todas las filas que tienen una D. Un solo falso ya decide un `AND`, y un solo verdadero ya decide un `OR`: ahí el dato que falta no importa.

```text
sqlite> SELECT 1 AND NULL, 0 AND NULL, NULL AND NULL;
1 AND NULL  0 AND NULL  NULL AND NULL
----------  ----------  -------------
-null-      0           -null-
```

## 2. Las tres cuentas

```sql
SELECT id, aprobo FROM accesos WHERE aprobo = 'Vera';    -- vera.sql: 5 filas
SELECT id, aprobo FROM accesos WHERE aprobo <> 'Vera';   -- otra.sql: 6 filas
SELECT id, aprobo FROM accesos WHERE aprobo IS NULL;     -- no-se-sabe.sql: 4 filas
```

| Grupo | `id` | Filas |
| --- | --- | --- |
| aprobó Vera | 1, 4, 6, 9, 12 | 5 |
| aprobó otra persona | 2, 5, 8, 11, 14, 15 | 6 |
| no se sabe | 3, 7, 10, 13 | 4 |

5 + 6 + 4 = 15. `NOT (aprobo = 'Vera')` también sirve para el segundo grupo y trae las mismas 6. Si agregaste `AND aprobo IS NOT NULL`, está bien y no cambia nada: esas filas ya quedaban afuera.

Dos versiones que fallan:

- `aprobo = NULL` para el tercero trae 0 filas. La suma da 11 y te avisa.
- `aprobo IS NOT 'Vera'` para el segundo trae 10. En SQLite, `IS NOT` compara tratando a NULL como un valor más, así que entran también los 4 que no se saben. La suma da 19: hay filas contadas dos veces.

**La incubadora.** Son la 3, la 7 y la 14. De la 3 y la 7 no se sabe quién las aprobó; la 14 la aprobó Nico.

```sql
SELECT id, lugar, aprobo
FROM accesos
WHERE lugar = 'incubadora' AND (aprobo <> 'Vera' OR aprobo IS NULL);
```

Sin los paréntesis salen cinco: 3, 7, 10, 13 y 14. `AND` se resuelve primero, y el `OR aprobo IS NULL` queda suelto y trae accesos a otros lugares. Sin el `IS NULL` sale solo la 14, y se pierden justo los dos que nadie puede respaldar.

**Qué demuestra y qué no.** Que cada fila está en un grupo y solo en uno. No demuestra que lo anotado sea cierto: la fila 1 dice «Vera» porque alguien escribió «Vera».

## 3. La consulta que no trae a nadie

Tendrían que salir Ramiro y Delfina: no están en la columna `aprobo`. No sale nadie, y quien solo mira la pantalla concluye que las cinco personas aprobaron algo.

La consulta de adentro devuelve 15 valores, y cuatro son NULL. La condición, fila por fila:

```text
sqlite> SELECT nombre, nombre NOT IN (SELECT aprobo FROM accesos) AS no_figura FROM equipo;
nombre   no_figura
-------  ---------
Vera     0
Nico     0
Olga     0
Ramiro   -null-
Delfina  -null-
```

- **Olga** está en la lista. Uno de los «distinto de» es falso, y un falso decide el `AND`: da falso.
- **Ramiro** es distinto de todos los nombres conocidos, pero no se sabe si es distinto de los cuatro que faltan. Verdadero `AND` desconocido da desconocido, y no sale.

La corrección saca los NULL de la lista:

```sql
SELECT nombre
FROM equipo
WHERE nombre NOT IN (SELECT aprobo FROM accesos WHERE aprobo IS NOT NULL);
```

```text
nombre
-------
Ramiro
Delfina
```

El `IS NOT NULL` va **adentro**, donde está el problema. Afuera, `nombre IS NOT NULL` no cambia nada: a `equipo` no le falta ningún nombre.

**Qué se puede afirmar.** «Ramiro y Delfina no figuran en ninguna de las 11 filas donde se anotó quién aprobó». No se puede decir «nunca aprobaron un acceso»: las filas 3, 7, 10 y 13 pueden ser de cualquiera. La consulta corregida devuelve filas porque **le cambiamos la pregunta**, no porque ahora sepamos más.

7. Frena la 2: Ancla se reunió a la mañana y a la tarde. La que cumple es `UNIQUE (grupo, fecha, turno)`. Acepta Brújula el 10 de julio a la tarde. Rechaza otro Brújula el 10 de julio a la mañana, aunque cambien el tipo y el invitado.
8. Deja pasar «con invitado» con NULL, como la fila 3, porque `NULL <> ''` da NULL. También deja pasar «abierto» con un nombre. La que cumple:

   ```sql
   CHECK (
     (tipo = 'abierto' AND invitado IS NULL)
     OR (tipo = 'con invitado' AND invitado IS NOT NULL AND invitado <> '')
   )
   ```

   Acepta «con invitado, Ana» y rechaza «con invitado, NULL».
9. Hay que mirar todas las filas del grupo en el mes, y un `CHECK` mira una sola. Además, lo que falta es una fila: no hay nada que rechazar. Lo cuida una persona o un programa que consulte a fin de mes.
10. Son tres filas:
    - **La 4 y la 5** impiden el `UNIQUE`. Son iguales salvo el `id`: hay que averiguar si fue un encuentro cargado dos veces o si uno era en otro turno. Lo sabe quien coordina Brújula. Si está repetido, se borra uno, y se mira si otra tabla lo usaba.
    - **La 3** impide el `CHECK`. Se pregunta quién fue. Si no vino nadie, el tipo estaba mal. Escribir «desconocido» hace entrar la fila y esconde la duda.

## 4. Las llaves del taller

En la tabla entera se ve algo que las cuentas no muestran:

```text
sqlite> SELECT * FROM llaves;
id  persona  lugar      autorizo
--  -------  ---------  --------
1   Aldo     barnizado  Iris
2   Berta    maderas    Tomás
3   Ciro     barnizado
4   Dora     maderas    Iris
5   Ema      entrada    -null-
6   Fabio    entrada    Julia
7   Aldo     maderas    Iris
8   Greta    barnizado  -null-
9   Berta    entrada    Iris
10  Greta    maderas    Tomás
11  Fabio    barnizado
12  Ciro     entrada    -null-
```

Las filas 3 y 11 están en blanco **aunque la consola muestra los NULL como `-null-`**. Tienen un texto vacío, y `autorizo = ''` las trae.

| Punto | Dictamen |
| --- | --- |
| 1 | Se sostiene: son la 1, la 4, la 7 y la 9. |
| 2 | No. Las 5 son la 2, la 3, la 6, la 10 y la 11. Un texto vacío es distinto de «Iris», así que la 3 y la 11 entraron, y no dicen quién autorizó. Otra persona autorizó **3**. |
| 3 | La consulta trae bien los 3 NULL, pero la cuenta queda corta. No se sabe quién autorizó **5**: la 3, la 5, la 8, la 11 y la 12. |
| 4 | La suma está bien y la conclusión no. Muestra que ninguna fila quedó afuera ni se contó dos veces. No muestra que estén en el grupo correcto. |
| 5 | No. La lista de adentro tiene NULL, así que `NOT IN` no puede dar verdadero para nadie. Corregida, sale **Saúl**. |
| 6 | No. Que Iris autorice seguido no dice quién autorizó esas. Además son 5, no 3. |

```sql
SELECT id FROM llaves WHERE autorizo = 'Iris';                       -- 4 filas
SELECT id FROM llaves WHERE autorizo <> 'Iris' AND autorizo <> '';   -- 3 filas
SELECT id FROM llaves WHERE autorizo IS NULL OR autorizo = '';       -- 5 filas

SELECT nombre FROM responsables
WHERE nombre NOT IN (SELECT autorizo FROM llaves WHERE autorizo IS NOT NULL);   -- Saúl
```

4 + 3 + 5 = 12. El total es el mismo que antes: **la cuenta de control ve las filas perdidas y las repetidas, no las mal clasificadas**. Para encontrar esas hay que mirar qué valores distintos hay en la columna.

De Saúl se puede decir que no figura en las 7 llaves donde se anotó quién autorizó. En las otras 5 no se sabe.

**Qué haría con las 5.** Buscar a quién le consta cada una y, mientras tanto, dejarlas como dudosas en el informe, con su número. Si el taller decide que ninguna llave queda sin respaldo, alguien las autoriza hoy, con la fecha de hoy. Completarlas con «Iris» convierte una duda en un dato que parece cierto: nadie va a poder distinguir esas filas de las que Iris autorizó de verdad.

**Qué no se puede saber con esta base.** Quién autorizó esas 5, si lo que está anotado es cierto, o si el texto vacío viene del formulario. Lo último es una sospecha razonable, por lo que cuenta el caso, y se comprueba cargando una llave de prueba.

Si tu dictamen puso las filas 3 y 11 en un cuarto grupo, «anotado en blanco», también está bien: 4 + 3 + 3 + 2 = 12. Lo que no se sostiene es contarlas como «otra persona».
