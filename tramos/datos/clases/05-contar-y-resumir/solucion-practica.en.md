---
original: ef92bbb3218e
---
# A reference solution

The outputs are from a run of our own, with SQLite 3.51.0 on macOS. In other versions the way the borders are drawn may change, not the numbers. There’s more than one valid query for each request: if `comprobar` said `bien`, yours works even if it doesn’t look like this one.

## 1. Read and prepare

- `count(reading)` and `count(*)` give the same result if none of the chosen rows has `NULL` in `reading`. The text makes that clear right away, with the `person` column.
- `lake` is the value from one of the seven rows. Nobody said how to summarize that column, so the database chose one.
- `GROUP BY person`: one row per person, and the name is now the same throughout the group.

## 2. By hand and with GROUP BY

```sql
SELECT cuenta, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY cuenta
ORDER BY fallos DESC;
```

```text
┌──────────┬────────┐
│  cuenta  │ fallos │
├──────────┼────────┤
│ tobias   │ 5      │
│ deposito │ 4      │
│ admin    │ 3      │
│ irene    │ 2      │
└──────────┴────────┘
```

```sql
SELECT strftime('%Y-%m-%d %H', momento) AS hora, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY hora
ORDER BY hora;
```

```text
┌───────────────┬────────┐
│     hora      │ fallos │
├───────────────┼────────┤
│ 2026-09-14 08 │ 2      │
│ 2026-09-14 09 │ 5      │
│ 2026-09-14 21 │ 3      │
│ 2026-09-15 09 │ 4      │
└───────────────┴────────┘
```

**Control total:** 5 + 4 + 3 + 2 = 14 and 2 + 5 + 3 + 4 = 14. Those are the 14 failures among the 24 rows.

**The missing one is `nadia`.** That account made five attempts and failed none. `WHERE` discarded its rows before grouping, so there was nothing left to make its group from.

**With only `%H`** you get three rows, not four: 08 with 2, 09 with 9 and 21 with 3. They add up to 14 and match the total. But the 9 puts together Monday’s 5 and Tuesday’s 4. It can be useful for asking at what time of day there are most failures; it doesn’t say when it happened. The sum proves that no row was lost or repeated. It doesn’t prove that the groups are the ones you needed.

**The ungrouped column.** In one run, `irene` came out with `pc-taller` and 5 attempts, and two of those five, 9 and 10, are from `tablet`. `deposito` came out with `tablet` and 5, and in two of them the device wasn’t recognized. Either of those works as evidence. `nadia` doesn’t: all five attempts are from the same device. Most other engines reject the query with an error.

## 3. Three or more, and what COUNT counts

```sql
SELECT cuenta, strftime('%Y-%m-%d %H', momento) AS hora, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY cuenta, hora
HAVING COUNT(*) >= 3
ORDER BY hora;
```

```text
┌────────┬───────────────┬────────┐
│ cuenta │     hora      │ fallos │
├────────┼───────────────┼────────┤
│ tobias │ 2026-09-14 09 │ 3      │
│ admin  │ 2026-09-14 21 │ 3      │
└────────┴───────────────┴────────┘
```

**Control total:** this adds up to 6. Without the `HAVING` line you get eight groups that add up to 14: the other six have one or two failures each and make up the missing 8. If you got `deposito` with 3, you grouped only by `%H`: you put one from Monday together with two from Tuesday.

**The two rules.** “Four or more in total” shows `tobias`, with 5, and `deposito`, with 4. It doesn’t show `admin`, which had three failures in six seconds. Yours shows `admin` and not `deposito`, which never went over two in an hour. One asks who accumulates failures and the other, where there was a burst. Neither is the right one in general: you have to say which one you’re answering.

```sql
SELECT cuenta, COUNT(*) AS intentos, COUNT(equipo) AS con_equipo,
       COUNT(DISTINCT equipo) AS equipos
FROM intentos
GROUP BY cuenta
ORDER BY cuenta;
```

```text
┌──────────┬──────────┬────────────┬─────────┐
│  cuenta  │ intentos │ con_equipo │ equipos │
├──────────┼──────────┼────────────┼─────────┤
│ admin    │ 3        │ 0          │ 0       │
│ deposito │ 5        │ 3          │ 1       │
│ irene    │ 5        │ 5          │ 2       │
│ nadia    │ 5        │ 5          │ 1       │
│ tobias   │ 6        │ 6          │ 2       │
└──────────┴──────────┴────────────┴─────────┘
```

**Control total:** 3 + 5 + 5 + 5 + 6 = 24 attempts and 19 with a device. The 5 of difference are the ones that have `NULL`.

**Counting the failures with `COUNT(equipo)`** reports 9 instead of 14. `admin` is left at 0 and `deposito`, at 2. What gets erased is precisely the attempts from devices the system didn’t recognize, which are the ones most worth looking at.

**The `admin` failures.** The log shows that someone or something typed `admin` three times in six seconds, from an unrecognized device, and that all three failed. It doesn’t show who it was, whether it was a person or a program, or whether it was the same device all three times. Nor whether the account exists: `cuenta` keeps what was typed. That it isn’t in `permisos` is a clue, not proof.

## 4. Fourteen failures that turn into twenty

| Account | Failures | Areas | Rows after joining | Change |
| --- | --- | --- | --- | --- |
| `tobias` | 5 | 2 | 10 | +5 |
| `deposito` | 4 | 1 | 4 | 0 |
| `admin` | 3 | 0 | 0 | −3 |
| `irene` | 2 | 3 | 6 | +4 |
| **Total** | **14** | | **20** | **+6** |

```text
┌───────────┬────────┐
│   area    │ fallos │
├───────────┼────────┤
│ clientes  │ 2      │
│ planos    │ 7      │
│ repuestos │ 11     │
└───────────┴────────┘
```

They add up to 20. The `tobias` and `irene` ones are repeated once per area, and the `admin` ones disappear. Looking only at the +6 hides the fact that three are missing.

**The numbers by area aren’t wrong.** The 11 means “failures of accounts that can open `repuestos`”: 5 from `tobias`, 2 from `irene` and 4 from `deposito`. It doesn’t mean that anyone tried to open that area: `intentos` doesn’t keep what the person was going in for. What you can’t do is add up the three, because the same failure is in more than one.

**With `LEFT JOIN`** you get 23: the 20 and the 3 from `admin`, with `NULL` in `area`. None is lost and they’re still repeated.

```sql
SELECT intentos.cuenta, COUNT(DISTINCT intentos.id) AS fallos,
       COUNT(DISTINCT permisos.area) AS areas
FROM intentos
LEFT JOIN permisos ON permisos.cuenta = intentos.cuenta
WHERE intentos.resultado = 'falla'
GROUP BY intentos.cuenta
ORDER BY fallos DESC;
```

```text
┌──────────┬────────┬───────┐
│  cuenta  │ fallos │ areas │
├──────────┼────────┼───────┤
│ tobias   │ 5      │ 2     │
│ deposito │ 4      │ 1     │
│ admin    │ 3      │ 0     │
│ irene    │ 2      │ 3     │
└──────────┴────────┴───────┘
```

**Control total:** 5 + 4 + 3 + 2 = 14. With `JOIN` instead of `LEFT JOIN`, `admin` doesn’t come out. With `COUNT(*)` instead of `COUNT(DISTINCT intentos.id)`, `tobias` gives 10.

## 5. The storeroom door

**What holds up.** There were 15 rejections in 9 rows. The 15 comes from `SUM(veces)`, because one row isn’t one rejection: it’s a run of them. Counting rows would give 9.

```sql
SELECT tarjeta, SUM(veces) AS veces_rechazada
FROM rechazos
GROUP BY tarjeta
ORDER BY veces_rechazada DESC;
```

```text
┌──────────┬─────────────────┐
│ tarjeta  │ veces_rechazada │
├──────────┼─────────────────┤
│ lucio    │ 6               │
│ suplente │ 3               │
│ ramon    │ 3               │
│ marta    │ 3               │
└──────────┴─────────────────┘
```

The last three are tied: in your console they may come out in another order.

**What doesn’t hold up.** “Nothing was lost or repeated.” Both things happened and they cancelled out. `marta` works two shifts: that card’s 2 rows, with 3 rejections, appear twice. `suplente` (substitute) isn’t in `turnos`: its 2 rows, with another 3 rejections, disappear. That’s why there are still 9 rows and 15 rejections. **The test:** after joining, `COUNT(DISTINCT rechazos.id)` gives 7, not 9.

The split into 9 and 6 doesn’t hold up either. The 3 from `marta` are in both numbers and the ones from `suplente` are in neither. Besides, `turnos` says which shift each person works, not when each rejection happened. That’s in `desde`, and all nine rows start between 07:10 and 09:50. The `ramon` rejections, counted as “afternoon”, started at 09:15 and 09:30.

**About the reader.** All of that day’s rows are from the morning, but that doesn’t prove that the reader is failing. A rejection can be the door working properly: a card outside its shift, expired or without permission. And it’s only one day.

**What to ask for before touching it.** The reason for each rejection, if the system keeps it. If not, the hours of each shift, whose card `suplente` is and how many correct openings there were in the same period. With one of those you can already move forward. A verdict that asks for some other information is good too if it explains which decision it would change.
