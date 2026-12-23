---
original: 89c87a3a7463
---
# Context has a source and a date too (9 min)

**Fictional case.** This alert arrived at a bicycle workshop. Today is 5 June 2026:

```text
id  time                  rule                    machine  account
B7  2026-06-03T14:20:00Z  unusual sign-in         caja     omar
```

Is it something to worry about? With that data, you can’t tell. You’re missing whose `caja` (the till computer) is, what is kept there and what Omar does at the workshop. Adding that data to the alert is called **enriching** it. NIST, the United States standards institute, recommends it when analysing events: its example is the inventory of machines.

The workshop’s inventory says:

| id | machine | owner | importance | from | until | written on |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | caja | Nilda | medium | 2026-01-10T12:00:00Z | 2026-06-03T18:00:00Z | 2026-01-10 |
| N2 | caja | Omar | high | 2026-06-03T18:00:00Z | | 2026-06-03 |

## The case, solved

1. **Look it up by machine.** There are two rows for `caja`.
2. **Choose the one that held at the time of the event.** At 14:20 it was N1. The start is included and the end is not; an empty end means it is still in force. N2 starts almost four hours later.
3. **Write down the value, where it came from and when it dates from:**

```text
item        value   source  date
owner       Nilda   N1      2026-01-10
importance  medium  N1      2026-01-10
```

With today’s inventory it would have read “Omar signed in to Omar’s computer”, and nobody would look twice. With the value from that moment it reads “Omar’s account signed in to Nilda’s computer”. There may be a simple explanation, such as getting the handover ready. But that is a question to ask, and the other text erased it.

Today’s owner is useful too, for something else: knowing whom to call now. If you need it, it goes separately and is labelled as such.

The **source** lets you go back to the paper and correct it. The **date** says how far to trust it: an owner written down in January may have changed without anyone recording it.

## What isn’t there gets written down too

Another alert names `tablet-9`, which isn’t in the inventory. What importance does it get?

It gets **“no data”**, and next to it, where you looked and up to which day that paper is current. Writing “low” would be making it up, and in the worst direction: a machine nobody wrote down is one where you don’t know who looks after it or what it keeps. Leaving it empty isn’t enough either, because it can’t be told apart from “nobody looked”.

The same goes if the machine is there and its importance cell was left blank.

## Adding without multiplying

In SQL, each paper is joined with a `LEFT JOIN`, which keeps the alert even if it finds no match. The dates go in `ON`. The names are the ones in the lab: `alertas` (alerts), `inventario` (inventory), `equipo` (machine), `hora` (time), `desde` (from) and `hasta` (until).

```sql
FROM alertas AS a
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
    AND i.desde <= a.hora
    AND (i.hasta IS NULL OR a.hora < i.hasta)
```

Without the last two conditions, B7 would find N1 and N2, and would come out twice. That’s why you count after each join: **if twelve alerts went in, twelve rows come out, one per alert.** If two rows in a paper hold at the same time, first you sort that out in the paper, or merge them into one before joining.

Count the rows and the different ids too: if one alert is lost and another comes out twice, there are still twelve rows, but eleven ids. The two counts together find repeated and lost alerts. They don’t say whether the value is the right one: with today’s inventory, twelve come out as well.

Before the check, cover the text and say from memory which three things you write down for each value, and what you write when there isn’t one.

> **Source:** adding up-to-date contextual information, such as asset inventories, to the analysis, from recommendation R1 of DE.AE-07 in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Changes: summary. Writing down the source and the date, “no data” and the workshop are this class’s own.
