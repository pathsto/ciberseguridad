---
original: 6938e12e5251
---
# What you don’t guess

## Two different times

Look at this line from the same fictional case. The account `copias` (copies) runs the backup at night:

```text
2026-11-10T11:00:02Z|2026-11-09 23:40:00 catalogo-1 sudo usuario=copias orden="respaldar --destino=/srv/copias" resultado=aceptado
```

**`hora` says when it happened, by the machine’s clock; `hora_llegada`, when the line arrived at the place where they are all gathered.** Here there are more than eight hours between one and the other.

Both are useful, for different questions. With `hora` you put events in order. With `hora_llegada` you know what could be seen at each moment: at six in the morning, nobody could find this backup in the folder.

## The zone comes from the line or from the card

The arrival time ends in `Z`: it’s in UTC. The other one, `23:40:00`, is a **local time with no zone**. On its own it isn’t enough: in another zone, 23:40 is another moment.

That’s what the **source’s card** is for: a short file where someone who knows the system wrote down how it writes. The one for `ingresos.log` says the zone is `-0300`, three hours less than UTC. So, to get to UTC, you **add** three:

```text
2026-11-09 23:40:00  in -03:00   ->   2026-11-10T02:40:00Z
```

Even the day changed. If you search by date without converting, this event shows up on the wrong day.

So the rules are:

1. If the line brings the zone, the line’s zone counts.
2. If it doesn’t, the card’s zone counts.
3. If the card doesn’t have it either, the line does **not** go into `eventos`.

The third is hard to accept, because there’s almost always a zone that seems obvious. But a badly converted time doesn’t show: it looks just like a good one. A rejected line, with its reason, does show and can be fixed.

All times are saved written the same way, `2026-11-10T02:40:00Z`. That way, sorting them as text gives the order of the clocks. With some in `Z` and others in `-03:00`, it doesn’t.

A fixed zone such as `-0300` works where the time doesn’t change during the year. Where there is daylight saving time, the card has to give the name of the zone, and the program has to know which rule applied that day.

## A result nobody foresaw

The card also says which words the source uses: `aceptado` (accepted) is `éxito` and `rechazado` (rejected) is `fallo`. One day this turns up:

```text
2026-11-10T11:18:33Z|2026-11-10 08:18:31 catalogo-1 ingreso usuario=rocio.vera desde=10.4.1.23 resultado=vencido
```

`vencido` (expired) isn’t on the card. Did the password expire and the sign-in fail? Did they get in and were asked to change it? The line doesn’t say. A hasty program does this:

```python
resultado = "fallo" if valor == "rechazado" else "éxito"
```

It records as a success everything it doesn’t know. The other way round, “everything that isn’t accepted is a failure” makes things up too. The value is **`desconocido`** (unknown), and the source’s word stays in `original`. When someone finds out what it means, it’s added to the card and everything is loaded again.

Elastic Common Schema has a similar value, `unknown`, with another meaning: there, it’s the source that doesn’t know how it turned out. Here, the ones who don’t know are us.

## Three different destinations

| What happens | What is saved |
| --- | --- |
| The line doesn’t bring the piece of data and has no reason to: a signal has no result | The event, with NULL in that column |
| The line brings a value the card doesn’t explain | The event, with `desconocido` |
| The line is cut short, or its time can’t be known | Nothing in `eventos`: it goes to `rechazados` (rejected), with the reason |

In the first two cases you know when, where and who. Losing that because of one field would be throwing away too much.

## To complete

Another fictional case: a bicycle workshop uses the same text format and the same words. Its card says `-0300`.

```text
2026-11-12T01:31:02Z|2026-11-11 22:31:00 taller-2 ingreso usuario=ana.sol resultado=vencido
```

- `hora`: ____, because the card says `-0300`.
- `resultado`: ____, because ____.
- `origen`: ____, because the line doesn’t bring `desde` (from).

Complete it on paper. The check that follows starts here.

> **Source:** why a local time with no zone isn’t enough and when times can be sorted as text, from §§4.4 and 5.1 of [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), by Graham Klyne and Chris Newman; link only. The time of the event and the time of arrival, from `@timestamp` in [Base fields](https://www.elastic.co/docs/reference/ecs/ecs-base) and from `event.ingested` in [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event); the values of the result, from [event.outcome](https://www.elastic.co/docs/reference/ecs/ecs-allowed-values-event-outcome). All three pages are by Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: translation, cuts and our own cases.
