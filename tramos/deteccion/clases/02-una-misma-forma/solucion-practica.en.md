---
original: 001a78b7cf5c
---
# Solution: three logs, one table

The output on this page is real. It was obtained on 23 December 2026 by running these programs with Python 3.14 and SQLite 3.53 on macOS, and the lab compares it again on Ubuntu 24.04 every time it changes. The data is always the same, so on your machine it has to match.

Your reader doesn’t have to be the same as this one. What matters is what ends up in the tables.

## 1. Four Elastic fields

| ECS field | What it holds | Our column | How they differ |
| --- | --- | --- | --- |
| `@timestamp` | When the event originated, usually according to the source | `hora` | If the source doesn’t bring the time, ECS usually puts the first time it was received |
| `event.ingested` | When it arrived at the central place where it is stored | `hora_llegada` | Ours comes written in the line by whoever receives it. ECS also has `event.created`, when the program that collects it first read it |
| `event.outcome` | Whether it was a success or a failure, according to whoever produced the event | `resultado` | ECS allows `success`, `failure` and `unknown` |
| `event.original` | The full text, not split up | `original` | They hold the same |

- Without the time of the event, ECS usually uses the arrival; our program rejects the line. ECS keeps the event in view, with a time that may be far from the real one. Ours doesn’t save doubtful times, but forces you to look at `rechazados`. Both choices are fine if they are written down.
- It isn’t filled in when a result makes no sense for the event, as in a metric. In our table, the signals.
- No. In ECS, `unknown` is for when **the source** doesn’t know how it turned out: for example, it recorded a request and not the response. Our `desconocido` says that **we** don’t know what the source meant.
- One possible sentence: `hora` says when it happened by the machine’s clock, and `hora_llegada`, from when it could be found in the shared folder.

## 2. Seven lines by hand

| Line | Destination | What had to be decided |
| --- | --- | --- |
| `ingresos.log:1` | Event | `hora` `2026-11-10T02:40:00Z`: the day changes. `objeto` is `respaldar --destino=/srv/copias`, with its `=`. `origen` as NULL |
| `ingresos.log:8` | Event | `resultado` is `desconocido`: the card doesn’t name `vencido` |
| `ingresos.log:10` | Rejected | It was cut inside the quotation marks |
| `ingresos.log:16` | Rejected | It was cut in the address: there is no `resultado` |
| `ingresos.log:20` | Event | `hora` `2026-11-10T12:07:19Z`, arrival `2026-11-10T13:10:00Z`. `repite` is `ingresos.log:14` |
| `catalogo.csv:4` | Rejected | A time with no zone, and the card says `null` |
| `agente.jsonl:4` | Event | `resultado` is `fallo`: `denegado` (denied) is on the card. `actor` is `asistente-catalogo` and `en_nombre_de`, `rocio.vera` |

In all of them `en_nombre_de` is left as NULL except in the agent’s. The account `mostrador` (front desk) in line 20 is shared: `actor` holds that name, and who used it can’t be known from that line.

## 3. The two readers that are already there

- `a_utc` first tries with the zone the line brings. If there is none, it looks at the card. If the card doesn’t say either, it rejects. A text that isn’t a time is rejected before looking at the card.
- `ficha["resultados"].get(resultado, "desconocido")`: if the word isn’t on the card, `get` returns the second one.
- A signal has no result, and asking for one would send every signal to `rechazados`.
- The values in the line except the first, which is the arrival. It’s used to find repeated lines even if they arrived at another time.

Cutting at the commas splits the title in two and leaves the quotation marks inside:

```text
['irene.paz', 'alta', '"Mapas', ' postales y otros papeles"', 'ok']
['irene.paz', 'alta', 'Mapas, postales y otros papeles', 'ok']
```

The load, with the text reader not yet complete:

```text
ingresos.log: falta completar su lector
catalogo.csv: eventos nuevos 8, rechazados nuevos 2
agente.jsonl: eventos nuevos 7, rechazados nuevos 1
```

```text
id | motivo
catalogo.csv:4 | hora sin zona, y la ficha no dice cuál es
catalogo.csv:7 | CSV mal formado: unexpected end of data
agente.jsonl:5 | JSON mal formado: Unterminated string starting at
```

`catalogo.csv:10` repeats line 8, with almost fifty minutes between one arrival and the other. `agente.jsonl:7` was saved as `desconocido`: `parcial` (partial) isn’t on the card.

`agente.jsonl:3` and `catalogo.csv:3` are two sources that saw the same change, and `repite` compares within a single one. With both you know that the agent says it did it **and** that the catalogue recorded it; and at whose request, which is only in one.

It **shows** what each source said. It **doesn’t show** that the sources tell the truth or that they recorded everything.

## 4. The text reader

```python
def leer_texto(linea, ficha):
    """<llegada>|<fecha> <hora> <equipo> <accion> [clave=valor ...]"""
    llegada, _, resto = linea.partition("|")
    try:
        palabras = shlex.split(resto)  # corta por espacios y respeta las comillas dobles
    except ValueError:
        raise NoSeEntiende("quedó una comilla sin cerrar")

    if len(palabras) < 4:
        raise NoSeEntiende("faltan la hora, el equipo o la acción")
    fecha, hora, equipo, accion = palabras[:4]
    campos = {}
    for palabra in palabras[4:]:
        clave, _, valor = palabra.partition("=")
        campos[clave] = valor
    if accion != "señal":
        exigir(campos, "usuario", "resultado")
    return evento(ficha, comparar=resto,
                  llegada=llegada, hora=f"{fecha} {hora}", equipo=equipo, accion=accion,
                  actor=campos.get("usuario"), objeto=campos.get("orden"),
                  resultado=campos.get("resultado"), origen=campos.get("desde"))
```

```text
ingresos.log: eventos nuevos 20, rechazados nuevos 2
catalogo.csv: eventos nuevos 8, rechazados nuevos 2
agente.jsonl: eventos nuevos 7, rechazados nuevos 1
```

20 events, 2 rejected lines and 4 events with `repite`: line 6 and the three in the 13:10 batch.

```text
id | hora | hora_llegada | fuente | equipo | actor | en_nombre_de | accion | objeto | resultado | origen | original | repite
ingresos.log:1 | 2026-11-10T02:40:00Z | 2026-11-10T11:00:02Z | ingresos | catalogo-1 | copias | NULL | sudo | respaldar --destino=/srv/copias | éxito | NULL | 2026-11-10T11:00:02Z|2026-11-09 23:40:00 catalogo-1 sudo usuario=copias orden="respaldar --destino=/srv/copias" resultado=aceptado | NULL
ingresos.log:20 | 2026-11-10T12:07:19Z | 2026-11-10T13:10:00Z | ingresos | mostrador-1 | mostrador | NULL | ingreso | NULL | fallo | NULL | 2026-11-10T13:10:00Z|2026-11-10 09:07:19 mostrador-1 ingreso usuario=mostrador resultado=rechazado | ingresos.log:14
ingresos.log:8 | 2026-11-10T11:18:31Z | 2026-11-10T11:18:33Z | ingresos | catalogo-1 | rocio.vera | NULL | ingreso | NULL | desconocido | 10.4.1.23 | 2026-11-10T11:18:33Z|2026-11-10 08:18:31 catalogo-1 ingreso usuario=rocio.vera desde=10.4.1.23 resultado=vencido | NULL
```

```text
id | motivo
ingresos.log:10 | quedó una comilla sin cerrar
ingresos.log:16 | falta resultado
```

```text
id | repite
ingresos.log:6 | ingresos.log:5
ingresos.log:19 | ingresos.log:13
ingresos.log:20 | ingresos.log:14
ingresos.log:21 | ingresos.log:15
```

- If you didn’t delete `eventos.db`, the old rows would stay as they were: their `id` already exists and the program doesn’t touch them. An old rejection would stay rejected even if the new reader understands the line.
- `ingreso usua` has four words and a fifth with no `=`. `partition` returns an empty value, and `exigir` says `usuario` is missing. With `clave, valor = palabra.split("=")` a `ValueError` would come out, and the program would stop. Cut in the time, or empty, there aren’t enough words.
- With `split("=")` line 1 would break too, because its command has another `=`.
- `desde` can’t be required: line 4 is a sign-in at the front desk itself and it’s complete.

If the checker found something wrong and the three counts add up, that’s to be expected: they look at different things.

## 5. Three counts, and what they don’t see

With `python3 cuentas.py 7` these ten events always come out. Without the number, they are different every time:

```text
1. Líneas = eventos + rechazados
   ingresos.log: líneas 22, eventos 20, rechazados 2: da
   catalogo.csv: líneas 10, eventos 8, rechazados 2: da
   agente.jsonl: líneas 8, eventos 7, rechazados 1: da
2. Correrlo otra vez no cambia nada
ingresos.log: eventos nuevos 0, rechazados nuevos 0
catalogo.csv: eventos nuevos 0, rechazados nuevos 0
agente.jsonl: eventos nuevos 0, rechazados nuevos 0
   igual que antes
3. Del evento a su línea
   ingresos.log:15: es la misma línea
   catalogo.csv:2: es la misma línea
   ingresos.log:20: es la misma línea
   agente.jsonl:4: es la misma línea
   agente.jsonl:3: es la misma línea
   ingresos.log:21: es la misma línea
   ingresos.log:12: es la misma línea
   ingresos.log:6: es la misma línea
   catalogo.csv:5: es la misma línea
   ingresos.log:13: es la misma línea
```

When you change `"desconocido"` to `"éxito"`, the three counts **still add up**: there are the same rows and the same originals. The checker, on the other hand, shows errors in the `resultado` column, because it compares with what each line should give.

What each one finds:

- The first, a line that didn’t go to any table: for example, a blank line the reader skipped. If the file has none, like the ones in this practice, that error doesn’t show.
- The second, an `id` that changes with every load.
- The third, a line number that is off by one.

If someone edits a line that was already loaded, the load itself stops, because it doesn’t match `original`.

These would pass all three: saving the arrival in `hora`, adding the `Z` without converting, taking what isn’t known as a success, leaving an empty text where NULL goes, or rejecting everything.

**“Afiches repetidos”.** In `eventos`:

```text
id | hora | actor | accion | resultado
agente.jsonl:4 | 2026-11-10T11:21:09Z | asistente-catalogo | baja | fallo
```

In `rechazados`:

```text
id | motivo | original
catalogo.csv:4 | hora sin zona, y la ficha no dice cuál es | 2026-11-10T11:24:09Z,2026-11-10T08:24:08,catalogo-1,rocio.vera,baja,Afiches repetidos,ok,10.4.1.23
```

With the first one alone you’d say: “the agent tried and couldn’t; nobody withdrew it”. The catalogue’s log says otherwise: there is a `baja` with `ok`, made with the account `rocio.vera`. It’s in `rechazados` because it doesn’t bring the zone.

- **Known:** the catalogue’s log says that account withdrew it and it went well. The line arrived at 11:24:09Z.
- **Not known:** the exact time. If the zone is `-03:00`, it was at 11:24:08Z, one second before arriving. That’s the most likely, but that source also sends late lines. Nor is it known who was using the account.
- **Whom to ask:** whoever maintains the catalogue, why that line came out with no zone and which clock wrote it. With that answer the card is corrected and everything is loaded again.

## 6. The mountain hut

| `id` | `hora` | `resultado` | `repite` |
| --- | --- | --- | --- |
| `alquileres.txt:1` | `2026-08-02T12:00:00Z` | NULL | NULL |
| `alquileres.txt:2` | `2026-08-02T12:10:07Z` | `éxito` | NULL |
| `alquileres.txt:3` | `2026-08-02T12:10:29Z` | `éxito` | NULL |
| `alquileres.txt:4` | `2026-08-02T12:40:00Z` | `éxito` | NULL |
| `alquileres.txt:5` | `2026-08-02T12:52:10Z` | `desconocido` | NULL |
| `alquileres.txt:6` | Rejected: it has 5 fields and should have 6 | | |
| `alquileres.txt:7` | `2026-08-02T12:10:29Z` | `éxito` | `alquileres.txt:3` |

1. **The count is true; the conclusion doesn’t follow.** Six plus one is seven. That says no line was lost, not that the columns are right. Sentences 3 and 4 show two that aren’t.
2. **It can’t be claimed.** Two are certain, lines 2 and 3. Line 7 repeats line 3: that’s two or three. Besides, line 6 is an action cut short that could be another rental, and line 5 ended “halfway”.
3. **Wrong.** Line 4 brings its own zone, the `Z`, and the line’s zone counts: 12:40:00Z. The card is used when the line says nothing. The arrival, three seconds later, is consistent with that.
4. **Not known.** `a medias` isn’t on the card: `desconocido`.
5. **The fact is true; the two conclusions aren’t.** The delay suggests it was sent again, but there may also have been two rentals in the same second and one line that arrived late. It isn’t deleted: it’s marked and counted both ways.

The first question can be any of these, if you say what changes. “Does the desk send lines again when the connection comes back?”: if it doesn’t, the rentals become three; if it does, a copy is the most likely, and another source is needed to be sure. “What does ‘a medias’ mean?”: line 5 becomes `éxito` or `fallo`. “Why does one line bring `Z` and the others not?”: if the `Z` is wrong, the time of the return changes by three hours.
