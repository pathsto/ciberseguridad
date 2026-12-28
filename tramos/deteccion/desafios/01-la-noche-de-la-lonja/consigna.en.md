---
original: dc481604259b
---

A fish market in a port, where the catch is auctioned, has three logs of the same night, and each one says things its own way. You turn them into one same shape, find out who was behind each name, join two sources by time and say which questions are left without an answer.

<!-- con-niveles
**The essential classes are enough.** Class 4 helps, but it is to go deeper: you do not need it. You can write the rule in part 3 as steps.
-->

- **Help allowed: documentation.** The class readings, the [Python](https://docs.python.org/3/library/sqlite3.html) documentation and the [SQLite](https://www.sqlite.org/lang_datefunc.html) documentation are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On your computer, with Python 3.9 or later, which already includes SQLite. There is nothing to install. There are 60 lines: you can also do all of it on paper or in a spreadsheet.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. Ofelia, Ramiro, Silvio and Tadea work at the fish market. There is also a shared account, `caja` (till), and an AI agent, `pregonero` (town crier), which reads files and puts together the morning price list.

We look at **six hours: from May 5, 2027 at 22:00 to May 6 at 04:00, in UTC**. The first hour is included and the last one is not. At the fish market, which is three hours behind UTC, that is from 19:00 to 01:00.

| Source | File | Machines that should be sending | What it records | What it does not record |
| --- | --- | --- | --- | --- |
| `puerta` (door) | [`puerta.txt`](puerta.txt) | `lector-oficina`, `lector-camara`, `lector-muelle` (the readers at the office, the cold room and the dock) | Each opening, with the card | Who leaves, or how many people go through |
| `ingresos` (sign-ins) | [`ingresos.csv`](ingresos.csv) | `balanza` (scale), `facturas` (invoices) | Each attempt to sign in, with the account | What is done after signing in |
| `agente` (agent) | [`agente.jsonl`](agente.jsonl) | `agentes` | Each file `pregonero` reads and who asked it to | What it writes or changes, and what people read |

**How to read each file.** The names and the values are in Spanish:

- **`puerta.txt`** has the local time of the fish market, UTC−3, without saying so on the line. The day comes first and then the month. `señal` is a signal and `abierta` means opened.
- **`ingresos.csv`** is in UTC. The columns are the time (`hora`), the machine (`equipo`), the account (`cuenta`), the result (`resultado`), a detail (`detalle`), which is almost always empty, and when the line arrived (`llego`). In `resultado`, `ok` is a success and `error` is a failure. The data sheet names no other values. As words, `bloqueado` is “blocked”, `mostrador` is “counter” and `ventana` is “window”.
- **`agente.jsonl`** has one JSON per line, with the time zone written in the time. `leer` is to read, `objeto` is the file and `pedido_por` is who asked for it.
- **`llego`** is when the line was stored in the place where you search. It is always in UTC.
- **The signal (`señal`).** Each machine sends one per hour, even if nothing happens, as soon as the hour starts. If it is there, that hour has data from that machine. If it is not, nothing is known about that hour.

`balanza` and `facturas` are in the office, and there is only one door into the office, the one with `lector-oficina`.

[`identidades.csv`](identidades.csv) says who each card and each account belongs to. The `desde` (from) time is included and the `hasta` (until) time is not. An empty `hasta` means it is still valid. In `tipo`, `compartida` means shared. The cards and accounts that are not listed have no known owner.

Download the four files into the same folder, from here or from “Working files”, further up.

## What to do

**1. One same shape.** Turn the three logs into a single table. Keep at least the time in UTC, the source, the machine, the name that appears (the card or the account), the action, the result, and which file and line it came from. Hand in:

- for each file, how many lines it has, how many are events, counting the signals, and how many were rejected. The header row of `ingresos.csv` does not count. A line that cannot be read in full with the format of its file goes to rejected, with the reason;
- which lines repeat an earlier one from their file, leaving `llego` out, and whether they are new facts or the same batch again. Say which line makes you decide;
- what you store in `resultado` for the values the data sheet does not explain;
- the time in UTC of the last opening of `lector-oficina` and that of the rejected line.

**2. Who is behind it.** Join each event that is not a signal with its identity. In the `agente` source, the actor is `pregonero`. Repeated lines count here. Hand in:

- how many events belong to each identity, how many to the shared account and how many have no known owner, and what they add up to;
- who each opening with card `T-30` belonged to.

**3. Did they enter the office before signing in to the machine?** Take each successful sign-in to `balanza` or `facturas` and put each one in a group:

- **with an opening:** in the 20 minutes before, `lector-oficina` recorded at least one opening by the same identity. Both ends are included;
- **without an opening:** there is none, we know who it is, because the account belongs to one person only, and `lector-oficina` has the signal of every hour those 20 minutes touch;
- **cannot be decided:** any other case.

Hand in:

- the list, with the reason for each one: the opening you found or what is missing;
- **the rule you used to sort them,** in SQL, in Python or in numbered steps. It has to work for another night, with other data;
- what you would have answered about the 00:25:00 sign-in if you had looked at 00:50 UTC, and why;
- an explanation with nothing strange in it for a sign-in “without an opening”.

**4. Six questions.** Answer each one with **it can be answered**, **partly** or **it cannot be answered**. Add the answer, if there is one, with the line or the count that supports it. For the other two, say which part is missing and why. They are all about the six hours, unless they say otherwise.

1. How many times was the cold room opened, the one with `lector-camara`?
2. Which cards opened the office?
3. Which cards opened the dock, the one with `lector-muelle`?
4. Which accounts signed in to `balanza` between 01:00 and 02:00 UTC?
5. Who asked `pregonero` for each reading of `reservas/minimos.txt`?
6. Did `pregonero` change any price?

## What you hand in

A single text with the four parts. If you wrote a program, pasting the rule from part 3 is enough.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the counts, the eleven sign-ins with their reason, a rule in SQL and in steps, new cases to test yours and the six answers.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as this page, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A count:** count those lines in the file.
   - **A sign-in:** write down from what time to what time the 20 minutes run and look for the lines of `lector-oficina` that fall there.
   - **Your rule:** follow it with the new cases, just as you wrote it.
   - **A question:** look in the table of sources to see whether anyone records that fact.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one specific case of each. You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message, without personal data.
- **For each objective it answers** “achieved” or “not yet”, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can miscount, take as given something that is not there or say it ran something it did not run. Do not believe it without looking:

- **If it disputes a count,** ask for the lines and count them in the file.
- **If it disputes a sign-in,** ask which 20 minutes it looked at, from what time to what time, and which lines of `lector-oficina` fall there.
- **If it says your rule fails,** ask for the specific case and follow your rule with that case.
- **If it disputes a question,** look in the table of sources to see whether anyone records that fact.
- **If it says “achieved”,** check one case yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **The counts do not add up.** Count the lines of each file before you read them and look at what your program does with the one it does not understand. Go back to [reading 3 of class 2](../../clases/02-una-misma-forma/lectura-3.en.md).
- **An opening comes out a day early or late.** At 21:00 at the fish market it is already the next day in UTC.
- **An event comes out twice.** Two periods of `T-30` match the same time, or you did not look at the dates. Go back to [reading 1 of class 3](../../clases/03-quien-esta-detras/lectura-1.en.md).
- **You do not know whether it is “without an opening” or “cannot be decided”.** Write down from what time to what time the 20 minutes run. Is there a signal at both ends? Go back to [reading 2 of class 1](../../clases/01-que-puede-contestar/lectura-2.en.md).
- **You cannot get the rule to work in SQL.** Write it in numbered steps: that is just as valid. To turn it into SQL, look at [reading 2 of class 4](../../clases/04-unir-por-tiempo/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case and the logs are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
