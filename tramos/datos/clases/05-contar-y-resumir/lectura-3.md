# El total que creció

## Una fila cambió de significado

El taller anota también cada pieza que cambia, en la tabla `repuestos`. Cada fila es **una pieza**, y `visita` dice en cuál se cambió:

```text
┌────────┬───────────┐
│ visita │   pieza   │
├────────┼───────────┤
│ 1      │ cable     │
│ 1      │ buje      │
│ 1      │ pasador   │
│ 4      │ engranaje │
│ 4      │ cable     │
│ 5      │ buje      │
│ 8      │ aguja     │
└────────┴───────────┘
```

Alguien quiere ver los minutos junto con las piezas y une las dos tablas. `JOIN` arma una fila por cada par que cumple la condición de `ON`:

```sql
SELECT visitas.id, torre, minutos, pieza
FROM visitas
JOIN repuestos ON repuestos.visita = visitas.id;
```

```text
┌────┬───────────────┬─────────┬───────────┐
│ id │     torre     │ minutos │   pieza   │
├────┼───────────────┼─────────┼───────────┤
│ 1  │ Municipalidad │ 90      │ cable     │
│ 1  │ Municipalidad │ 90      │ buje      │
│ 1  │ Municipalidad │ 90      │ pasador   │
│ 4  │ Parroquia     │ 120     │ engranaje │
│ 4  │ Parroquia     │ 120     │ cable     │
│ 5  │ Municipalidad │ 60      │ buje      │
│ 8  │ Mercado       │ 45      │ aguja     │
└────┴───────────────┴─────────┴───────────┘
```

La unión está bien hecha. Pero ahora cada fila es **una pieza cambiada en una visita**. Los 90 minutos de la visita 1 figuran tres veces y nadie trabajó 270.

Si sobre esto se piden `COUNT(*)` y `SUM(minutos)`, salen 7 filas y 615 minutos. El total del taller era 465. Pasaron dos cosas a la vez:

- **Se repitieron** las visitas con más de una pieza: la 1 cuenta tres veces y la 4, dos. Son 180 + 120 = 300 minutos de más.
- **Se perdieron** las visitas sin piezas, 2, 3, 6 y 7: 40 + 30 + 50 + 30 = 150 minutos de menos.

465 + 300 − 150 = 615. Lo que sobra y lo que falta se mezclan en un solo número. Acá el total creció; con otros datos podría achicarse o **dar igual**. Por eso, que un total coincida no prueba que la unión no haya tocado nada.

## Qué contar después de unir

`LEFT JOIN` conserva todas las filas de la primera tabla. A la que no encuentra pareja le pone `NULL` en las columnas de la segunda. Con eso ya no se pierde ninguna visita, pero se siguen repitiendo:

```sql
SELECT torre, COUNT(*) AS filas,
       COUNT(DISTINCT visitas.id) AS visitas,
       COUNT(repuestos.pieza) AS piezas
FROM visitas
LEFT JOIN repuestos ON repuestos.visita = visitas.id
GROUP BY torre;
```

```text
┌───────────────┬───────┬─────────┬────────┐
│     torre     │ filas │ visitas │ piezas │
├───────────────┼───────┼─────────┼────────┤
│ Estación      │ 2     │ 2       │ 0      │
│ Mercado       │ 1     │ 1       │ 1      │
│ Municipalidad │ 5     │ 3       │ 4      │
│ Parroquia     │ 3     │ 2       │ 2      │
└───────────────┴───────┴─────────┴────────┘
```

- `COUNT(DISTINCT visitas.id)` cuenta cada visita una vez, porque el `id` no se repite en `visitas`. Suma 8: coincide con el origen.
- `COUNT(repuestos.pieza)` saltea los `NULL` que puso `LEFT JOIN`. Suma 7: también coincide.
- `COUNT(*)` suma 11. No es ni la cantidad de visitas ni la de piezas.

**Para sumar no hay un atajo igual.** `SUM(DISTINCT minutos)` descarta minutos repetidos, no visitas repetidas. Las visitas 3 y 7 duraron 30 minutos cada una, y ese 30 se sumaría una sola vez. Lo seguro es sumar los minutos sobre `visitas`, antes de unir, y contar las piezas en otra consulta.

## Decidí sin ayuda

El encargado pide, por torre, los minutos trabajados y las piezas cambiadas. Antes del chequeo, escribí:

1. qué representa una fila en cada tabla;
2. si lo resolvés con una consulta o con dos;
3. contra qué dos totales vas a comprobar el resultado.

## Para llevarte

- Antes de contar o sumar, completá esta frase: «acá, una fila es…». Una unión y un `GROUP BY` la cambian.
- `WHERE` descarta filas; `HAVING` descarta grupos.
- `COUNT(*)` cuenta filas y `COUNT(columna)`, filas donde ese dato no falta.
- Compará cada resumen con el total de origen. Si no coincide, algo pasó. Si coincide, todavía puede haber una pérdida y una repetición que se compensan: contá también cuántos `id` distintos quedaron.

> **Fuente:** que `JOIN` deja las combinaciones que cumplen `ON` y que `LEFT JOIN` agrega con `NULL` las filas sin pareja, de §2.1 de [SELECT](https://www.sqlite.org/lang_select.html). Que `DISTINCT` descarta los valores repetidos antes de que la función los reciba, de [Built-in Aggregate Functions](https://www.sqlite.org/lang_aggfunc.html). Las dos son del proyecto SQLite, de dominio público. El caso, las consultas y las cuentas son propios. Las salidas son de una corrida con SQLite 3.51.0.
