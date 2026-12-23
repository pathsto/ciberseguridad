---
original: 4eda790869b9
---
# Three lines, the same columns

## Three ways of saying who did what

Fictional case. The Biblioteca Rodante Amancay is a mobile library that takes books around in a van. It keeps three logs of Tuesday, 10 November 2026. All three end up in the same folder. These are three of their lines:

```text
2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usuario=irene.paz desde=10.4.1.21 resultado=rechazado
```

```text
2026-11-10T11:40:31Z,2026-11-10T08:40:30-03:00,catalogo-1,tomas.luna,cambio,Cuaderno de rutas,error,10.4.1.22
```

```text
{"llegada": "2026-11-10T11:20:42Z", "hora": "2026-11-10T11:20:41Z", "equipo": "agentes-1", "agente": "asistente-catalogo", "en_nombre_de": "rocio.vera", "accion": "cambio", "objeto": "Cuaderno de rutas", "resultado": "hecho", "direccion": "10.4.2.15"}
```

The first is text: someone tried to sign in to a machine (`ingreso`). The second is **CSV**, a format with fields separated by commas: someone tried to change (`cambio`) a catalogue record. The third is **JSON**, a format with pairs of name and value: an AI agent wrote it, and there is one JSON object per line.

All three say when, where, who, what and how it turned out. But they say it with other names, in another order and with other words: `rechazado` (rejected), `error` and `hecho` (done). A question such as “what failed between eight and nine?” would have to be asked three times.

## Normalizing

To **normalize** logs is to put what each source says into the same columns, written the same way. The three lines end up like this:

| Column | What it holds | Text | CSV | JSON |
| --- | --- | --- | --- | --- |
| `id` | File and line number | `ingresos.log:5` | `catalogo.csv:5` | `agente.jsonl:3` |
| `hora` | When it happened, in UTC | `2026-11-10T11:05:40Z` | `2026-11-10T11:40:30Z` | `2026-11-10T11:20:41Z` |
| `hora_llegada` | When the line arrived in the folder, in UTC | `2026-11-10T11:05:42Z` | `2026-11-10T11:40:31Z` | `2026-11-10T11:20:42Z` |
| `fuente` | Which log it is: the source | `ingresos` | `catalogo` | `agente` |
| `equipo` | Where it happened: the machine | `catalogo-1` | `catalogo-1` | `agentes-1` |
| `actor` | Which account did it | `irene.paz` | `tomas.luna` | `asistente-catalogo` |
| `en_nombre_de` | At whose request | NULL | NULL | `rocio.vera` |
| `accion` | What it did, in the source’s own word | `ingreso` | `cambio` | `cambio` |
| `objeto` | To what | NULL | `Cuaderno de rutas` | `Cuaderno de rutas` |
| `resultado` | `éxito` (success), `fallo` (failure) or `desconocido` (unknown) | `fallo` | `fallo` | `éxito` |
| `origen` | From which address | `10.4.1.21` | `10.4.1.22` | `10.4.2.15` |
| `original` | The whole line, untouched | the line | the line | the line |
| `repite` | The `id` of the first identical line from the same source, if this one repeats it | NULL | NULL | NULL |

Column names have no accents; values keep theirs: `éxito`, `señal`. In a query you have to write them exactly like that.

UTC is the reference time, the same all over the world, and the `Z` at the end marks it. In the second reading you’ll see how to convert to it.

The column names are a choice. There are public schemas that already made theirs, such as **Elastic Common Schema**, and in the practice you’ll compare this one with that. What matters is that the whole organization uses the same one.

## What the line doesn’t say

The first line doesn’t say at whose request, or to what object. Those columns are left as **NULL**: the piece of data is missing. They don’t get an empty text or a dash, so that “it doesn’t say” is always written the same way.

They don’t get filled in with what you know from elsewhere either. The agent’s change also appears in the catalogue’s log, which doesn’t name Rocío Vera. In that event, `en_nombre_de` is left as NULL. Joining the two sources is a later step, done in plain sight. If you mix them here, nobody will know afterwards what each log said.

## A row that isn’t something that happened

Each source on each machine also sends a **signal** (`señal`) every hour, even when nothing happens:

```text
2026-11-10T11:00:02Z|2026-11-10 08:00:00 catalogo-1 señal
```

If the signal is missing, you don’t know what happened in that hour. If it’s there and there are no other events, no events were recorded. That’s why it goes in the table as one more row, with `accion` set to `señal`. It has no actor and no result.

## What the original is for

The table is an interpretation, and it can be wrong. With `original` you can:

- see what didn’t fit in any column;
- check what the source said, word for word;
- fix the program and build the table again.

The `id` completes the way back. `ingresos.log:5` takes you to line 5 of that file, even if there’s another identical line. A number given in loading order doesn’t say where to look.

> **Source:** what normalizing is and why logs name the same thing differently, from §§2.3.1 and 3.2 of [guide SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), by Karen Kent and Murugiah Souppaya, NIST, in the public domain in the United States. When, where, who, what, object and result, adapted from “Event attributes” in the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Keeping the original line and what for, from `event.original` in [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event), by Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: translation, cuts and our own case.
