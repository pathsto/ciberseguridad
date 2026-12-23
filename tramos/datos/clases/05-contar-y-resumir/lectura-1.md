# De filas sueltas a grupos

## Ocho visitas

Caso ficticio. Un taller restaura relojes de torre. Cada vez que alguien sube a una torre, anota la visita. Esta es la tabla `visitas` completa, tal como la muestra la consola de SQLite:

```text
┌────┬───────────────┬────────────┬─────────┬──────────┐
│ id │     torre     │   fecha    │ minutos │ relojero │
├────┼───────────────┼────────────┼─────────┼──────────┤
│ 1  │ Municipalidad │ 2026-08-03 │ 90      │ Elsa     │
│ 2  │ Estación      │ 2026-08-04 │ 40      │ Elsa     │
│ 3  │ Municipalidad │ 2026-08-10 │ 30      │ NULL     │
│ 4  │ Parroquia     │ 2026-08-11 │ 120     │ Bruno    │
│ 5  │ Municipalidad │ 2026-08-17 │ 60      │ Bruno    │
│ 6  │ Estación      │ 2026-08-18 │ 50      │ NULL     │
│ 7  │ Parroquia     │ 2026-08-19 │ 30      │ Elsa     │
│ 8  │ Mercado       │ 2026-08-20 │ 45      │ Elsa     │
└────┴───────────────┴────────────┴─────────┴──────────┘
```

Cada fila es **una visita**. `NULL` quiere decir que el dato falta: en las visitas 3 y 6 nadie anotó quién fue.

En una consulta, `SELECT` dice qué mostrar y `FROM`, de qué tabla. Si hay un `WHERE`, solo pasan las filas que cumplen esa condición. ¿Cuántas visitas hubo y cuántos minutos llevaron en total?

```sql
SELECT COUNT(*), SUM(minutos) FROM visitas;
```

```text
┌──────────┬──────────────┐
│ COUNT(*) │ SUM(minutos) │
├──────────┼──────────────┤
│ 8        │ 465          │
└──────────┴──────────────┘
```

Entraron ocho filas y salió una. `COUNT` y `SUM` son **funciones de agregación** (*aggregate functions*): reciben muchas filas y devuelven un solo valor. Las otras más usadas son `MIN`, `MAX` y `AVG`, el promedio.

## Un resumen por torre

El encargado quiere lo mismo, pero por torre. A mano harías esto: separás las visitas en montones, uno por torre, y resumís cada montón. `GROUP BY` hace esos montones:

```sql
SELECT torre, COUNT(*) AS visitas, SUM(minutos) AS minutos
FROM visitas
GROUP BY torre;
```

```text
┌───────────────┬─────────┬─────────┐
│     torre     │ visitas │ minutos │
├───────────────┼─────────┼─────────┤
│ Estación      │ 2       │ 90      │
│ Mercado       │ 1       │ 45      │
│ Municipalidad │ 3       │ 180     │
│ Parroquia     │ 2       │ 150     │
└───────────────┴─────────┴─────────┘
```

`AS` le pone nombre a una columna del resultado. Lo importante cambió en silencio: **cada fila de este resultado ya no es una visita, es una torre**.

**La cuenta de control.** Cada visita cayó en un solo montón. Entonces las cuentas de los montones tienen que sumar el total: 2 + 1 + 3 + 2 = 8 visitas y 90 + 45 + 180 + 150 = 465 minutos. Si no suman, falta algo o algo se contó dos veces.

**Lo que no aparece.** El taller también atiende la torre del Faro, sin visitas en agosto. No sale con un 0: no sale. Los montones se arman con las filas que hay, y del Faro no hay ninguna.

## La columna que no se agrupó

Alguien agrega al resumen quién fue:

```sql
SELECT torre, relojero, COUNT(*) AS visitas
FROM visitas
GROUP BY torre;
```

```text
┌───────────────┬──────────┬─────────┐
│     torre     │ relojero │ visitas │
├───────────────┼──────────┼─────────┤
│ Estación      │ Elsa     │ 2       │
│ Mercado       │ Elsa     │ 1       │
│ Municipalidad │ Elsa     │ 3       │
│ Parroquia     │ Bruno    │ 2       │
└───────────────┴──────────┴─────────┘
```

Parece decir que Elsa hizo las tres visitas a la Municipalidad. Mirá la tabla: hizo una. Otra es de Bruno y en la tercera falta el nombre.

En el montón hay tres valores de `relojero` y en el resultado entra uno. SQLite toma el de alguna de esas filas y no avisa. **La mayoría de los otros motores rechaza esta consulta con un error.** SQLite la acepta: si trabajás con él, el control lo tenés que hacer vos.

La regla sirve en cualquier motor: cada columna del `SELECT` está en el `GROUP BY` o adentro de una función de agregación.

## Agrupar por algo que se calcula

También se puede agrupar por una parte de un dato. En SQLite, `strftime` arma un texto a partir de una fecha: `%Y` es el año, `%m` el mes, `%d` el día y `%H` la hora.

```sql
strftime('%Y-%m-%d %H', '2026-09-14 09:03:12')   -- da 2026-09-14 09
```

Dos momentos caen en el mismo montón si ese texto es igual. Lo que dejás afuera del texto deja de separar.

```sql
SELECT strftime('%Y-%m', fecha) AS mes, torre, COUNT(*) AS visitas
FROM visitas
GROUP BY mes, torre;
```

```text
┌─────────┬───────────────┬─────────┐
│   mes   │     torre     │ visitas │
├─────────┼───────────────┼─────────┤
│ 2026-08 │ Estación      │ 2       │
│ 2026-08 │ Mercado       │ 1       │
│ 2026-08 │ Municipalidad │ 3       │
│ 2026-08 │ Parroquia     │ 2       │
└─────────┴───────────────┴─────────┘
```

Con dos columnas en `GROUP BY` hay un montón por cada combinación: acá, una torre en un mes. Salen cuatro filas, porque todas las visitas son de agosto.

> **Fuente:** el orden de la explicación y la advertencia sobre la columna sin agrupar siguen a «Aggregation», de [Databases and SQL](https://swcarpentry.github.io/sql-novice-survey/06-agg.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: explicación en español, caso, datos y consultas propios. Que otros motores suelen rechazarla, de §6 de [Quirks, Caveats, and Gotchas In SQLite](https://www.sqlite.org/quirks.html). `strftime`, de [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html). Las dos son del proyecto SQLite, de dominio público. Las salidas son de una corrida propia con SQLite 3.51.0; en otras versiones, el dibujo de los bordes puede cambiar.
