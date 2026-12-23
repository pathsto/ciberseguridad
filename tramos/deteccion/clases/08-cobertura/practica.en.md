---
original: 99193871326d
---
# From six rules to fifty-five rows

The practice adds up to 180 minutes in six parts. You can stop after any of them: “To pick it up again” says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, manuals and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before you check**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else gets installed. If you can’t run it, do parts 1, 2, 5 and 6 with the saved outputs at the end, write the query for part 3 on paper and, in part 4, predict and compare with the solution. Next to each result write “read”, not “ran”.

All the data is made up. The programs read a local database: none of them uses the network or looks at your computer, and none tries a technique against anything.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. What the report says (25 min)

**Fictional case.** The Amancay Mobile Library (Biblioteca Rodante Amancay) lends books at one main site and from three bookmobiles. Irene Paz and Rocío Vera work in the office, and Tomás Luna maintains the servers. The front desks use a shared account, `mostrador`. The `copias` service backs up the servers, and `asistente-catalogo` is an AI agent that tidies catalogue records at Irene’s request. It is 10 December 2026. The latest report says: “We have 6 rules for 10 hypotheses: 60% coverage”.

1. Read [Measuring Detection Coverage](https://center-for-threat-informed-defense.github.io/summiting-the-pyramid/detection-ttv/detectioncoverage/). It’s one page. Answer in your own words and copy the short sentence you rely on:
   - What two things do you have to look at besides a rule existing?
   - What does it say is **not** the goal?
   - This class counts machines with data and with tests. Is that on the page, or does the class add it?
2. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; the folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/08-cobertura
   python3 --version
   python3 cobertura.py preparar
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar` (prepare) creates `trabajo/`, where you’ll write. On Windows, the command may be `py` instead of `python3`.
3. Look at the tables:

   ```sh
   python3 cobertura.py tabla hipotesis
   python3 cobertura.py tabla reglas
   python3 cobertura.py tabla alcance
   ```

   This is what each source records in this class:

   | Source | What it records |
   | --- | --- |
   | `ingresos` (logins) | Each login, each use of `sudo`, which runs a command with administrator permissions, and each change to an account’s groups |
   | `flujos` (network flows) | Who talked to whom on the network, and how much was sent |
   | `base` (database) | What is read and what is changed in the database |
   | `agente` (agent) | What `asistente-catalogo` does |

   In class 1, `base` recorded only the changes; here it also records what is read.

   Deleting the backups or turning `copias` off takes `sudo`: that’s why H10 is looked for in `ingresos`.

   The three tables are the hypotheses, the rules and the scope. The texts are in Spanish; this is what each hypothesis says and the source where it would leave a trace:

   | Hypothesis | Source | What would happen |
   | --- | --- | --- |
   | H01 | `ingresos` (logins and sudo) | someone uses an account that isn’t theirs |
   | H02 | `ingresos` | an ordinary account gets administration permissions |
   | H03 | `ingresos` | someone uses `mostrador` outside opening hours |
   | H04 | `flujos` (network flows) | a machine sends out far more than usual |
   | H05 | `flujos` | a machine goes round the others looking for services |
   | H06 | `base` (reads and changes in the database) | someone deletes debts or loans on their own account |
   | H07 | `base` | someone takes the full list of readers |
   | H08 | `agente` (the agent’s actions) | `asistente-catalogo` uses its permission outside the task |
   | H09 | `agente` | `asistente-catalogo` obeys an instruction from someone else’s text |
   | H10 | `ingresos` | someone deletes the backups or turns `copias` off |

   `alcance` has one row for each hypothesis and machine where it could happen. How many are there? That’s the number of rows your table will have.
4. How many of the ten hypotheses have at least one rule? Why can’t the report say 60%, even counting rules?
5. **The prediction.** Of all the rows, how many do you think will end up as `probada` (tested)? Write a number and why.

**To pick it up again:** save your answers to points 1, 4 and 5.

## 2. Fifteen rows by hand (35 min)

Don’t write the query yet.

1. Look at which logs arrived on 9 December, the day under review:

   ```sh
   python3 cobertura.py consulta senales.sql
   ```

   `consulta` (query) runs whatever file you give it. `filas` counts the signals that arrived, and `horas`, how many different hours they are from. There’s one machine where they don’t match. What happened? Which machines don’t appear in `ingresos`, and how did you know?
2. Look at the tests:

   ```sh
   python3 cobertura.py tabla pruebas
   ```

   `esperado` is what the rule should have done and `salio`, what it did: `avisa` is an alert and `no avisa`, no alert. If `forma` (way) is NULL, the test was a permitted case that resembles the one being looked for.
3. Open `trabajo/a-mano.csv` with a text editor. It has fifteen rows: those for H01, H06 and H08. Fill in the `estado` (state) column with one of these four, written like this. The checker also accepts the names in English from the first reading:

   ```text
   sin dato
   con dato y sin regla
   con regla sin probar
   probada
   ```

   Next to each row, in your notes, write what made you decide: the missing hour or the test number.
4. Mark the two rows you trust least and check:

   ```sh
   python3 revisar.py mano
   ```

   It says which rows to look at, not which state goes there.
5. For H01, write down the two counts: on how many machines in its scope it is tested and how many of its ways the rule saw in a test. The ways are in `python3 cobertura.py tabla formas`. For H01 they are `intentos` (fails several times and finally gets in), `a-la-primera` (gets in without failing, with a password already known) and `sesion-abierta` (uses the session someone else left open, without logging in). Predict which ones R1 raises an alert on, and run the rule over a trial of each:

   ```sh
   python3 cobertura.py ensayar
   ```

   The rule is in `R1.sql` and the trials are made-up rows in the `ensayo` table. Look at it with `python3 cobertura.py tabla ensayo`: why can’t R1 see the other two ways? Is it the same reason?

**To pick it up again:** save `trabajo/` and your two counts for H01.

## 3. The query that builds the table (45 min)

Write it in `trabajo/cobertura.sql`. It has to return three columns, in this order: `hipotesis`, `equipo` (machine) and `estado`, with one row for each row of `alcance`. No state is written by hand for a particular machine or hypothesis: it comes from the tables.

Go step by step and run each one with `python3 cobertura.py consulta trabajo/cobertura.sql`:

1. **The rows.** Join `alcance` with `hipotesis` to know which source each row needs. Count: are they the number you wrote down in part 1?
2. **The data.** Using `WITH`, build a list of the sources and machines that have a signal in 24 different hours of the period. The period comes from the `periodo` table. `HAVING`, which picks groups already formed, helps you keep the complete ones. Then, the first `WHEN`.
3. **The rule.** The second `WHEN`: is there any rule for that hypothesis?
4. **The test.** The third. The rule, the version running today and the machine have to match; an alert was expected and there was one.
5. Compare with your fifteen rows. If something doesn’t match, find out who was wrong: it may be the query or it may have been your table.

If you’re stuck for more than ten minutes on a step, go back to the query in the third reading and change one piece at a time.

Before you check, write down which part of your query you think might fail with other data:

```sh
python3 revisar.py consulta
```

It doesn’t look at how it’s written. It compares your table with another one built without SQL: with this data, without each machine’s logs and with twelve sets of random data. If it fails on the random data, it leaves it in `trabajo/otra.db`.

**To pick it up again:** save `trabajo/cobertura.sql`. This is a good place to stop.

## 4. Take a machine away (20 min)

1. **Predict**, without running anything: if `archivos` stops sending all of its logs, which rows change, from which state to which, and how many are left in `probada`?
2. Check it. `quitar` (remove) works on a copy:

   ```sh
   python3 cobertura.py quitar archivos
   ```

   What would the 60% report say after this change?
3. Now predict the same for `movil-3` and run `quitar movil-3`. Explain the result: is it the same fault as a table that counts rules?
4. Look at the summary, which uses your query:

   ```sh
   python3 cobertura.py resumen
   ```

   The first table counts states: `probada`, `sin probar` (untested rule), `sin regla` (data but no rule) and `sin dato` (no data). The second one says, for each way, on how many `probada` machines there was a test with an alert. Compare with your prediction from part 1.
5. Look at H02 in both tables. Its ways are `sudo` (runs something with sudo that its account wasn’t allowed to) and `grupo` (ends up added to the administrators’ group). What does the first table hide that the second one shows?
6. Write the replacement for “60% coverage” in three sentences at most. It has to say how many rows are tested and out of how many, something about the ways and something the table does **not** say.

**To pick it up again:** save your replacement.

## 5. Ten hours (30 min)

There are ten hours of work until the end of the month. Tomás estimated seven jobs, and each one closes or narrows a gap:

| Job | Hours | What it is |
| --- | --- | --- |
| T1 | 3 | Test R1 on `puesto-2`, `puesto-3` and `movil-1` |
| T2 | 4 | Get `movil-3` to send its logins |
| T3 | 5 | Write a rule for H07 and test it on `catalogo` |
| T4 | 5 | Get `respaldo` to send what is read and changed in its database |
| T5 | 7 | Write a rule for H09 and test it where the agent acts and its logs arrive |
| T6 | 4 | Write a rule for H10 and test it on the three servers |
| T7 | 6 | Write a rule for H01 `a-la-primera` and test it on the four machines where R1 is tested |

`respaldo` keeps a copy of the readers’ database: names, addresses and what each person read.

1. For each job, write down what harm there would be if that happens and nobody sees it, and whether the library would find out some other way. It’s a made-up case: where a fact is missing, write what you’re assuming.
2. **Choose two** that add up to ten hours or less, before you simulate anything. The other five are accepted.
3. Fill in `trabajo/decision.csv`. In `decision` goes `cerrar` (close) or `aceptar` (accept); the words in English work too. In `motivo` (reason), one sentence; if it has commas, put it in double quotes. In `revisar` (review), the day each accepted gap will be looked at again, like this: `2027-02-15`.
4. Check the form. The program counts hours and dates; it doesn’t judge your reasons:

   ```sh
   python3 revisar.py decision
   ```

5. **Predict** how many `probada` rows your choice adds. Then simulate it, with your two jobs instead of these:

   ```sh
   python3 cobertura.py simular T1 T6
   ```

   It shows how things would stand **if everything goes well**. It doesn’t prove that the new rules work.
6. Simulate T7 on its own too. Why does the first table change so little, and what really changed?
7. Read your five accepted gaps as if you were Rocío and hadn’t been there for the decision. Can each reason be argued with? Correct the worst one.

**To pick it up again:** save `decision.csv` and the output of your simulation.

## 6. The kite factory (25 min)

On paper and with **no help**. Fictional case.

A kite factory has five machines: `corte`, `costura`, `planos`, which keeps the designs, `caja` and `portatil`, which is taken to fairs. The lists are complete: there are no more rules, tests or logs than these. The two ways they wrote down for K1 are copying everything “all at once” or “little by little”.

| Hypothesis | Source | Where it could happen | Rule, with today’s version |
| --- | --- | --- | --- |
| K1: someone copies the plans to the outside | flows | all five | V1, version 3 |
| K2: someone changes the prices on their own account | database | `caja` | V2, version 1, and V3, version 1 |
| K3: the “facturas” service acts outside its hours | logins | `planos`, `caja` | None |

| Source | Different hours with a signal yesterday |
| --- | --- |
| flows | `corte` 24, `costura` 24, `planos` 24, `caja` 24, `portatil` 10 |
| database | `caja` 24 |
| logins | `planos` 24, `caja` 0 |

| Test | Rule | Machine | What was tested | Expected | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | V1, version 3 | `corte` | all at once | alert | alert |
| 2 | V1, version 3 | `costura` | a permitted case | no alert | no alert |
| 3 | V1, version 2 | `planos` | all at once | alert | alert |
| 4 | V1, version 3 | `planos` | little by little | alert | no alert |
| 5 | V1, version 3 | `caja` | all at once | alert | alert |
| 6 | V1, version 3 | `portatil` | all at once | alert | alert |
| 7 | V2, version 1 | `caja` | a price changed by hand | alert | alert |

Nobody wrote down what time each machine is turned on and off.

**A.** Build the coverage table: eight rows, with what decides each one.

**B.** For each sentence in this report, say whether it holds, whether it’s wrong or whether evidence is missing, and with which fact:

1. “Three rules for three hypotheses: none is left without a rule.”
2. “From `planos`, today’s rule raises an alert with either of the two ways of copying.”
3. “Test 2 showed that the rule raises an alert on `costura`.”
4. “On `caja`, today’s version raised an alert when everything was copied at once.”
5. “The 14 hours missing from `portatil` are the ones when it was turned off.”
6. “Yesterday ‘facturas’ didn’t act outside its hours on `caja`: there are no events.”

**C.** There are four hours. Testing V1 again on `planos` takes 1; on `costura`, 1; writing and testing a rule for K3 on `planos`, 4; finding out why `portatil` sends only some of the time, 3. What do you do? Write your reason and the note for **one** gap you accept.

**To pick it up again:** save the three answers before you open the solution.

## Saved outputs

These are real outputs from this lab, from 23 December 2026, with Python 3.14.3 and SQLite 3.53.4 on macOS. Its `probar.sh` checks that they come out the same on Ubuntu 24.04. The data is always the same, so they have to match on your machine too. The long tables, such as `pruebas` and `formas`, are in `datos.sql`, which you can read with any text editor.

**Outputs A.** `python3 cobertura.py consulta senales.sql`:

```text
fuente   | equipo   | filas | horas
-------- | -------- | ----- | -----
agente   | catalogo | 24    | 24
agente   | puesto-1 | 24    | 24
agente   | puesto-2 | 24    | 24
base     | catalogo | 24    | 24
flujos   | archivos | 24    | 24
flujos   | catalogo | 24    | 24
flujos   | puesto-1 | 24    | 24
flujos   | puesto-2 | 24    | 24
flujos   | puesto-3 | 24    | 24
flujos   | respaldo | 24    | 24
ingresos | archivos | 24    | 24
ingresos | catalogo | 24    | 24
ingresos | movil-1  | 24    | 24
ingresos | movil-2  | 24    | 23
ingresos | puesto-1 | 24    | 24
ingresos | puesto-2 | 24    | 24
ingresos | puesto-3 | 24    | 24
ingresos | respaldo | 24    | 24
(18 filas)
```

**Outputs B.** `python3 cobertura.py ensayar`:

```text
intentos        avisa     falla varias veces y al final entra
a-la-primera    no avisa  entra sin fallar, con una contraseña que ya conoce
sesion-abierta  no avisa  usa la sesión que otra persona dejó abierta, sin ingresar
```

**Outputs C.** `python3 cobertura.py simular T1 T6`:

```text
T1 (3 h): probar R1 en puesto-2, puesto-3 y movil-1
T6 (4 h): escribir una regla para H10 y probarla en los tres servidores
Son 7 horas de 10. Así quedaría si todo sale bien:
hipotesis | equipo   | antes                | ahora
--------- | -------- | -------------------- | -------
H01       | movil-1  | con regla sin probar | probada
H01       | puesto-2 | con regla sin probar | probada
H01       | puesto-3 | con regla sin probar | probada
H10       | archivos | con dato y sin regla | probada
H10       | catalogo | con dato y sin regla | probada
H10       | respaldo | con dato y sin regla | probada
(6 filas)
sin dato: 16 -> 16
con dato y sin regla: 15 -> 12
con regla sin probar: 12 -> 9
probada: 12 -> 18
H01 «intentos»: se veía en 4 de 9 equipos y ahora en 7.
H10 «borrar»: se veía en 0 de 3 equipos y ahora en 3.
```
