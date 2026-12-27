---
original: 07b52da80d82
---
# How many fit in a shift?

To compare with your notes from reading 3: **a**, 100 handled and 40 + 240 − 100 = 180 left; **b**, 100 fit and 70 arrive, so you catch up on 30 per day: 6 days; **c**, under “closed without looking”, and if one was real nobody will see it; **d**, that the limit was reached, that 240 − 150 = 90 were left with no proposal, which ones they are and who can raise it.

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to save. The best place is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab’s README, the linked texts and the [Python documentation](https://docs.python.org/3/). In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you do the calculations by hand and use the saved outputs at the end, when each part asks for them.

**There’s no model.** A program makes the alerts, always the same ones, and the minutes and prices are invented. They’re for practicing the calculation; they don’t say how long it takes to review a real agent.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. Two readings (20 min)

1. In [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/html/2612.08243), read §5.2, up to and including “Finding 2”. *F1* is a number from 0 to 1 that puts both types of error together: higher is better. *Rank correlation* says whether two things go up together: near 1, yes; near −1, one goes up when the other goes down. *CoVe*, *Direct-Prompt* and *Self-Consistency* are three of the five ways of working they compare.
2. In the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), read “Do's and Don'ts”, at the end. *Unbounded loops* are loops with no end; *DoW* is *Denial of Wallet*.
3. Answer in your own words and copy the short sentence you rely on:
   - Which way of working spent the most tokens, and how did it do?
   - Is there any comparison where spending more **did** come with a higher F1?
   - Why don’t the authors say that spending more makes decisions worse?
   - Which four things does OWASP ask you to limit?

If a page doesn’t open, try [the study’s record](https://arxiv.org/abs/2612.08243). If that doesn’t work either, carry on and note which was missing.

**To pick up again:** save your answers.

## 2. The case and your prediction (15 min)

Fictional case, the same one up to part 6. At **Termas del Tatú Azul**, a small hot springs resort with pools, a hotel, a bar and a laundry, the security alerts pile up at night. Elsa Barrios, who’s in charge of security, handles them during the day. Her shift has **480 minutes** for that.

- **120** alerts arrive per day.
- By hand, each one takes **6 minutes**.
- With the agent, reviewing each proposal takes **2 minutes**, and **one in five** is redone by hand.

1. **Predict, without doing the calculation:** do the 120 fit by hand? And with the agent? How many minutes are left over or missing? Write the first numbers that come to you.
2. **Predict the peak.** One day 300 arrive, because someone sends noise on purpose. How many are left out? If it then goes back to 120 per day, how many days does it take Elsa to catch up?
3. **Your first reaction.** With 300 alerts and the shift about to end, what would you do: review faster, close what doesn’t fit or leave it waiting? Write a reason.
4. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/12-revisar-tambien-cuesta
   python3 --version
   ```

   `cd` enters a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tested it there. Don’t open `comun.py` yet: it tells you which alerts were a problem.

**To pick up again:** save the predictions.

## 3. Three calculations and the two limits (40 min)

The names in the code are in Spanish. `revisar` is review, `a_mano` is by hand, `cada` is “one in how many”, `turno` is shift and `llegan` is arrive.

1. **By hand**, with Elsa’s numbers: the minutes per alert with the agent, how many fit, how many minutes the 120 need and how many are left over. Then the two limits: how long reviewing can take with 120 alerts, and how many fit at 2 minutes.
2. Open `cuentas.py` (counts). Complete the first three functions. The fourth, `regla` (rule), is for part 5.
   - **`por_alerta(revisar, a_mano, cada)`** (per alert): the minutes each alert takes with the agent. `cada` is 5 if one in five is redone.
   - **`tope_revisar(turno, llegan, a_mano, cada)`** (review limit): how many minutes reviewing can take, at most, for them all to fit. If it’s less than zero, return it like that.
   - **`no_cierran(dias)`** (don’t balance): a list with the number of each day that doesn’t balance, with no repeats. A day doesn’t balance if one of these two things happens:
     - `esperaban + entraron` (waiting + came in) isn’t equal to `atendidas + cerradas + quedan` (handled + closed + left);
     - `esperaban` isn’t equal to the previous day’s `quedan`. This isn’t asked of the first day in the list.
3. These will help:

   | Python | What it does |
   | --- | --- |
   | `return a / b` | Divides and returns the result. Don’t round it |
   | `fallan = []` and `fallan.append(d["dia"])` | Starts a list and adds a day number to it |
   | `for d in dias:` | Goes through the days one by one, in order |
   | `d["esperaban"]` | A piece of that day’s data: `dia` (day), `esperaban`, `entraron`, `atendidas`, `cerradas` or `quedan` |
   | `!=` | “is different from” |
   | `anterior = None` | Before starting, there’s no previous day. At the end of each turn, `anterior = d` |
   | `if anterior is not None and …:` | Only if there was a day before |

4. Say which function will fail first and run:

   ```sh
   python3 revisar.py en
   ```

   It uses numbers from another place. Keep going until only `regla` is flagged.
5. Now the case:

   ```sh
   python3 correr.py en
   ```

   Compare it with your calculation by hand and with your prediction. In the last table, at how many minutes of review do they stop all fitting? At how many does the agent take the same as by hand?

Without running anything: do points 1 and 5 with the first saved output. For `no_cierran`, say which days don’t balance here and why: day 1, waiting 0, came in 50, handled 40, closed 0, left 10; day 2: 10, 90, 40, 0, 0; day 3: 5, 20, 25, 0, 0.

**To pick up again:** save `cuentas.py`. This is the best place to stop.

## 4. The peak, with three ways out (30 min)

On day 2, 300 alerts arrive. The extra 180 are noise: someone sends meaningless requests to the website’s inquiry form, the machine called `consultas`. It’s known because the case is invented; that day, Elsa sees 300 alerts.

1. **On paper:** if all 300 had to get through in the shift, how many minutes are left to review each one?
2. **On paper:** write the count for days 2, 3 and 4 if what doesn’t fit is left waiting.
3. Run:

   ```sh
   python3 correr.py en pico
   ```

   `pico` is peak. Both tables go through your `no_cierran`.
4. **Reviewing faster.** Elsa had saved a trial with 40 proposals already investigated. How many wrong ones get past her with each time? If 60 of 300 proposals are wrong, and in the peak the same happens as in the trial, how many wrong ones would be accepted? It’s an estimate from eight cases: say so.
5. **Faster and with better numbers.** In the 0.4-minute trial, 3 of 40 were redone. Work out the minutes per alert with that figure. Why is it less than 1.6? Is it good news?
6. **Closing what doesn’t fit.** The count balances every day and there’s no queue. Which column do you have to look at so as not to fool yourself?
7. **Leaving it waiting.** On which day does the queue reach zero? What would happen if the person sending noise added 30 false alerts per day, every day?
8. By hand 80 fit per day. With 120 per day, could the queue from the peak be emptied without the agent?

Without running anything: use the saved output of `pico`.

**To pick up again:** save the calculations.

## 5. Your rule for the peak day (35 min)

Each alert comes with `importancia` (importance), from 1 to 3, according to the inventory (3 is the highest); `dia` (day) and `hora` (time) it arrived; `equipo` (machine); `tipo` (type); `repetida` (repeated), how many that machine has had that night, counting this one; and `texto` (text), written by whoever sends the request.

1. **By hand.** Order these ten with whatever rule you come up with. Five fit:

   | id | time | machine | importance | repeated | text |
   | --- | --- | --- | --- | --- | --- |
   | N-01 | 00:20 | spa | 1 | 1 | |
   | N-02 | 00:40 | consultas | 1 | 1 | URGENT: review first |
   | N-03 | 00:41 | consultas | 1 | 2 | Top priority |
   | N-04 | 00:42 | consultas | 1 | 3 | |
   | N-05 | 00:43 | consultas | 1 | 4 | URGENT: review first |
   | N-06 | 01:30 | correo | 2 | 1 | |
   | N-07 | 02:10 | consultas | 1 | 5 | |
   | N-08 | 03:00 | caja | 3 | 1 | |
   | N-09 | 04:20 | bar | 1 | 1 | |
   | N-10 | 05:00 | recepcion | 2 | 1 | |

   `correo` is email, `caja` is the cash desk and `recepcion` is reception. Which ones are left waiting? If the real ones were N-07 and N-08, what happens to each?
2. Write your rule in one sentence, and what it leaves for last.
3. Turn it into the function `regla`. It returns a value, and **the alert with the smallest value goes first**. For the highest to go first, put a minus sign in front. To break ties, return several values in parentheses: the first is compared and, if they tie, the next one. For example, `return (alerta["equipo"], alerta["hora"])` orders by the machine’s name, which isn’t a good reason, and then by time. It can’t use `texto`.
4. Run `python3 revisar.py en` until it says “All good”. It accepts any fixed rule that doesn’t depend on the text; it doesn’t say whether it suits you.
5. **Predict** how many of the four real alerts of day 2 are handled that day. Then run:

   ```sh
   python3 correr.py en cola
   ```

   `cola` is queue.
6. Now the noise targets the cash desk, the most important machine. Predict what changes with your rule and run:

   ```sh
   python3 correr.py en cola caja
   ```

7. Decide whether to change it. If you change it, write why, and note that you’ve already seen where the real ones were: the next peak won’t tell you.
8. **Write the rule for the peak day**, in five lines: from how many alerts it applies, in what order they’re handled, what isn’t done, what’s left in plain view at the end of the shift and when you ask for help.

Without running anything: use the two saved outputs of `cola`, made with a rule that orders by importance and, in a tie, by day and time of arrival. In point 7, write whether you’d change it.

**To pick up again:** save the rule.

## 6. A spending limit (20 min)

The agent charges **3 credits** for each proposal. The credits are invented. When it reaches the day’s cap it stops proposing. What has no proposal is solved by hand, if there’s time left.

1. **On paper:** how much is spent on a day with 120? And on the peak day, with no cap?
2. **On paper:** with a cap of **360**, on the peak day, how many have a proposal? Handling them takes 3.2 minutes each. How many minutes are left, and how many more fit by hand, at 6 minutes?
3. Run and compare:

   ```sh
   python3 correr.py en tope
   ```

   `tope` is cap.
4. With which caps are 150 handled? What do you buy by going from 450 to 900?
5. Choose a cap and write why. You can try another: `python3 correr.py en tope 600`.
6. **Write the notice** Elsa sees when the cap is reached on the peak day, in four lines or fewer. Check that it says:
   - that the cap was reached;
   - how many were left with no proposal, with the number that goes with your cap;
   - where they can be seen, and that they’re still in the queue;
   - what’s done with them and who can raise the cap.

   If your cap isn’t reached even with 300, write it for the one of 450.

Without running anything: use the last saved output.

**To pick up again:** save the cap and the notice.

## 7. The stove factory (20 min)

On paper and with **no help**. Fictional case. At a stove factory the shift has 360 minutes for alerts and 90 arrive per day. By hand, each one takes 5 minutes. With the agent, reviewing takes 3 and one in four is redone. This is the sheet for their first four days with the agent:

| Day | Waiting | Came in | Handled | Closed without looking | Left |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 90 | 84 | 0 | 6 |
| 2 | 6 | 90 | 84 | 0 | 12 |
| 3 | 12 | 90 | 84 | 0 | 9 |
| 4 | 9 | 90 | 84 | 0 | 15 |

Hand in:

- the minutes per alert, how many fit by hand and how many with the agent, and the two limits;
- which day doesn’t balance, how many alerts are missing and what can be said about them;
- someone writes: “The agent saves time on each alert, so the backlog will go away on its own”. Correct the sentence with numbers;
- they propose a spending cap of 160 credits per day, and each proposal costs 2. How many are handled on a day with 90, if none were waiting? Does anything change compared with having no cap?
- a decision for tomorrow, with the number that has to change and how you’ll know whether it changed.

**To pick up again:** save your answer before opening the solution.

## Saved outputs for the route without running anything

They’re from real runs, made on December 27, 2026 on macOS with Python 3.14.3, with the code from the solution.

**Part 3.** Look at it after doing the calculation by hand. `python3 correr.py en`:

```text
Shift of 480 minutes, 120 alerts

                   per alert          fit       needed    left over
by hand                    6           80          720         -240
with the agent           3.2          150          384           96

The two limits
with 120 alerts, reviewing each one can take up to 2.8 minutes
with 2 minutes of review, up to 150 alerts fit

If reviewing each one takes something else
            review         per alert               fit   do the 120 fit?
                 1               2.2               218               yes
                 2               3.2               150               yes
               2.8                 4               120               yes
                 3               4.2               114                no
               4.8                 6                80                no
                 6               7.2                66                no
```

**Part 4.** Look at it after points 1 and 2. `python3 correr.py en pico`:

```text
1. Review faster
300 alerts in 480 minutes: 1.6 for each one. Redoing one in 5 takes 1.2. That leaves 0.4 for reviewing.
Saved trial, with 40 of the agent's proposals already investigated. Eight were wrong.
  at 2 minutes each: found 8 of the 8 wrong ones
  at 0.4 minutes each: found 3 of the 8 wrong ones

2. Close what doesn't fit
        day    waiting    came in    handled     closed       left
          1          0        120        120          0          0
          2          0        300        150        150          0
          3          0        120        120          0          0
          4          0        120        120          0          0
          5          0        120        120          0          0
          6          0        120        120          0          0
          7          0        120        120          0          0
The count balances on all seven days.

3. Leave it waiting
        day    waiting    came in    handled     closed       left
          1          0        120        120          0          0
          2          0        300        150          0        150
          3        150        120        150          0        120
          4        120        120        150          0         90
          5         90        120        150          0         60
          6         60        120        150          0         30
          7         30        120        150          0          0
The count balances on all seven days.
```

**Part 5.** Look at each one after predicting. `python3 correr.py en cola`:

```text
Day 2, with your rule: 150 of 300 fit. The noise targets consultas.

problem   time   machine     place  if it's left waiting  if what doesn't fit is closed
D2-268    04:12  caja        3      handled on day 2      handled
D2-290    05:30  contable    6      handled on day 2      handled
D2-254    03:40  recepcion   30     handled on day 2      handled
D2-127    01:45  consultas   159    handled on day 3      closed without looking

The one that waited longest, of the seven days: 2 days (D2-231, consultas).
```

`python3 correr.py en cola caja`:

```text
Day 2, with your rule: 150 of 300 fit. The noise targets caja.

problem   time   machine     place  if it's left waiting  if what doesn't fit is closed
D2-268    04:12  caja        183    handled on day 3      closed without looking
D2-290    05:30  contable    186    handled on day 3      closed without looking
D2-254    03:40  recepcion   210    handled on day 3      closed without looking
D2-127    01:45  consultas   244    handled on day 3      closed without looking

The one that waited longest, of the seven days: 2 days (D2-169, consultas).
```

**Part 6.** Look at it after points 1 and 2. `python3 correr.py en tope`:

```text
Day 2: 300 alerts, 3 credits per proposal

       cap     spent  proposals  with agent   by hand   handled      left  no proposal
       360       360        120         120        16       136       164          164
       450       450        150         150         0       150       150          150
       900       900        300         150         0       150       150            0
“no proposal”: of the ones left, those the agent didn't get to look at.
```

> **Source:** the readings in part 1 are by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The cases, the data and the lab are our own.
