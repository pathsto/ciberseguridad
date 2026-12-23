# Qué filas entran en la cuenta

## Antes o después de agrupar

Seguimos con las ocho visitas del taller. Dos pedidos se parecen:

- **A.** Las torres que sumaron más de 100 minutos.
- **B.** Por torre, las visitas de más de 100 minutos.

En B la condición habla de **una visita**. Se puede decidir mirando una fila, antes de agrupar. Va en `WHERE`:

```sql
SELECT torre, COUNT(*) AS visitas, SUM(minutos) AS minutos
FROM visitas
WHERE minutos > 100
GROUP BY torre;
```

```text
┌───────────┬─────────┬─────────┐
│   torre   │ visitas │ minutos │
├───────────┼─────────┼─────────┤
│ Parroquia │ 1       │ 120     │
└───────────┴─────────┴─────────┘
```

En A la condición habla de **una torre**. Ninguna visita sola alcanza para saberlo: hay que agrupar y sumar primero. Va en `HAVING`, que descarta grupos ya armados:

```sql
SELECT torre, COUNT(*) AS visitas, SUM(minutos) AS minutos
FROM visitas
GROUP BY torre
HAVING SUM(minutos) > 100;
```

```text
┌───────────────┬─────────┬─────────┐
│     torre     │ visitas │ minutos │
├───────────────┼─────────┼─────────┤
│ Municipalidad │ 3       │ 180     │
│ Parroquia     │ 2       │ 150     │
└───────────────┴─────────┴─────────┘
```

La Municipalidad no tiene ninguna visita de más de 100 minutos y sumó 180. Con `WHERE` se perdía.

El orden es siempre este: `WHERE` elige filas, `GROUP BY` las junta, las funciones resumen y `HAVING` elige grupos.

**La cuenta de control cambia.** Con `HAVING`, 180 + 150 = 330 y no 465. No es un error: faltan los 135 minutos de los dos grupos descartados, Estación y Mercado. Para controlar un resumen con `HAVING`, corré antes la misma consulta sin esa línea, comprobá que sume el total y recién después descartá.

## Tres maneras de contar

```sql
SELECT COUNT(*), COUNT(relojero), COUNT(DISTINCT relojero)
FROM visitas;
```

```text
┌──────────┬─────────────────┬──────────────────────────┐
│ COUNT(*) │ COUNT(relojero) │ COUNT(DISTINCT relojero) │
├──────────┼─────────────────┼──────────────────────────┤
│ 8        │ 6               │ 2                        │
└──────────┴─────────────────┴──────────────────────────┘
```

Los tres números son correctos. Contestan preguntas distintas:

| Consulta | Qué cuenta | Acá |
| --- | --- | --- |
| `COUNT(*)` | Filas | 8 visitas |
| `COUNT(relojero)` | Filas donde `relojero` no es `NULL` | 6 visitas con nombre |
| `COUNT(DISTINCT relojero)` | Valores distintos, sin `NULL` | 2 personas con nombre |

La diferencia entre las dos primeras, 8 − 6 = 2, es un dato útil: en cuántas filas falta ese dato. Si `COUNT(columna)` se usa creyendo que cuenta todo, esas filas desaparecen del informe sin aviso.

`SUM`, `AVG`, `MIN` y `MAX` también saltean los `NULL`.

## Para completar: el montón sin nombre

```sql
SELECT relojero, COUNT(*) AS filas, COUNT(relojero) AS con_nombre
FROM visitas
GROUP BY relojero;
```

```text
┌──────────┬───────┬────────────┐
│ relojero │ filas │ con_nombre │
├──────────┼───────┼────────────┤
│ NULL     │ 2     │ 0          │
│ Bruno    │ 2     │ 2          │
│ Elsa     │ 4     │ 4          │
└──────────┴───────┴────────────┘
```

1. Las filas sin nombre van juntas a un mismo montón. Así, 2 + 2 + 4 = 8: no se perdió ninguna.
2. Que estén juntas dice que a las dos les falta el dato. No dice que haya ido la misma persona.
3. En esa fila, `filas` da 2 y `con_nombre` da 0, porque… Completá la razón antes de pasar al chequeo.

> **Fuente:** la diferencia entre `WHERE` y `HAVING`, de §2.7, «Aggregate Functions», de la [documentación de PostgreSQL 17](https://www.postgresql.org/docs/17/tutorial-agg.html), del PostgreSQL Global Development Group, con [licencia PostgreSQL](https://www.postgresql.org/about/licence/). Qué cuentan `COUNT(*)`, `COUNT(X)` y `COUNT(DISTINCT X)`, de [Built-in Aggregate Functions](https://www.sqlite.org/lang_aggfunc.html), y que los `NULL` van a un mismo grupo, de §2.4 de [SELECT](https://www.sqlite.org/lang_select.html), del proyecto SQLite, de dominio público. Está explicado con palabras, caso y consultas propios. Las salidas son de una corrida con SQLite 3.51.0.
