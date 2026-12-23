---
original: e8dc1daa2456
---
# What a test proves, and what it doesn’t (8 min)

This round’s test arrived. What was shown? That **that** request, from **that** zone, along **that** path and with **that** rule, ended in a notice **at that time**. Each “that” is a limit.

**Fictional case.** A hang-gliding school has three zones: `aulas` (classrooms), `taller` (workshop) and `agente`, where an AI agent works. The test leaves `aulas` every hour and always arrives. Even so:

- **Another zone.** The sensor watches the `aulas` interface. What `agente` requests doesn’t go through there, and the test never finds out. That’s why **one test per zone** is a good idea.
- **Another rule.** The rule that recognizes the test works. The one that looks for requests to `/legajos` (student files) may have its number miscopied in the list the script uses. That’s why you test **one event per alert**, at least every time something changes.
- **Another time.** Between the 10:00 test and the 11:00 one, the sensor may have gone down and come back.

## And who watches the watcher?

The script writes `FALLA` (“failure”) when a test is missing. But if the script doesn’t run, it doesn’t write that either. **The absence of `FALLA` isn’t good news: good news is a `PRUEBA … bien` (“test … fine”) with today’s time.**

That’s why the script leaves a line on every pass, even when everything is fine. And something that doesn’t depend on it expects that line: a person at a set time or a program on another host. The question it asks is short: what time is the last pass from?

There’s always a last link that nobody checks. You don’t get rid of it: you choose a simple one and write down which one it is.

## After a fix, test everything

A change in one step can break another. If someone narrows the filter to remove one permission too many, they may cut the test request. So, after touching something, you go through **the whole table** again:

1. The allowed accesses, which have to get through.
2. The forbidden ones, which have to fail.
3. One event per alert, which has to reach the list.
4. The sensor turned off for a moment, to see whether something reports it.

A network with everything cut passes the second point. A sensor that raises an alert for everything passes the third. Neither is enough on its own.

The last point is the one that usually gets skipped. If you turn the sensor off and nobody finds out, you’ve found a fault without anything bad happening.

## To decide without help

**Fictional case.** At the school, on Monday morning the last lines on the list are these, and it’s 9:40:

```text
== ronda 511, revisada 2026-12-14T07:00:09Z
PRUEBA  aulas: bien
== ronda 512, revisada 2026-12-14T08:00:08Z
PRUEBA  aulas: bien
```

*Revisada* means “reviewed”. The 9:40 is in UTC. There is one round per hour, on the hour. Someone says: “All good: there’s no `FALLA`, and nobody requested the student files”. Before the check, write down which line is missing and which two parts of that sentence don’t hold. The reading doesn’t solve it.

## To take with you

- No notices can mean that nothing happened or that nobody was watching. A test event lets you tell them apart.
- The cut is at the first step that received the request and didn’t hand it on.
- A test is valid for its zone, its rule and its time.
- Look for the line that says it worked today, not for the absence of errors.
- After each fix: what’s allowed, what’s forbidden, one event per alert and the sensor turned off.

> **Source:** the cases, the limits of the test and the four-point list are our own. The idea of also watching the parts of the system that watches comes from [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §3.3.2.2, by NIST, public domain in the United States. Changes: paraphrased.
