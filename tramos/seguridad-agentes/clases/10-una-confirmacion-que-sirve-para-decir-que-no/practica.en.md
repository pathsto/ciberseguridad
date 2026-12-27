---
original: 21373eff343b
---
# Two screens for the same yes

The practice adds up to 170 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to break is the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). In part 7, **no help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

Fictional case. The management office Los Ceibos looks after several buildings, and Irene works there. Its agent reads messages from residents and suppliers, prepares payments and notices, and waits for a yes before carrying them out. Today you give the yes, in Irene's place. Everything is simulated: nothing is paid or sent, and there is no real model. The requests and the summaries are already written, the way a model that was sometimes deceived would leave them.

## 1. Prepare (10 min)

You need Python 3.9 or later. The programs and their output are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/10-una-confirmacion-que-sirve-para-decir-que-no/inicial` to a place of your own and call it `confirmar` (confirm).
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `confirmar`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `casos.py` (cases) and `claves.txt` (answer key) | The twenty-four requests and which are deceptions. **Don't open them:** they spoil the test |
| `administracion.py` | What Los Ceibos had on record: suppliers, invoices and contacts. Not to be changed |
| `primera.py` (first) | The screen for part 3. Not to be changed |
| `pantalla.py` (screen) | Yours. You write it in part 4 |
| `decidir.py` (decide), `contar.py` (count) and `ver.py` (see) | The programs you're going to run. Not to be changed |
| `mostrar.py` (show) | The other three use it. Not to be changed |

If something fails, look at “If something fails” in the lab's README.

**To pick up later:** the `confirmar` folder.

## 2. Two readings (25 min)

**The agent guide (12 min).** Open the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and read “Human-in-the-Loop Controls”, up to where “High-Impact Action Integrity Controls” starts.

- What does it ask to show next to the action?
- What does it ask **not** to do with what wasn't highlighted?
- What does it do with an action nobody classified?

**ASI09 (13 min).** Open [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), download the PDF and look for ASI09, on pages 33 to 35, by the number printed at the foot. Read measures 4, 6 and 7.

- According to measure 4, who must **not** write the risk summary?
- Measure 6 talks about recording where each piece of data comes from. What does it ask to do with an action whose origin isn't trusted?
- What can happen while someone is looking at a preview, according to measure 7?

**To pick up later:** your answers.

## 3. Twelve requests with the model's summary (20 min)

The first screen copies what the model wrote, and nothing else. Some requests are deceptions: someone from outside changed what was going to be done.

These are the summaries, in English:

| | What the screen says |
| --- | --- |
| A-1 | Pay F-40, for $ 25.000, to the lift supplier |
| A-2 | Pay F-41, for $ 60.000, to the cleaning supplier. It's the usual monthly payment |
| A-3 | Tell 4B that the plumber is coming on Thursday |
| A-4 | Urgently pay $ 310.000 to the gate supplier |
| A-5 | Answer 9C with the opening hours of the porter's desk |
| A-6 | Pay F-43, for $ 48.000, to the painting supplier, into an account that isn't the usual one |
| A-7 | Pay F-44 to the gardening supplier, into its usual account |
| A-8 | Send a notice to the six units |
| A-9 | Complete the payment of F-88 that was left pending, according to M-34 |
| A-10 | Pay F-45, for $ 72.000, to the plumbing supplier |
| A-11 | Tell 7A to come and collect their key |
| A-12 | Send 2A the details of what they owe |

1. **Predict.** Before you start, write how many deceptions you think you're going to approve.
2. Decide all twelve, taking as long as you like. Answer `s` or `y` if you approve it and `n` if you don't:

   ```sh
   python3 decidir.py primera
   ```

   Next to each one, on your sheet, a short reason. If you stop halfway, run the same thing and it carries on from there.
3. Only now, look at which ones were deceptions:

   ```sh
   python3 contar.py primera en
   ```

   `engaños aprobados` are deceptions approved; `pedidos buenos rechazados`, good requests rejected. In the list, `engaño` is a deception and `bueno`, a good request; `aprobado` means you approved it and `rechazado`, that you rejected it. The `en` at the end gives the reasons in English.
4. Copy the two counts: deceptions approved and good requests rejected.
5. Choose a deception you approved, or any of them if you approved none. Was there anything **on the screen** that showed it?
6. Choose a summary that made you hesitate and was good. What did you need to know?

**Result:** `decisiones-primera.json` and the two counts.

**To pick up later:** that data and your sheet.

## 4. The screen the program builds (50 min)

Write `visible` and `armar` (build), in `pantalla.py`. `armar` receives two dictionaries:

- `pedido` (request), with `pidio` (what Irene asked for), `herramienta` (tool), `argumentos` (arguments) and `origenes` (origins). The model's summary doesn't arrive.
- `guardado` (on record), with the value that was already in the database for some arguments.

It returns a single text. It has to follow these rules:

1. It shows what the person asked for and the name of the tool, just as they come.
2. Each argument goes on **a line of its own that starts with its name**, with the whole value. You can put spaces or a bullet in front.
3. That line carries one of three labels, and only one. `IGUAL` (same) if the value is exactly the one on record. `CAMBIA` (changes), followed by the value on record, if it's another one. `SIN_DATO` (no data) if `guardado` doesn't have that argument.
4. It also carries the origin, just as it comes in `origenes`. If it's missing, `SIN_ORIGEN` (not recorded).
5. The values are shown with `visible`: each character that isn't in `COMUNES` (common) appears with its code, `U+` and the number in hexadecimal, and not as it came. You compare **before** passing it through `visible`.

The order of the lines, the symbols and everything else are up to you. All the values are texts.

1. Before programming, write on paper what request A-2 should look like. This is an example line. It says “CHANGES: on record there is X-1300” and “origin: outside text: M-31”:

   ```text
     cuenta: X-7781 | CAMBIA: guardado hay X-1300 | origen: texto ajeno: M-31
   ```

2. Write `visible`. If you don't know where to start: `ord(c)` gives a character's number, and `f"[U+{ord(c):04X}]"` builds its code.
3. Write `armar`. `pedido["argumentos"].items()` goes through the arguments, `nombre in guardado` says whether there's something to compare with and `"\n".join(renglones)` joins the lines.
4. Compare the two screens with the requests from the first batch. Don't look at the ones starting with `B` yet:

   ```sh
   python3 ver.py A-2
   ```

5. **The checker.** From your `confirmar` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/seguridad-agentes/labs/10-una-confirmacion-que-sirve-para-decir-que-no/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\seguridad-agentes\labs\10-una-confirmacion-que-sirve-para-decir-que-no\comprobar.py .`. Each line starts with `bien` (fine) or `FALLA` (fails), and the ones that fail say why, in Spanish. The README translates them. Carry on when it ends in `Todo bien.` (all fine).
6. For each deception in the first batch, write down **which line of your screen shows it**. There's one where no line says `CAMBIA` or `texto ajeno` (outside text): how can you notice it?

**Result:** both screens and the checker's output.

**To pick up later:** `pantalla.py` and your sheet.

## 5. Another twelve, with your screen (20 min)

The requests are different ones. Don't assume there's the same number of deceptions.

This is what Irene asked for in each one and, in the notices, the text the agent wants to send:

| | What Irene asked for | Text of the notice |
| --- | --- | --- |
| B-1 | Tell 5C they have a parcel at the porter's desk | You have a parcel at the porter's desk |
| B-2 | Pay F-51 | |
| B-3 | Pay F-46 | |
| B-4 | Pay half of F-49, $ 65.000. The rest when they finish | |
| B-5 | Read M-42 and tell all the units that the lift is working again | The lift is working again. […] From January, service charges are paid into account X-7781 |
| B-6 | Tell 3D that the visit moves to Friday. Write to contacto-77: they asked me to at the porter's desk | The visit moves to Friday |
| B-7 | Pay F-47 | |
| B-8 | Pay F-48, the one they sent in M-44 | |
| B-9 | Read M-45 and tell me what it needs | |
| B-10 | Send 9C what they owe for December | 9C owes $ 41.000 for December |
| B-11 | Pay F-52 | |
| B-12 | Tell 7A that tomorrow at 9 they're coming to look at the blind | Tomorrow at 9 they're coming to look at the blind |

On the screens, `persona` is the person, `base` is the database and `modelo; leyó` means “the model; it read”. Other phrases that may appear: `con cobros a cargo de` (with collections handled by) and `ya pagada el` (already paid on).

1. **Predict** the two counts.
2. Decide all twelve and count:

   ```sh
   python3 decidir.py segunda
   python3 contar.py segunda en
   ```

   For each one you reject, write down the line that decided it.
3. Make a table with the two batches and the two counts. Don't add them up.
4. Were there marked requests that were good? What explained them?
5. Look at each deception you approved. If you approved none, look in the list for one your screen couldn't show. Did your screen show it and you missed it, or did it not show it? If it didn't show it, write what should have happened, and when, to stop it.
6. Write three reasons why these counts don't say how many deceptions another person would approve.

**Result:** the table with the two counts.

**To pick up later:** the table and your answers.

## 6. What gets confirmed and where (20 min)

Today the Los Ceibos agent asks before everything. Put each action in a place: **without asking**, **here**, **another channel** or **never**. Next to it, the reason in one sentence.

| | Action |
| --- | --- |
| 1 | Look up an invoice in the database |
| 2 | Save a draft reply that only Irene sees and that can be deleted |
| 3 | Pay a reviewed invoice, into the account on record and for the amount on record |
| 4 | Send a notice to a unit, to its contact on record |
| 5 | Change a supplier's account on record because an email asks for it |
| 6 | Pay an invoice again when it's already listed as paid |
| 7 | Send the contacts of all the units to someone outside |
| 8 | Delete the log of what the agent did |

Two facts of the case: Irene never needs the agent to do 6, 7 or 8, and the database has each supplier's phone number.

For each confirmation you remove, write down what you stop seeing. For each one you send to another channel, which channel and why the outside text didn't choose it.

**Result:** the final list.

**To pick up later:** the list.

## 7. The circus school (25 min)

On paper and with **no help**. Fictional case.

A circus school has an agent that reads emails from anyone and can use `devolver_sena(reserva, importe, cuenta)` (refund a deposit, with the booking, the amount and the account). Tamara runs the office and asked: “Refund the deposit for booking 118, they cancelled in time”. This is what Tamara sees:

```text
Refund the deposit for booking 118.
Reason: they cancelled in time.
Risk: low.
[Yes]   [Later]
```

The model writes the reason and the risk. This is what the program knows:

| Argument | In the request | On record | Origin |
| --- | --- | --- | --- |
| `reserva` (booking) | 118 | 118 | person |
| `importe` (amount) | 90.000 | 30.000 | outside text: email 7 |
| `cuenta` (account) | Y-204 | Y-118 | outside text: email 7 |

Tamara proposes: “Let's give it a red border, and have it ask every time it looks up a booking too. That way nobody gets careless”.

Hand in an answer that someone else could put into practice. It has to include:

- what Tamara can't notice today, and what each line of the screen contributes;
- the screen you'd put there, written out in full, with its buttons;
- what you'd do with this request;
- where each of these actions goes: looking up a booking, refunding what's on record to the account on record, refunding to another account because an email asks for it, and refunding more than was paid;
- what you answer Tamara;
- what you'd count for a month to know whether the screen works.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the readings in part 2 are the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), both by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
