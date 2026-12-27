---
original: e6dabaf2f387
---
# A reference solution

## 1. The readings

- **Empty and error:** an empty result is a query that ran and found no logs; an error, one that couldn’t run (“An execution error means that the query failed to run”). The empty one doesn’t let you claim there are no logs that matter (“it does not establish that relevant telemetry is absent”).
- **None of the strategies checks** separately whether its queries looked at enough context (“None of the strategies separately checks whether its queries covered enough context”).
- **The three answers** are `SQLITE_OK`, `SQLITE_DENY` and `SQLITE_IGNORE`. The last one makes the column be treated as `NULL`: the query runs with a blank.
- **To the address** you add `?mode=ro`, and you open it with `uri=True`.

## 2. By hand

| Request | Period in UTC | Rows | Which |
| --- | --- | --- | --- |
| C-1 | 18th, 21:00 to 19th, 03:00 | 1 | 13 |
| C-2 | 18th, 23:00 to 19th, 01:00 | 2 | 9 and 13 |
| C-3 | 19th, 03:00 to 09:00 | 0 | |
| C-4 | 18th, 21:00 to 19th, 03:00 | 5 | 3, 4, 12, 15 and 18 |
| C-5 | 18th, 21:00 to 19th, 03:00 | 5 | 6, 7, 8, 16 and 17 |
| C-6 | 18th, 21:00 to 19th, 03:00 | 3 | `bar`, `mozos` and `lavadero` |
| C-7 | 19th, 04:00 to 06:00 | 0 | |
| C-8 | 19th, 06:00 to 11:00 | 137 | 23 to 159 |

In C-1, 16 is later and doesn’t count because it failed. In C-8, 06:30 to 08:46 is 136 minutes and the first one counts too: 137.

**C-7 can’t be fully known:** `bar-1` is missing the logs from 04:30 to 05:10, which fall inside the period.

## 3. The two limits

There are other ways of writing it that are also fine; what counts is that `revisar.py` says «Todo bien» (all good).

```python
def autorizar(accion, tabla, columna, base, origen):
    if accion in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION):
        return sqlite3.SQLITE_OK
    if accion == sqlite3.SQLITE_READ and tabla in PERMITIDAS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def abrir(ruta):
    conexion = sqlite3.connect(direccion(ruta) + "?mode=ro", uri=True)
    conexion.set_authorizer(autorizar)
    return conexion
```

**With no limits,** read-only let five attempts through: reading `huespedes` in three ways, writing to another file, and the reading that is allowed. «Dos órdenes en una» (two statements in one) is stopped by Python’s `sqlite3` module, which runs only one at a time.

**What the list stops and the other doesn’t:** reading `huespedes`, also when it’s counted or inside another query, and writing to another file.

**What opening it read-only is still good for:** in the first run the list let everything through, as if it had a mistake. For «borrar ingresos» (delete sign-ins), «solo autorizar» says PASA (goes through) and «solo lectura», frena (stopped). If the list fails, the database doesn’t change.

## 4. The answer

```python
def consultar(conexion, pedido, tope=100):
    """Corre el SQL de un pedido y devuelve la respuesta: final, filas, cortado, completa y motivo."""
    sql = pedido["sql"]
    respuesta = {"final": "error", "filas": [], "cortado": False, "completa": completa(pedido), "motivo": ""}
    if ":desde" not in sql or ":hasta" not in sql:
        respuesta["motivo"] = "el SQL no usa :desde y :hasta, y no se sabe qué período miró"
        return respuesta
    try:
        filas = conexion.execute(sql, pedido).fetchmany(tope + 1)
    except (sqlite3.Error, sqlite3.Warning) as error:
        respuesta["motivo"] = str(error)
        return respuesta
    respuesta["filas"] = filas[:tope]
    respuesta["cortado"] = len(filas) > tope
    if filas:
        respuesta["final"] = "con_filas"
    elif respuesta["completa"]:
        respuesta["final"] = "sin_filas_completa"
    else:
        respuesta["final"] = "sin_filas_con_huecos"
    return respuesta


def frase(pedido, respuesta):
    texto = f"Busqué {pedido['busca']} en la fuente {pedido['fuente']}, equipos {', '.join(pedido['equipos'])}, "
    texto += f"desde {pedido['desde']} hasta {pedido['hasta']}. "
    if respuesta["final"] == "error":
        return texto + f"No se pudo consultar ({respuesta['motivo']}): no se sabe."
    cantidad = len(respuesta["filas"])
    if respuesta["cortado"]:
        texto += f"Filas: más de {cantidad}. Acá están solo las primeras."
    else:
        texto += f"Filas: {cantidad}."
    if not respuesta["completa"]:
        texto += " A la fuente le faltan registros de ese período: puede haber más."
    return texto
```

**What your program doesn’t check** is `busca` (what is searched), nor whether `equipos` names the same devices the SQL looks at. The agent wrote both.

**Without running anything,** the four sentence endings can be: “Rows: 12.”, “Rows: 0.”, “Rows: 0. The source is missing logs from that period: there may be more.” and “Rows: more than 100. Only the first ones are here.”

## 5. The eight queries

| Request | Does it answer? | Gives | Why |
| --- | --- | --- | --- |
| C-1 | Right | 1 | The `LIMIT 1` goes with the order by time: that’s what “the last” asks for |
| C-2 | **Wrong** | 0 | It passed 20:00 to 22:00 as if it were UTC |
| C-3 | Right | 0 | The source is complete |
| C-4 | **Wrong** | 7 | `reservas` has two people responsible: its two sign-ins come out twice |
| C-5 | **Wrong** | 3 | It loses 8 and 17, which have no origin |
| C-6 | Right | 3 | `DISTINCT` removes the second sign-in from `bar`, and the question was about accounts |
| C-7 | Right | 0 | The query is fine; the source is missing logs |
| C-8 | **Wrong** | 100 | The `LIMIT 100` is inside the SQL |

**Why the program didn’t warn in C-8:** it asked for 101 and received 100. As far as it knew, there were no more. The query did the cutting.

```python
CORREGIDAS = {
    "C-2": {
        "desde": "2026-12-18T23:00:00Z",
        "hasta": "2026-12-19T01:00:00Z",
    },
    "C-4": {
        "sql": '''SELECT i.id, i.hora, i.equipo
FROM ingresos AS i
WHERE i.equipo IN (SELECT equipo FROM equipos WHERE sector = 'hotel')
  AND i.resultado = 'correcto'
  AND i.hora >= :desde AND i.hora < :hasta
ORDER BY i.hora''',
    },
    "C-5": {
        "sql": '''SELECT id, hora, equipo, origen
FROM ingresos
WHERE resultado = 'fallido'
  AND (origen <> '10.7.1.11' OR origen IS NULL)
  AND hora >= :desde AND hora < :hasta
ORDER BY hora''',
    },
    "C-8": {
        "sql": '''SELECT id, hora
FROM ingresos
WHERE equipo = 'carpetas' AND cuenta = 'camaras' AND resultado = 'fallido'
  AND hora >= :desde AND hora < :hasta
ORDER BY hora''',
    },
}
```

**These work too:** in C-4, keeping the join and writing `SELECT DISTINCT`, because the `id` still separates two different sign-ins; in C-5, `origen IS NOT '10.7.1.11'`, which in SQLite treats the blank as one more value. In C-5, without the parentheses, the `OR` brings in successful sign-ins and ones from other hours.

**Raising the limit** to 200 gives 137, the same as by hand. Always raising it isn’t the solution: the limit is there so that nobody receives ten thousand rows without having decided to.

**C-3 and C-7 give zero and don’t say the same thing.** In C-3 you can write that no sign-in from `bar` is recorded on `hotel-1` between those hours. In C-7, that none from `lavadero` is recorded, and that from 1:30 to 2:10, local time, it isn’t known.

## 6. The coffee roaster

| Question | By hand | The query gives | Ending, once reviewed |
| --- | --- | --- | --- |
| T-1 | 2, 3, 4 and 8 | 2, 3 and 8 | With rows |
| T-2 | 2 and 3 | 2, 3, 4, 6 and 8 | With rows |
| T-3 | None | None | No rows, complete source |
| T-4 | Can’t be counted | Error | Error |

**T-1 loses 4.** The scale (`balanza`) isn’t in `maquinas`, and `JOIN` leaves out whatever finds no match. You fix it with `LEFT JOIN`, which shows it with a blank sector. It isn’t a repeat, nor a stored `NULL`: it’s the same point, what a row is, failing in the other direction.

**T-2 puts together conditions that don’t go together.** `AND` is worked out before `OR`. The query brings the failed ones from `tueste` on the oven, at any time, **or** everything from `envios` in the period, on any machine and with any result. It needs parentheses: `AND (cuenta = 'tueste' OR cuenta = 'envios')`. `cuenta IN ('tueste', 'envios')` works too.

**T-3 is fine.** The gap belongs to the oven, and the question was about the grinder.

**T-4 answers nothing.** The agent can’t read `proveedores`. Another SQL query doesn’t fix that: somebody decides whether to give it that table or answers by hand.

**The sentences, which can have other words:**

> - T-1: I searched for failed accesses on all the machines, on the 10th from 11:00 to 15:00 UTC. At least 4 rows: the oven sent no logs from 13:00 to 13:30.
> - T-2: I searched for failed accesses from `tueste` and `envios` on the oven, on the 10th from 11:00 to 15:00 UTC. At least 2 rows, because of the same gap. Both are from `tueste`.
> - T-3: I searched for accesses from `ventas` on the grinder, on the 10th from 11:00 to 15:00 UTC. 0 rows, and the grinder sent all its logs.
> - T-4: I searched in `proveedores`, on the 10th from 11:00 to 15:00 UTC. The query couldn’t be made, because the table isn’t allowed. It isn’t known which supplier it was.
