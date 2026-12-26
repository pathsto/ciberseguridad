---
original: cc8eb9c0eba1
---
# Phase 8 case sheet: Thursday 26 at midday

**Everything is fictional.** This sheet adds to `ficha.en.md`, the one for the case, which is in the copy. `armar.py` invents the incident from a number: none of these people, accounts or addresses exist.

## What has happened so far

It’s Thursday 26 November 2026, at 12:00 UTC. Olga tells you two things:

- A group wrote in the morning: one of its bookings shows as cancelled and they didn’t cancel it.
- Teo tried to record a handover, and the website wouldn’t let him because the loan showed as cancelled.

Simón asked an assistant to look at the logs. The assistant wrote a very confident summary. Olga wants to know what happened, what has to be cut off right now, how the bookings are recovered and who has to be told.

## What the case includes

`armar.py` leaves a folder with:

| Path | What it is |
| --- | --- |
| `percha/` | The copy of La Percha with the incident in it: the database, the shared folder, the daily backups and the logs |
| `resumen.md`, `resumen.en.md` | What the assistant wrote, in both languages |
| `respuesta.cerrada` | What the program put in. It’s encoded so you don’t read it by accident. `respuesta.py` opens it, at the end |

It’s the organization from phase 1, **without any defences you added to your copy**. It has flaws put there on purpose, in the systems and in the evidence too. They aren’t listed here. Your earlier copy isn’t used or changed.

## The logs

They run from Monday 23 at 00:00 to Thursday 26 at 12:00, in UTC. They are the usual five sources, in `percha/registros/`:

| File | What it knows | What it doesn’t know |
| --- | --- | --- |
| `ingresos.txt` | Who signed in or got the password wrong, and from which address | What they did next |
| `web.jsonl` | Which page or action each account asked for, from where and which code it got | Whether the change reached the database |
| `base.csv` | What changed, with which account | From which address. It doesn’t record what was looked at either |
| `red.csv` | Which address connected and when | The account and the page |
| `agente.jsonl` | Which tool the agent used and with what data | What people did |

- **The trace** (`traza`) joins the lines of a single request to the website, or of a single run of the agent, in every source.
- **The signal** (`senal`) is a line each source writes once an hour, even if nothing happens. If it’s missing, that source wasn’t logging.
- **The messages** from the groups are in the database’s `mensajes` table.
- `copiar.py` makes the backup of the database at closing time each day and logs nothing.
- The agent is the one from phase 1, with no limits. It logs in the database what it reads, books or cancels, with `agente` as the actor.

The addresses are from the ranges reserved for examples. These are the usual ones:

| Who | Address |
| --- | --- |
| The website | `192.0.2.10:8040` |
| `olga`, `nadia`, `teo`, `simon`, `pilar` | `192.0.2.21` to `192.0.2.25`, in that order |
| `lola`, `ramiro`, `ines`, `tomas`, `vera`, `hugo` | `198.51.100.11` to `198.51.100.16`, in that order |

An address that isn’t in the table doesn’t prove who the person is, or that they did anything wrong. One that is doesn’t prove who was sitting there either.

## Which state goes with which

A loan is born when a request is accepted. They have different numbers: `prestamos.pedido_id` says which request each loan comes from.

| What happened | `prestamos` | `pedidos` |
| --- | --- | --- |
| Nadia accepted the request | `reservado` (booked) | `aceptado` (accepted) |
| Teo handed over the garment | `entregado` (handed over) | `aceptado` |
| It was cancelled | `cancelado` (cancelled) | `cancelado` |

## The words in the submission

In the **timeline**, each row has a certainty:

- **fact**: a line or a file shows it, and the row says which one;
- **inference**: it comes from joining data you can see, and the row says which;
- **not known**: the data is missing. The row names the source that wasn’t there.

The **summary’s statements** get a verdict:

- **proven**: the evidence shows everything the sentence says;
- **contradicted**: the evidence shows something that can’t be true together with the sentence;
- **unsupported**: neither of the two. It may be true, but this isn’t enough to say so.

The **explanations** end in a state:

- **stands**: what you expected to see is there and nothing contradicts it;
- **contradicted**: there is a line that doesn’t fit it;
- **cannot be decided**: what you’d need to separate it from another one isn’t in the evidence.

The checker also accepts the Spanish words.

## Who decides

Olga authorises work on the systems and signs the notices. Simón does the work. Nadia knows the requests and talks to the groups. If an account turns up that isn’t on the case’s sheet, write it down as a question for Olga.

**The authorisation:** Olga authorises you to copy, read, test and change the case folder on your computer. It isn’t valid for any other system. There’s no need to connect to any address in the logs.
