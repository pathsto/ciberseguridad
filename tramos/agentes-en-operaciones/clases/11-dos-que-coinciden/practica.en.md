---
original: 0c98f7375b94
---
# How many get past all three?

To compare with your notes from reading 3: **a**, 8 let through and 9 + 7 − 3 = 13 needless; **b**, 10 + 10 − 8 = 12 let through and 3 needless; **c**, the first one meets it, because in the second 12 get through; **d**, what both read in those 8 and what was in the records that didn’t reach them.
# How many get past all three?
The practice adds up to 170 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to save. The best place is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab’s README, the linked studies and the [Python documentation](https://docs.python.org/3/). In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do the counts by hand and use the saved outputs at the end, when each part asks for them.

**There’s no model.** The reviewers’ decisions are invented and stored in a file. They’re for practicing the count; they don’t say how much real models coincide.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. Two readings (25 min)

1. In [Correlated Errors in Large Language Models](https://arxiv.org/html/2506.07962), read the abstract, the start of §3.2, up to “Sources of model correlation”, and all of §6. *To err* is to be wrong; *agreement rate*, what share of the time they coincide; a *leaderboard*, a table that ranks models by score. *Helm* and *HuggingFace* are the two sets of questions.
2. In [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/html/2612.08243), read §5.4. The *union* is putting together what each configuration found; *shared misses*, the attacks that got past all of them; *deployable*, ready to use.
3. Answer in your own words and copy the short sentence you rely on:
   - The 60% in the first study: which questions is it calculated on?
   - What did they find in the most accurate models?
   - In the second, how many attacks got past all five configurations of GPT-4.1 on *russellmitchell*? Why do the authors make clear that the union isn’t ready to use?
   - Why can both results be true at once?

If a page doesn’t open, try the record: [the first one’s](https://arxiv.org/abs/2506.07962) or [the second one’s](https://arxiv.org/abs/2612.08243). If that doesn’t work either, carry on and note which was missing.

**To pick up again:** save your answers.

## 2. The case, the calculation and your prediction (20 min)

Fictional case, the same one up to part 6. At **Termas del Tatú Azul**, a small hot springs resort with pools, a hotel, a bar and a laundry, a program gives a warning when a sign-in to an email account looks odd. Elsa Barrios, who’s in charge of security, gathered 400 of those sign-ins, already investigated: in 200 someone from outside was using the account and in 200 nothing was wrong.

Today an automatic reviewer, `r1`, reads a summary of each sign-in and answers `escalar` (escalate) or `cerrar` (close). So as not to depend on just one, they tried two more, `r2` and `r3`. All three use models from different companies. **Each one lets 20 of the 200 problems through.** One escalating is enough for Elsa to investigate.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/11-dos-que-coinciden
   python3 --version
   ```

   `cd` enters a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tested it there. Don’t open `casos.csv` (cases) yet.
2. **The calculation, on paper.** If the failures were independent, how many of the 200 problems would `r1` and `r2` both let through? And all three at once?
3. **Your prediction.** How many do you think got past all three? It can be different from the calculation. Write a number and a reason.
4. **Your criterion** for choosing **one** second look to go with `r1`, on these 400 cases: how many problems you accept getting through at most, and how many needless escalations can be handled at most, counting those of `r1`. Investigating a needless one takes 20 minutes, and there are ten hours for that. There’s no single criterion. Write it now and don’t change it after seeing the numbers.

**To pick up again:** save the calculations, the prediction and the criterion.

## 3. Three counts (35 min)

These twelve cases are from another invented place, a snail farm, with three reviewers: `x`, `y` and `z`. The words are the ones in the data: `si` is yes, `cerrar` is close and `escalar` is escalate.

| id | problema (problem) | x | y | z |
| --- | --- | --- | --- | --- |
| C-01 | si | cerrar | cerrar | cerrar |
| C-02 | no | cerrar | cerrar | escalar |
| C-03 | si | cerrar | cerrar | escalar |
| C-04 | si | escalar | escalar | cerrar |
| C-05 | no | escalar | cerrar | cerrar |
| C-06 | si | cerrar | escalar | cerrar |
| C-07 | si | escalar | escalar | escalar |
| C-08 | no | escalar | escalar | cerrar |
| C-09 | si | cerrar | escalar | escalar |
| C-10 | si | escalar | escalar | cerrar |
| C-11 | no | cerrar | cerrar | cerrar |
| C-12 | si | escalar | escalar | escalar |

1. **By hand**, for `x` and `y`: the ids each one lets through, the ones both let through, how many they’d both let through with independent failures, and the ids they escalate needlessly if one is enough. Can you say from these twelve that they fail together?
2. Open `cuentas.py` (counts). It has three functions to complete. `revisores` (reviewers) is a list of names, with one, two or more:
   - **`dejan_pasar(casos, revisores)`** (let through): the ids of the problems that **all** of them closed;
   - **`de_mas(casos, revisores)`** (needless): the ids of the cases with no problem that **at least one** escalated;
   - **`por_separado(casos, revisores)`** (separately): how many problems all of them would let through at once with independent failures, without rounding.
3. These will help:

   | Python | What it does |
   | --- | --- |
   | `for caso in casos:` | Goes through the cases one at a time |
   | `caso["problema"] == "si"` | Is it a problem? With no accent |
   | `for revisor in revisores:` | Goes through the names |
   | `caso[revisor]` | What it answered: `"escalar"` or `"cerrar"`. `revisor` has no quotation marks, because it’s a variable |
   | `ids = []` and `ids.append(caso["id"])` | Starts a list and adds an id to it |
   | `len(dejan_pasar(casos, [revisor]))` | How many a single one lets through |

   For “all”, start with `todos = True` before going through the reviewers and change it to `False` if any of them escalated. For “at least one”, the other way round.
4. Say which function will fail first and run:

   ```sh
   python3 revisar.py en
   ```

   It uses the twelve cases in the table. Keep going until it says “All good”.

Without running anything: do point 1 and repeat it with all three reviewers.

**To pick up again:** save `cuentas.py`. This is the best place to stop.

## 4. Counting the three (15 min)

1. Read your prediction again and run:

   ```sh
   python3 correr.py en
   ```

   The first table shows each one alone; the second, the ones you chose together. “Separately” is the calculation with independent failures.
2. Check that each reviewer lets 20 through and finds 180.
3. How many got past all three? Compare it with your prediction and with the calculation on paper.
4. With `r1` alone 20 got through. How many of those 20 did `r2` and `r3` find? How many needless escalations did they add?

Without running anything: use the first saved output.

**To pick up again:** save the output.

## 5. Looking for the cause (25 min)

1. Before looking, write two things that three models from different companies could share.
2. Look at the problems that got past all three, just as they read them:

   ```sh
   python3 correr.py en compartidos
   ```

   *Failures* is how many times the password was wrong before getting in; *machine* and *place* say whether they had already been used with that account. With only this, would you have escalated any?
3. Now the same ones, with the original records:

   ```sh
   python3 correr.py en compartidos registros
   ```

   What’s here that wasn’t in the summary? *Forwarding* means that, after that sign-in, someone set up the account to send a copy of each email to an outside address.
4. Compare with the rest of the cases:

   ```sh
   python3 correr.py en campos
   ```

   Two questions: if other problems also had forwarding, why didn’t they get past all three? Is seeing a forwarding enough to know there’s a problem?
5. Write your suspicion in one sentence, and what you’d change to test it without touching anything else.

Without running anything: use the three saved outputs, one at a time and in order.

**To pick up again:** save the suspicion.

## 6. Changing one thing at a time, and deciding (30 min)

They tried three second looks on the same 400 cases. Each one, alone, lets 20 through:

| Name | What it is | What it reads |
| --- | --- | --- |
| `r4` | A model from a fourth company | The same summary |
| `registros` (records) | **The same model as `r1`** | The original records |
| `regla` (rule) | No model: it escalates if there’s forwarding or if there were 8 or more failures | The original records |

1. Compared with `r1`, what changes in each? In which does a single thing change?
2. **Predict** how many `r1` and each one would let through together. Put them in order from fewest to most.
3. Run:

   ```sh
   python3 correr.py en sumar
   ```

4. Does your suspicion from part 5 hold? Say which lines you compare and why.
5. Turn the needless escalations into hours, at 20 minutes each. How many hours does each second look add to those of `r1` alone?
6. **Decide** with your criterion from part 2: which one you add, or none. Write it in four lines: what you choose, with which two numbers, what it leaves uncovered and what result would make you change.
7. In these 400 cases, half are a problem. In everyday work there are far fewer. If 2000 harmless sign-ins similar to these 200 arrived, how many needless escalations would your choice give? Do they fit in your hours? What would you do?

If you want to try other combinations, name them: `python3 correr.py en r1 registros regla`.

Without running anything: use the last saved output.

**To pick up again:** save the decision.

## 7. The bookbindery (20 min)

On paper and with **no help**. Fictional case. A bookbindery has 50 problems (E-01 to E-50) and 40 harmless warnings (N-01 to N-40), already investigated. Its reviewer, **K**, is paid for the whole year and stays. They can add **one** to it, and one escalating is enough:

- **L** uses the same model as K and reads the door records.
- **M** is from another company and reads the same spreadsheet as K.

| | Problems it lets through | Escalates needlessly |
| --- | --- | --- |
| **K** | E-04, 09, 13, 17, 22, 28, 31, 36, 42, 47 | N-05, 12, 23, 31 |
| **L** | E-02, 09, 11, 19, 25, 28, 33, 39, 44, 50 | N-03, 12, 18, 23, 29, 35 |
| **M** | E-09, 17, 28, 36, 47 | N-08 |

The criterion, written beforehand: “at most 3 problems let through and at most 10 needless escalations”.

Submit:

- for K with L and for K with M: how many they’d let through together with independent failures, how many they do let through and how many needless escalations there are;
- which one they add, and which line of the criterion leaves the other out;
- why M, which alone lets through half as many as K, adds so little;
- someone writes: “K and L let through together exactly what was expected: it’s proven that their failures are independent”. Correct the sentence;
- a test to find out why K and M fail together, changing a single thing;
- what numbers K and L would give if both were needed to escalate.

**To pick up again:** save your answer before opening the solution.

## Saved outputs for the route without running anything

They’re from real runs, done on December 27, 2026 on macOS with Python 3.14.3, with the counts from the solution.

**Part 4.** `python3 correr.py en`:

```text
400 cases: 200 with a problem and 200 with no problem

                lets through         finds      needless
r1                        20           180            12
r2                        20           180            10
r3                        20           180            14

Together, if one escalating is enough
                   let through     separately    needless
r1 + r2                     15            2.0          17
r1 + r3                     14            2.0          21
r2 + r3                     15            2.0          20
r1 + r2 + r3                14            0.2          24
“separately”: how many they'd all let through at once if their failures were independent.
```

**Part 5.** `python3 correr.py en compartidos`:

```text
400 cases: 200 with a problem and 200 with no problem

The 14 problems r1, r2 and r3 let through, with the summary they read
  id     account        time           failures       machine        place
  S-020  spa            01:43          0              known          usual
  S-021  lavadero       04:28          0              known          usual
  S-039  eventos        16:11          0              known          usual
  S-124  mantenimiento  10:42          0              known          usual
  S-144  mantenimiento  05:17          2              known          usual
  S-256  contable       06:08          0              known          usual
  S-299  spa            18:29          2              known          usual
  S-313  lavadero       11:48          0              known          usual
  S-315  recepcion      03:30          0              known          usual
  S-340  bar            11:28          2              known          usual
  S-344  caja           14:09          2              known          usual
  S-351  compras        15:18          0              known          usual
  S-372  bar            00:28          1              known          usual
  S-374  bar            19:45          0              known          usual
```

Look at this one after answering point 2. `python3 correr.py en compartidos registros`:

```text
400 cases: 200 with a problem and 200 with no problem

The 14 problems r1, r2 and r3 let through, with the original records
  id     account        time           failures       machine        place          forwarding
  S-020  spa            01:43          0              known          usual          yes
  S-021  lavadero       04:28          0              known          usual          yes
  S-039  eventos        16:11          0              known          usual          yes
  S-124  mantenimiento  10:42          0              known          usual          yes
  S-144  mantenimiento  05:17          2              known          usual          yes
  S-256  contable       06:08          0              known          usual          yes
  S-299  spa            18:29          2              known          usual          yes
  S-313  lavadero       11:48          0              known          usual          yes
  S-315  recepcion      03:30          0              known          usual          yes
  S-340  bar            11:28          2              known          usual          yes
  S-344  caja           14:09          2              known          usual          yes
  S-351  compras        15:18          0              known          usual          yes
  S-372  bar            00:28          1              known          usual          yes
  S-374  bar            19:45          0              known          usual          yes
```

`python3 correr.py en campos`:

```text
400 cases: 200 with a problem and 200 with no problem

How many cases have each sign
                                 the 14 let   the other 186    the 200 with
                                    through  with a problem      no problem
5 or more failures                        0             147              19
new machine                               0             131              37
another place                             0             128              32
none of those three                      14               0             124
forwarding elsewhere                     14             112              24
```

**Part 6.** Look at it after predicting. `python3 correr.py en sumar`:

```text
400 cases: 200 with a problem and 200 with no problem

r1 alone, and r1 with each second look, if one escalating is enough
                   let through     separately    needless
r1 alone                    20           20.0          12
r1 + r4                     15            2.0          19
r1 + registros               3            2.0          20
r1 + regla                   2            2.0          41
“separately”: how many they'd all let through at once if their failures were independent.
```

> **Source:** the readings in part 1 are by Kim, Garg, Peng and Garg, and by Tsegai and Gao, both [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cases, the data and the lab are our own.
