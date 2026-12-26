---
original: c6c709e1498e
---
# A log that answers

## What an event has to say

Bruno phones: “Has anyone seen my repair?”. Answering takes a log, and each **event**, that is, each thing recorded, has to say enough. The fields and their values are in Spanish, as in the program:

| Field | What it says | Example |
| --- | --- | --- |
| `hora` (time) | When, in UTC | `2027-03-10T14:02:05+00:00` |
| `actor` | Who did it | `ana` |
| `a_nombre_de` (on behalf of) | At whose request, if it was not on their own account | `null` |
| `accion` (action) | What they wanted to do | `ver` (see) |
| `objeto` (object) | To what | `reparacion:4` |
| `resultado` (result) | How it ended: `hecho` (done), `negado` (denied) or `error` | `negado` |
| `referencia` (reference) | Which request it belongs to | `7c1e09b2d4f6` |

`null` is JSON’s way of saying “nothing”. **UTC** is the reference time all over the world. “10/03 14:02”, on its own, does not say which place it belongs to, and in countries that change their clocks there is an hour that repeats. With UTC, the events of two machines can be sorted together.

The `referencia` is the same for all the events of one request. That shows that the check that failed and the page that was denied were part of the same thing.

What goes well is recorded and so is what does not: sign-ins, denied permissions, changes and errors. If only the errors were kept, there would be no way to answer Bruno. Not everything goes in, either. In a log full of things nobody looks at, what matters goes unnoticed.

## One line, one event

The workshop writes each event as running text. Someone builds a request by hand, without using the page, and sends a name with a line break. The browser’s box would not allow it, but the server receives whatever it is sent. It imitates an event: `salir` means “sign out”, and `ingresar`, “sign in”.

```python
import json

nombre = "ana\n10/03 09:00 carla salir cuenta:carla"
print("10/03 09:05 - ingresar cuenta:" + nombre)
print(json.dumps({"accion": "ingresar", "objeto": "cuenta:" + nombre}))
```

```text
10/03 09:05 - ingresar cuenta:ana
10/03 09:00 carla salir cuenta:carla
{"accion": "ingresar", "objeto": "cuenta:ana\n10/03 09:00 carla salir cuenta:carla"}
```

As running text there were two lines, and the second tells something Carla never did. It is called **log injection**: someone else’s data that adds or changes events.

`json.dumps` builds a text in JSON and writes the break as `\n`, two ordinary characters. Everything stays on one line, and the odd name stays inside `objeto`, where it belongs. `json.dumps` is what does that. If you join the braces and the quotes by hand, a name with quotes breaks it again.

## What was typed is not who did it

Someone types `ana` and a wrong password. Who was it? Nobody knows. The only certain thing is that someone tried that account. So `actor` stays as `null` and the name goes in `objeto`: `cuenta:ana` (account).

Something similar happens with the agent. The workshop has one that puts together a summary for whoever asks. If the event says only `ana`, it looks as if Ana opened everything by hand. If it says only `agente`, nobody knows for whom. Both fields are needed: `actor` is who carried it out, and `a_nombre_de`, the person whose permission it used.

## What does not go in

A log is kept for a long time and is read by people who have no reason to see certain data. Passwords, session cookies and tokens do not go in: with one of those, whoever reads the log can sign in as someone else.

There are three ways they slip in unintentionally:

- **The mistyped password.** It looks useless because it did not work. Often it is the right one with a letter changed, or the one for another account.
- **The message of an exception.** `int("tornillo-verde-83")` fails with a message that repeats `tornillo-verde-83`. It is enough to record which exception it was and in which function.
- **The full address.** What comes after the `?` can contain anything, and an account recovery link carries a token.

You can look at each piece of data and take out what is dangerous, or decide beforehand which fields go in and leave no room for others. Think about which of the two still works when someone adds a new field to the form.

## What a log cannot answer

A log answers with the fields it has. With those in the table you know who changed a cost and when. You do not know what it said before or why they changed it. Before drawing a conclusion, point to the field that supports it. If there is none, the answer is that this log is not enough, and which field is missing.

That something does not appear does not prove that it did not happen, either: it may be something the program does not record. And this log is a file that the application itself can change. Protecting it from whoever takes control of the application calls for sending it somewhere else, and that is outside this class.

## To take away

- A permission check that could not finish answers no, and is recorded as an error.
- Changes that belong together are saved in a single transaction. “Done” is recorded once it is done.
- The person sees a general message and a reference. The detail stays inside.
- Each event is one JSON line with who, on behalf of whom, what, to what, how it ended and when, with no passwords, cookies or tokens.

> **Source:** which events to record, what each one says, which data to leave out and *log injection*, adapted from “Which events to log”, “Event attributes”, “Data to exclude” and “Log Injection” in [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). The time in UTC, from requirement 16.2.2 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md). Recording the agent and the person separately, from “Monitoring & Observability” in [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). All three are by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, translation and our own examples. `json.dumps`, from its [documentation](https://docs.python.org/3/library/json.html), by Python Software Foundation; it is only linked. The case, the names of the fields and the programs are our own.
