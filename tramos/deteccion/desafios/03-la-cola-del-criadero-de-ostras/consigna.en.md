---
original: ba88387ed128
---

At an oyster farm, 26 alerts went off in three days, and whoever handles them no longer looks at them. You add context to them, group them into cases, put them in order and decide what each rule does so that nobody gets more than two per shift. Then you check that the four cases that mattered were not lost.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 1 uses class 9, and parts 3 and 4 use class 11. They are to go deeper: you can skip them. Do part 2, which is the one for objective 2, taking the facts about the machine and the changes from the papers in the case.
-->

- **What you download.** Four files. **Do not open `despues.csv` until part 3:** it tells what was known a week later.<!-- con-niveles  For the essential version, `alertas.csv` and `papeles.en.txt` are enough.-->
- **Help allowed: documentation.** The class readings and the [Python](https://docs.python.org/3/howto/sorting.html) documentation are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper, in a spreadsheet or with Python 3.9 or later. There is nothing to install.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. Casilda, Evaristo and Wanda work at the farm, with the accounts `casilda`, `evaristo` and `wanda`. There are three programs: `respaldo` (backup), which sends each night’s backup; `control`, which watches the water pumps, and `vendedor` (seller), an AI agent that loads the prices and answers customers. The oyster tanks need moving water all the time.

We look at three days: from September 6, 2027 at 08:00 to September 9 at 08:00. All times are in UTC, and the farm uses that same time. There are six shifts: the day one runs from 08:00 to 20:00 and the night one, from 20:00 to 08:00. The time at which a shift starts belongs to that shift.

There are four machines: `piletas` (tanks), `ventas` (sales), `oficina` (office) and `camara` (cold room). There are six rules, with their names in Spanish:

| Rule | Alerts when |
| --- | --- |
| `bomba-muda` (silent pump) | A pump does not answer. It goes off again every 20 minutes for as long as that lasts |
| `fuera-de-hora` (out of hours) | Someone signs in to a machine between 20:00 and 08:00 |
| `envio-grande` (large upload) | A machine sends more than 500 MB to an internet address |
| `direccion-señalada` (flagged address) | A machine connects to an address that is on the flagged list. It does not check whether it has expired |
| `cambio-de-precios` (price change) | An account changes more than 10 prices in 5 minutes |
| `admin-nuevo` (new admin) | An administrator account is created |

**The files.** Download them into the same folder, from here or from “Working files”, further up:

- [`alertas.csv`](alertas.csv) (alerts): all 26, from A01 to A26, in Spanish. The columns are the id, the time, the rule, the severity (`gravedad`: `baja` low, `media` medium, `alta` high), the identity, the machine and the detail. The tool set the severity. In the details, `cambió 38 precios` is “changed 38 prices”, and `todos a 1`, “all to 1”; `conexión con` is “connection to”; `ingreso correcto`, “successful sign-in”; `la bomba 2 no contesta`, “pump 2 does not answer”; `900 MB a`, “900 MB to”, and `se creó la cuenta administradora`, “the administrator account … was created”. `sin dato` is “no data”.
- [`papeles.en.txt`](papeles.en.txt) (papers): the inventory (N), the planned changes (C) and the flagged addresses (L).
- [`despues.csv`](despues.csv) (afterwards): what was known a week later. **Do not open it until part 3.**
- [`repasar.py`](repasar.py) (go over again): it runs through the three days again with your decisions. You use it in part 3.

## What to do

**1. The context.** For **A01, A02, A05, A15, A16, A18, A23 and A24**, fill in a table with:

- the owner and the importance of the machine;
- whether a planned change explains it. If there is one that looks like it and does not explain it, say which one and why;
- whether the flagged list says anything about the address, when the alert has one.

Each fact goes with the row it comes from and with the date it was written down; if the row is repeated, once is enough. For a change that does not explain the alert, or an expired row on the list, the row and the reason are enough. It is the fact that was valid **at the time of the alert**. What is not there is written as “no data”.

**2. The cases and their order.**

- **Group them.** Two alerts go in the same case if they have the same identity, and it is known which one, the same machine and up to 20 minutes since the previous one in that case. Exactly 20 is included. Write how many cases come out of the 26 and which ones have more than one alert.
- **Put in order the eleven cases** that start from September 7 at 20:00. First write your criterion: which factors you look at, which values each one can take, how much it weighs and how ties are broken. It has to take into account what is at stake, how firm the evidence is and whether waiting makes things worse. Then give the values for each case, its score and the order.
- **Move one weight** by one point and write down what changes among the first five.

The order has to meet four conditions:

1. Someone else, with your criterion and your values, reaches the same order.
2. It does not depend on the severity the tool set or on how many alerts the case has.
3. A missing fact can be seen and does not count as the lowest value.
4. A case that a planned change explains completely goes after the others. And one that shows something **done** with no explanation, on a machine of high importance, does not come below one that only has a **hint** of a problem. Connecting to a flagged address is only a hint.

**3. What each rule does.** The limit is **two interruptions per shift**.

- **Today’s load.** If all 26 interrupt, how many were there in each shift? What is the average and what does it hide?
- **Your decisions.** For each of the six rules, choose:
  - **the alert (`aviso`):** `interrumpir` (interrupt); `horario` (working hours), which sends it to a list that someone reads every day at 10:00 and at 17:00; or `retirar` (retire);
  - **whether it groups (`agrupa`):** when it groups (`sí`), only the first alert of that rule, with the same identity and the same machine, goes off in each shift. Otherwise, `no`;
  - **whether you fix it (`calla`, silences):** a condition that silences something allowed or that is no longer valid. Write it in words, tightly bounded, and note which alerts it silences.
- **Save them** in `decisiones.csv`, with one row per rule. The headers and a sample row, which is not an answer:

  ```text
  regla,aviso,agrupa,calla
  direccion-señalada,interrumpir,no,A02 A03
  ```

- **Only then open `despues.csv`.** It has the four real cases and the time by which each one had to be seen. The column `que_fue` says what each one was, in Spanish. The words are translated under “If you get stuck”, so that you do not read them too soon. Run `python3 repasar.py decisiones.csv` or do the count by hand. No shift can go over two, and the four cases have to be seen in time. **If it does not work, fix it** and write down what you changed and why. The program prints in Spanish: `día` is day and `noche`, night; `bien`, fine; `PASA EL LÍMITE`, over the limit; `se ve el … a las`, seen on … at; `a tiempo`, in time; `TARDE`, late, and `SE PIERDE: ningún aviso`, lost: no alert.

**4. The signature.** For each rule that changes, even if it only groups:

- the reason, a person responsible, by name, and a review date, before the end of October 2027;
- what stops being seen, or what is seen later.

At the end, in a few lines: two things that going over the three days again does **not** prove, and what you would count in a month to know whether the change worked. The time it takes to close an alert is not valid: explain why.

## What you hand in

A single text with the four parts. For part 3, the six rows of `decisiones.csv` and the conditions in words.<!-- con-niveles  In the essential version, only part 2.-->

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the context, the cases, one possible order, three sets of decisions, two that work and one that does not, and one possible signature.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as this page, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A fact:** find its row in `papeles.en.txt` and see whether it was valid at the time of the alert.
   - **Your order:** do one score again and look for a pair of cases that breaks any of the four conditions.
   - **Your decisions:** run `repasar.py`, or do the busiest shift by hand.
   - **A fix:** look for an alert that would be silenced and should not be.
   - **Your signature:** for each rule that changes, mark the sentence that says what is lost.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one specific fact of each.<!-- con-niveles  In the essential version, only objective 2 counts.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste your four parts in a single message, without personal data.<!-- con-niveles  In the essential version, only part 2.-->
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can miscount a shift, prefer its own order or call something achieved when it is not. Do not believe it without looking:

- **If it disputes a fact,** ask for the row in `papeles.en.txt` and look at the dates.
- **If it does not like your order,** ask which of the four conditions it breaks and with which pair of cases.
- **If it says a shift goes over or a case arrives late,** run `repasar.py`. What comes out there is what counts.
- **If it says a fix silences too much,** ask for an alert that would be silenced and should not be.
- **If it says “achieved”,** check one fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **A machine has two owners.** Look at which one was valid at the time of the alert. Go back to [reading 1 of class 9](../../clases/09-enriquecer/lectura-1.en.md).
- **A planned change matches the time.** Look at the machine, the account and what was done too. Go back to [reading 2 of class 9](../../clases/09-enriquecer/lectura-2.en.md).
- **You do not know which weight to use.** Choose one, write it down and carry on. What matters is that it can be discussed. Go back to [reading 2 of class 10](../../clases/10-cola-de-casos/lectura-2.en.md).
- **A shift still goes over.** Look at which ids go off there and ask yourself about them one at a time: does it repeat a cause, is it something allowed or can it wait? Go back to [reading 2 of class 11](../../clases/11-turnos-y-alertas/lectura-2.en.md).
- **A real case gets lost.** Find which decision silenced it: it can be a fix, or another similar alert that had already gone off in that shift. In `despues.csv`, `se rompió` is “broke”; `se quedaban sin agua`, “were running out of water”; `mandó afuera`, “sent out”; `siguió una orden`, “followed an order”, and `volver a entrar`, “get back in”.
- **`repasar.py` says `Falta la regla`, a rule is missing.** The names are the same as in the table, with the `ñ`, and the file is saved as UTF-8.
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the alerts and the papers are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
