---
original: 93ac0bf3c73b
---
# Finding what moved (250 min)

The practice adds up to 250 minutes in seven parts. The first six are one complete case. **After part 6 you can stop**, and part 7 is best done another day: it is a new case, with no hints. The first 200 can also be spread over two or three sessions. Everything stays in `trabajo/`.

**Help allowed: documentation** in parts 1, 3, 4 and 5: the readings, the lab's README, your earlier classes and Python's documentation. It is for looking up how something is used, not for being given the result. In parts 2, 6 and 7, **no help**: your notes, these instructions and the case's files. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional.** The clouds are files on your computer: nothing connects to a provider. The files keep their Spanish names and words; the README has a table with what they mean.

## 1. OWASP's guide (15 min)

In the [Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), read “Deploy” and “Runtime”. They are short points.

1. What is a *ghost resource*, according to “Tagging”? Which three problems does it bring, besides drift?
2. In “Immutability of infrastructure”, what is done when something has to change?
3. In “Logging”, at what moment should logs be turned on, and what are they for afterwards?
4. The guide recommends monitoring all the time. What does whoever is watching need to have in writing to know that something is wrong?

Copy the short sentence you rely on. The guide doesn't answer the fourth one: you answer it. If the page doesn't open, go on with the readings and make a note of it.

**To pick up again:** save your answers.

## 2. The cloud as it reaches you (45 min)

The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries, checked its whole cloud on 1 March 2027. Today is 6 April 2027. Celia Brizuela coordinates and Nahuel Ortiz looks after the systems. Since March there have been **between five and seven changes**, and nobody kept count. Some break a decision, some were requested by someone and are fine, and one brings two pieces together.

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/08-repaso-integrador
   python3 nube.py armar en
   ```

   On Windows, the command may be `py` instead of `python3`; we haven't tested it there. `armar` (build) picks the changes at random and tells you your case's number: **write it down**. The same number gives the same case; another one, another case. Don't use 8: it is the one in the solution.
2. Look at what is in `trabajo/practica/`:

   | File | What it is |
   | --- | --- |
   | `decisiones.md` | What was decided, from D1 to D14 |
   | `decidido.json` | The same decisions, as rows for the program. A person turned them into rows, and **we don't promise they are all there** |
   | `pedidos-de-cambio.md` | The requests that arrived since February, with their status |
   | `nube/` | Today's configuration: `politicas/` (policies), `depositos/` (buckets), `credenciales.json`, `contenedor.json`, `cuenta.json` (account) and `registro.json` (log) |
   | `nube/eventos.json` | What the log recorded on 5 April. It is for part 6 |
   | `pedidos.csv` | Ten access requests, to answer |
   | `respuesta.sellada` | The list of changes. **Don't open it yet** |

   It is a case for this review, and it changes two things from the earlier classes: there is a single account, and “copias”, the backup program, runs in a container with its role, with no stored key.
3. Read the whole of `decisiones.md`, pencil in hand. **Don't fix anything.**
4. **Answer the ten requests on paper.** Read the policies by hand: `politicas/adjuntas.json` says which policy each identity has, and it can have more than one. For each request look at:
   - the policies of whoever is asking, and the bucket's policy;
   - the file's tag, if a condition names it;
   - the file's access list. `AllUsers` is anyone, with or without an account;
   - the general block, in `cuenta.json`. When on (`prendido`), it covers what is opened to people from outside.

   The results are the four from class 2:

   | Result | When |
   | --- | --- |
   | `allowed` | Something allows it and nothing forbids it |
   | `it is forbidden` | A line with `Deny` matches |
   | `there is no permission` | No line matches |
   | `I can't evaluate this` | A policy involved uses something outside D8 |

5. Copy them into `pedidos.csv`: in `predicted`, the result; in `line`, the `Sid` of the line that decides. If the access list decides, `list`. If none decides, empty. If there is more than one, naming one is enough. Leave `explanation` empty and **mark the two you are least sure of**.
6. Only with all ten answered, compare them with the evaluator:

   ```sh
   python3 nube.py pedidos practica
   ```

   Where it differs, **don't change `predicted`**: write in `explanation` what you didn't look at.
7. Does any of the ten give something different from what `decisiones.md` says? Write down which. It is your first clue, and it isn't touched yet.

**To pick up again:** save `trabajo/`.

## 3. The command that compares (50 min)

Open `trabajo/comprobar.py`. Each function looks at one area and returns a list of rows: what was looked at, what was expected and what was observed. Storage, the GitHub tokens and the report are already done. There are five gaps: each one says `raise NotImplementedError`, and that line is replaced with your code.

| Gap | Function | What it does |
| --- | --- | --- |
| 5 | `estado` (state) | Returns `"igual"` (same), `"distinto"` (different) or `"no pude"` (I couldn't). Start with this one |
| 1 | `accesos` | Turns the evaluator's four results into three: `"permitido"` (allowed), `"rechazado"` (rejected) or `NoPude(linea)` |
| 3 | `contenedor` | One row for each option that `decidido.json` names |
| 4 | `registro` | One row for each field that `decidido.json` names. The field `lecturas` (reads) is put together with a function that is already done |
| 2 | `credenciales` | One row for each field of each credential that was decided on, and one more for each credential that exists and nobody decided on |

`NoPude` (“I couldn't”) is the third outcome, and it is already done. It is stored with its reason, as what was observed in a row: `NoPude("such a file is missing")`. If a file is missing, `caso.leer` raises a `NoPude`, and the program shows it without you doing anything.

Two things that save time:

- `for campo, esperado in campos.items():` goes through a dictionary and gives you each name with its value.
- Go through whatever is in `decidido.json`. If you write the names by hand, the row you add later won't be looked at.

1. **Before programming**, answer: if the evaluator says “I can't evaluate this”, what happens if you put it down as “rejected” and the row expected “rejected”?
2. Complete one gap and test. Repeat with the next one:

   ```sh
   python3 revisar.py programa
   ```

   It tests what you have completed with eighty small clouds, and tells you which gap is left. If one holds you up for more than 15 minutes, write in plain words what each row has and go back to the code.
3. **Test the third outcome.** Move `registro.json` from `trabajo/practica/nube/` to `trabajo/`. **Predict** what the command will say and whether it will end well. Run:

   ```sh
   python3 trabajo/comprobar.py practica
   ```

   Put the file back in its place.

**To pick up again:** save `trabajo/`.

## 4. What it found (30 min)

1. Run the command with all the files in place and save what it shows. It is your **report from before**:

   ```sh
   python3 trabajo/comprobar.py practica > trabajo/antes.txt
   ```

2. Open `trabajo/antes.txt`. A row isn't a change: the same change can move several. Draw up a table on paper, with **one line per change**:

   | Column | What goes there |
   | --- | --- |
   | What changed | The file and the value. You have to open it: the command says what comes out different, not why |
   | Decision | From D1 to D13 |
   | Request | Its number, and the four questions from reading 2. If there is none, “none” |
   | Stays or goes back | What you decided |
   | Within reach | Who reaches what, today |

3. Look for the two pieces that come together. Which piece has an approved request? Which one doesn't? What did the request say that was reassuring, and why wasn't it enough?
4. **Number the ones that go back, in the order you will fix them**, with the reason for each place.

**To pick up again:** save the table.

## 5. Fix, and only then look at the answer (40 min)

1. Copy the folder `trabajo/practica/` and name the copy `practica-antes`. It is the cloud as it reached you.
2. **Fix** the files in `trabajo/practica/nube/`, in your order. What is insecure is fixed in its file.
3. What stays is updated in `decidido.json`: **only** the rows changed by a request that passed the four questions. In the change that brings two pieces together, close the one nobody requested. The one with a request can stay, with its row changed if it has one, or be reverted: write down which you chose.
4. **Predict** how many different rows will be left. Run everything again, and repeat until it says zero different and zero not checked:

   ```sh
   python3 trabajo/comprobar.py practica > trabajo/despues.txt
   ```

   That is your **report from after**.
5. Write in one sentence what you can state with that zero. Now you can open the answer:

   ```sh
   python3 nube.py respuesta practica
   ```

6. Compare change by change. For each one that **got past you**, or that you decided differently, write down why:
   - was there no row that looked at it?
   - did the row flag it, and you accepted a request that wasn't enough?
   - did you lump it together with another change?
7. At least one has no row: the answer says so. **First add the row** to `decidido.json`, with what the decision says, and run the command: it has to flag it. If you had already fixed that change because you saw it while reading, add the same row to `trabajo/practica-antes/decidido.json` and run `python3 trabajo/comprobar.py practica-antes`. The fields are named as in the files in `nube/`. A row in `accesos` is like this:

   ```json
   {
     "quien": "role/copias",
     "accion": "s3:DeleteObject",
     "recurso": "red-calafate-copias/2027-04-04.db",
     "espero": "rechazado"
   }
   ```

8. Fix what was missing and check everything:

   ```sh
   python3 trabajo/comprobar.py practica
   python3 revisar.py nube practica
   ```

   The second one looks at more than yours does: it also tests your cloud with the general block off and with other tags. If it says a rule still has to be closed, the block is covering it.

**To pick up again:** save `trabajo/`.

## 6. What happened, and what you can't look at (20 min)

**No help.**

1. Open `trabajo/practica/nube/eventos.json`. It has what the log recorded on 5 April: the configuration requests for the buckets, the account and the log, and what was done with the files of the buckets selected at that moment. Changes to identities, credentials and the container **aren't there**. `role/mantenimiento` also changes the log; its policy file has only the S3 permissions. Nor is what happened on another day. On paper:
   - For each change you fixed, is there an event that shows it? Write down the time and the session: the end of the `arn`. If there isn't one, write why it may be missing.
   - At 11:26:31, the agent asked to change the policy of the spreadsheets, `red-calafate-planillas`. Did it change it? Which field says so? Is it worth telling Celia?
   - Can it be said that nobody read the data that was left within reach? Look at which reads were being recorded and since when this file looks.
2. Write **one page** for Celia: what stays in the provider's hands. At least five lines. In each one, what the provider does, what you could look at, if anything, and what you would ask for. One has to be something that **seems** checked by the command and isn't.

**To pick up again:** save everything. **You can stop here.** Part 7 works better another day.

## 7. Another organization (50 min)

**No help, and no hints.** It is a rehearsal for the stage's evaluation: your notes, your command and the files. If many days have gone by, reread only “To take away”.

An invented youth orchestra hands you its cloud. It was checked in full on 1 March 2027 and today is 6 April.

```sh
python3 nube.py armar ensayo
```

Write down the time and hand yourself this:

1. the decisions that have no row in `decidido.json`, and the rows you added **before** running anything;
2. the ten requests, answered before comparing;
3. the report from before and the table of changes, in order;
4. the corrected cloud and the report from after;
5. the changes that got past you, with the reason.

We aren't telling you which command goes in each step. When you think you have finished:

```sh
python3 nube.py respuesta ensayo
python3 revisar.py nube ensayo
```

If you haven't finished after 50 minutes, stop, write down how far you got and go on later: that information is useful for the evaluation. To practise again, rename `trabajo/ensayo/` and build another.

**To pick up again:** save everything before opening the solution.
