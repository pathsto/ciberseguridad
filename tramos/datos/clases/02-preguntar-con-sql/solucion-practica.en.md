---
original: a649e8de08cc
---
# A reference solution

The outputs are from a run of our own with SQLite 3.51.0 on macOS. The alignment may vary with the version; the rows don’t.

## 1. Follow the “Filtering” examples

- Visits to `DR-1`: 619, 622 and 844.
- Salinity by `lake` or by `roe`, without parentheses: seven rows. With parentheses: six. The one that separates them is `roe`’s on visit 844, which is a radiation reading (`rad`). Without parentheses, any reading by `roe` gets in.
- “Fix This Query”: with `(lat > -48) OR (lat < 48)` all three sites get through. With `AND` only `DR-3` is left, at −47.15. **There’s no latitude that the condition with OR leaves out**: every number is greater than −48 or less than 48. A condition that’s always met filters nothing.

## 2 and 3. The six queries

| Query | Rows | Where people tend to go wrong |
| --- | --- | --- |
| A | 2, 4, 7, 9 | 6 and 10 are exposed, but have criticality 1 |
| B | 7, 8, 9, 10, 11 | “Workshop and summit” is `OR` |
| C | 1, 5, 11 | `NOT` negates only `expuesto = 'si'`; the date still has to be met |
| D | 4, 5, 7, 9, 11 | Both have to be met: not at the base and not criticality 1 |
| E | 4, 2, 7, 9, 10, 6, in that order | Criticality goes down and the date goes up |
| F | 5, 1, 4, in that order | 1, 2, 4, 5 and 6 get through the filter, and then it’s cut |

```text
sqlite> SELECT id, nombre, criticidad, actualizado FROM equipos WHERE expuesto = 'si' ORDER BY criticidad DESC, actualizado;
id  nombre    criticidad  actualizado
--  --------  ----------  -----------
4   boletera  3           2025-12-03
2   consola   3           2026-01-15
7   camaras   2           2025-09-30
9   mirador   2           2026-02-02
10  meteo     1           2025-12-19
6   pantalla  1           2026-02-21
```

In F, `AND` is grouped first: it’s all the ones at the middle station, and the ones at the base only if they have criticality 3. If you got 1, 4 and 2, you read `(middle or base) and criticality 3`.

```text
sqlite> SELECT id, nombre, actualizado FROM equipos WHERE lugar = 'media' OR lugar = 'base' AND criticidad = 3 ORDER BY actualizado LIMIT 3;
id  nombre    actualizado
--  --------  -----------
5   molinete  2025-10-08
1   motor     2025-11-20
4   boletera  2025-12-03
```

**C with parentheses.** `NOT (expuesto = 'si' AND actualizado < '2026-01-01')` leaves out only the ones that are exposed and also overdue: 4, 7 and 10. The other nine come out. 2, 3, 6, 8, 9 and 12 are added to the three that were already there.

## 4. The list with extra rows

```text
sqlite> SELECT id, nombre, expuesto, criticidad FROM equipos
   ...> WHERE expuesto = 'si' AND criticidad = 1 OR criticidad = 2;
id  nombre     expuesto  criticidad
--  ---------  --------  ----------
3   altavoces  no        2
5   molinete   no        2
6   pantalla   si        1
7   camaras    si        2
9   mirador    si        2
10  meteo      si        1
```

3 and 5 shouldn’t be there: they aren’t exposed. SQLite read `(expuesto = 'si' AND criticidad = 1) OR criticidad = 2`.

Changing the order doesn’t fix it: `criticidad = 1 OR criticidad = 2 AND expuesto = 'si'` returns 6, 7, 8, 9, 10 and 12. That’s also six, and now the extra ones are 8 and 12, the ones with criticality 1 that aren’t exposed. The number of rows says nothing about which ones they are.

```text
sqlite> SELECT id, nombre, expuesto, criticidad FROM equipos
   ...> WHERE expuesto = 'si' AND (criticidad = 1 OR criticidad = 2);
id  nombre    expuesto  criticidad
--  --------  --------  ----------
6   pantalla  si        1
7   camaras   si        2
9   mirador   si        2
10  meteo     si        1
```

`criticidad <= 2` is also valid, because the scale goes from 1 to 3, and so are `criticidad IN (1, 2)` or repeating `expuesto = 'si'` on each side of the `OR`.

**What would have happened.** Irene would have had two devices reviewed as exposed that aren’t. This query didn’t leave any out, so the cost is time and a wrong idea of what can be seen from the internet. In another request, for example giving access to whoever is on the list, an extra row is more serious.

**For it not to show**, both rows would have to be missing, 3 and 5: with only one gone, the other still gives the mistake away. Without devices that have criticality 2 and aren’t exposed, both queries would give the same result.

## 5. Any three devices

```text
sqlite> SELECT nombre FROM equipos LIMIT 3;
nombre
---------
motor
consola
altavoces
sqlite> CREATE INDEX por_nombre ON equipos (nombre);
sqlite> SELECT nombre FROM equipos LIMIT 3;
nombre
----------
altavoces
boletera
calefactor
```

The whole table, sorted by `id`, gives the same twelve rows before and after. What changed is where SQLite read from: the new index already has all the names, and going through it was enough. Both answers are correct, because the query asks for three names and doesn’t say which.

If the same three came out in your version, that isn’t a promise either: the order is still undefined.

**The three most critical.** There are four with criticality 3: 1, 2, 4 and 11. One possible rule is “first the one that has gone longest without an update”:

```text
sqlite> SELECT id, nombre, actualizado FROM equipos ORDER BY criticidad DESC, actualizado, id LIMIT 3;
id  nombre    actualizado
--  --------  -----------
1   motor     2025-11-20
4   boletera  2025-12-03
11  respaldo  2025-12-28
```

`consola` is left out, and it’s exposed as well. Another rule, such as “the exposed ones first”, is also valid if you wrote it down and said who it leaves out. So is telling Irene that there are four. With and without the index, a query with a rule that leaves no ties gives the same result.

## 6. Four new requests

With the twelve devices: **1)** 7, 9 and 10. **2)** 2, 4, 5, 6, 7, 8, 9, 10 and 11. **3)** 7, 4 and 10, in that order. **4)** 1, 2, 4, 7 and 11.

```sql
-- 1
SELECT id, nombre FROM equipos
WHERE (lugar = 'taller' OR lugar = 'cima') AND expuesto = 'si';

-- 2
SELECT id, nombre FROM equipos
WHERE NOT (lugar = 'base' AND expuesto = 'no');

-- 3
SELECT id, nombre FROM equipos
WHERE expuesto = 'si' ORDER BY actualizado, id LIMIT 3;

-- 4
SELECT id, nombre FROM equipos
WHERE (criticidad = 3 OR expuesto = 'si' AND actualizado < '2026-01-01')
  AND NOT lugar = 'cima';
```

They aren’t the only ones. In 2, for example, `lugar <> 'base' OR expuesto = 'si'` asks for the same thing. If the checker says it meets the request, it’s fine even if it doesn’t look like this one.

**The two that were right by chance.** In 3, without `, id`, the twelve devices come out right because no two share a date. In 4, without the parentheses that join the first two conditions, “nothing from the summit” applies only to the exposed, overdue ones. With the twelve devices it doesn’t show, because there’s none with criticality 3 at the summit. The checker answers that both are right (`bien`) with the twelve devices and wrong (`mal`) with the large table. In p3 the dates are right, but the order asked for in case of ties is missing; in p4 there are 8 extra rows, and it shows one:

```text
MAL  p3, bien con los doce equipos y mal con la tabla grande: las fechas están bien, pero falta el orden pedido para los empates
MAL  p4, bien con los doce equipos y mal con la tabla grande: filas de más: 8. Por ejemplo, id 4, lugar cima, expuesto si, actualizado 2026-03-10, criticidad 3
```

The day a device with criticality 3 is installed at the summit, that query will show something Irene asked not to see.

**What’s still unproven.** That the query meets the request doesn’t say the table is up to date. If someone exposed the printer yesterday and didn’t write it down, no query will show it.
