---
original: 4b42f10f2ad8
---
# Choose what to defend at La Percha Andariega

**Help allowed: documentation** in parts 1 to 7: the phase’s texts, the two case sheets, your papers from phase 1, the linked guides and the official site of the law you chose. They’re for looking up what something says, not for being given the scenarios or the plan ready-made. In part 8, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The practice adds up to 380 minutes in eight parts and doesn’t fit in one session. The best place to stop is after part 4, with the scenarios ready and before building the plan.

The case is fictional. **The authorisation in the case sheet covers only your copy, on your computer.** This phase hardly uses the systems: it’s decided on paper. Don’t fix anything yet.

## 1. Read the two guides (40 min)

**OWASP’s threat modeling guide, in English.** Open [the page](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) and read “Addressing Each Question”. You can skip the cloud part.

1. What are the four questions? Which one did you already answer in phase 1?
2. Which four responses does it suggest for a threat? What does it say about transferring the risk?
3. In “Review and Validation”, which question about the chosen measures is like “which test should fail today”?

**NIST’s Cybersecurity Framework 2.0.** It’s available [in English](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) and [in Spanish](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf). Read only §3.1, “CSF Profiles”.

4. What does the current profile describe and what does the target profile describe?
5. What is done in step 4? Which of your papers from phase 1 is a part of the current profile?

**If something doesn’t open**, go on to part 2: the readings are enough. Note which questions were left unanswered.

**To pick up again:** save the answers.

## 2. Set up the files (25 min)

You need the `proyecto` folder from phase 1, with your copy in `percha` and your papers in `etapa-1`.

1. From `proyecto`, copy the templates and this phase’s case sheet, and save the starting point:

   ```sh
   cp -R ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/plantillas/en etapa-2
   cp ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ficha.en.md etapa-2
   git add .
   git commit -m "Etapa 2: plantillas"
   ```

2. Read the whole of `etapa-2/ficha.en.md`. It has the 40 hours, the cost of twelve measures and of the agent’s limits, Olga’s three lines and what the team told you.
3. In `etapa-1`, look for the rows with an asterisk in `accesos.csv`, the arrows that cross a boundary and `no-se-sabe.md`. Your scenarios come from there.

**If something fails:**

- `cannot stat` or `No such file or directory`: if the lab folder is missing, bring in what’s new with `git -C ../ciberseguridad pull`. If it was already there, check with `pwd` that you’re in `proyecto`.
- **You don’t have `percha`.** Build it with the command in part 2 of phase 1.
- **You didn’t do phase 1.** Do at least its access table: without evidence, the scenarios remain guesses.

**To pick up again:** the commit with the templates is saved.

## 3. Six scenarios (90 min)

Fill in `etapa-2/escenarios.csv` with six scenarios or more, one per line. If a text has commas, it goes in double quotes; you can also open it with a spreadsheet.

| Column | What goes in it |
| --- | --- |
| `id` | A short name, with no spaces: `E1`, `E2`… |
| `condicion` | The condition: `outside-text`, `mistake`, `supplier`, `people` or `-` |
| `causa` | Cause: what makes it possible today |
| `que_pasa` | What happens: the event that would be seen |
| `a_quien` | Who is harmed |
| `evidencia` | Evidence: a file from `etapa-1` or from `percha`, or `etapa-2/ficha.en.md`, a colon and what to look at there |
| `veces_min`, `veces_max` | How many times a year. Filled in in part 4 |
| `horas_min`, `horas_max` | How many hours of work each time. In part 4 |
| `supuesto` | The assumption that, if false, would move the range most. In part 4 |
| `nivel` | Level: `high`, `medium` or `low`. In part 4 |

1. Between them they have to meet these four conditions:
   - `outside-text`: it starts with someone else’s text that the agent reads;
   - `mistake`: it happens without anyone meaning harm;
   - `supplier`: it depends on an outside company;
   - `people`: it affects people’s data.

   One scenario can meet more than one: write both, separated by a space. Six scenarios are still six.

2. Start with this one, half done. Copy it and fill in what is missing:

   ```text
   E1,outside-text,The agent cancels whichever booking it is told to and doesn’t check which group the message is from,…,…,accesos.csv: …
   ```

   Which event would be seen? Who is harmed: the group that wrote or the other one?

3. Write the others. For each one, ask yourself three questions:
   - **Does the evidence show that it’s possible today?** “The case sheet says so” is enough to know there is a supplier. It isn’t enough to say that an account can do something.
   - **Is it different from the others?** If it shares cause and harm with another, merge them.
   - **Did you write it as possible or as if it had happened?** Nobody checked that it happened.

4. Look again at those with no attacker. If there’s only one, think about the disk, the backups, what happens when a person is away.

**How far to go.** If you need to repeat a test to complete a piece of evidence, use the accounts and requests from phase 1, on your copy. Don’t look for new flaws: that has its own phase.

**To pick up again:** save the file. The number columns can stay empty.

## 4. Ranges, assumptions and level (40 min)

1. **First, the lines.** Read again on the case sheet the three things Olga can’t allow. Write, without looking at numbers, which of your scenarios could cross one.
2. Fill in the ranges with “What the team told you”. Once every five years is `0.2` or `1/5`. If nobody counted the times, use a wide range and say so in `supuesto`: a maximum of 0 would say it can’t happen.
3. Fill in `supuesto`. It has to be something someone could prove false.
4. **Prediction:** note which scenario you think will come first. Then, from `proyecto`:

   ```sh
   python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2
   ```

   It multiplies the minimums and the maximums, and sorts by the upper end. The output is in Spanish: “Horas de trabajo por año” is hours of work a year, and “de 2 a 36” is from 2 to 36. Which scenarios overlap with the first one? Which harm doesn’t appear in that list?

   | If you see | This is happening |
   | --- | --- |
   | `le falta la columna` | A column title in `escenarios.csv` was deleted or changed |
   | `hay más celdas que columnas` or `en supuesto hay un número` | There are more cells than columns, or a number in `supuesto`: a text or a number has a comma and no double quotes |
   | `tienen que ser números` | There’s an empty cell, a text or a minimum greater than the maximum. A number with a comma goes in quotes: `"0,5"` |

5. Fill in `nivel` with the case sheet’s criterion. A scenario of few hours can be high.

**To pick up again:** save with `git add .` and `git commit -m "Etapa 2: escenarios"`. It’s the best place to stop.

## 5. The law (45 min)

In phase 1 you chose a country and wrote down its data protection law.

1. Open the official text. Search the page, with Ctrl and F, for these words or their equivalents in its language: “security”, “measures”, “breach” or “violation”, “communicate” or “notify”, “deadline” and “processor”, usually whoever handles the data on someone else’s behalf, such as a provider.
2. Copy the article number and summarise in your own words **one** obligation that affects one of your scenarios. Also check who the law applies to: it’s usually in the first articles.
3. Ask yourself: **does it change the order?** It can raise a scenario that costs few hours, or set a deadline that couldn’t be met today.
4. Write it in part 3 of `etapa-2/plan.md`: the link, the article, the date you read it and what it changes, or why it changes nothing.

**If you don’t find any:** after 30 minutes, stop. Write which sites and which laws you consulted, with their links. That counts too. If the law refers to a regulation, note it as something still to be read.

**To pick up again:** save `plan.md`.

## 6. The 40-hour plan (75 min)

1. **Prediction:** without adding up, note the three measures you would do first.
2. Next to each measure on the case sheet, write which of your scenarios it answers. Those that answer none don’t go in, unless you discover a scenario you were missing.
3. Build the plan in `etapa-2/plan.csv`. It has to meet all of this:
   - it adds up to 40 hours or fewer;
   - `limites-agente` is there, with its 12 hours;
   - it has at least six defences, from four of the five groups: they’re the ones you’ll apply in phase 3;
   - each one answers a scenario.

   | Column | What goes in it |
   | --- | --- |
   | `medida` | The measure: its name on the case sheet, as is |
   | `grupo` and `horas` | The group and the hours on the case sheet |
   | `responde` | The `id` of one or more scenarios it answers, separated by a space |
   | `prueba` | The test. Filled in in part 7 |

   **The network** is tested in phase 3 on a virtual machine of your own, a simulated computer inside yours. If you can’t use one, choose the six from the other four groups.

   **A measure of your own** gets its own name. Justify its cost in part 4 of `plan.md` by comparing it with one on the case sheet. If you add none, write “None”.

4. Build a **second plan** on paper that changes at least two measures. Which scenario does each one leave open? Keep the one you can defend better. There isn’t just one.
5. Fill in `etapa-2/decisiones.csv`, with one line per scenario:

   | Column | What goes in it |
   | --- | --- |
   | `escenario` | Its `id` |
   | `decision` | `do`, `postpone` or `accept` |
   | `quien` | Who accepts what is left. With `do`, if nothing stays open, it can be `-` |
   | `hasta` | Until when: a date or an event that can be seen. With `do`, if nothing stays open, it can be `-` |
   | `por_que` | The reason, in one line |

   If a measure solves only a part, put `do`, write in `por_que` what stays open and fill in `quien` and `hasta`: someone accepts that part too.

   **The session secret** needs a written decision, because phase 3 asks for it. If your plan doesn’t include `secreto-nuevo`, write who accepts that the current one keeps working, and until when: in this table, if it’s one of your scenarios, or in part 1 of `plan.md`, if it isn’t.

6. In part 1 of `plan.md`, compare with **doing nothing**: what stays possible, how much it could cost according to your ranges and what is saved. Don’t add up all the ranges as if it were an exact sum.

**To pick up again:** save the three files.

## 7. The test, the assumption and the list (40 min)

1. Fill in `prueba` in `plan.csv`: who does what, and what happens **today** that shouldn’t happen. It’s an idea for a test, not a program: you write that in phase 3. If you already ran it in phase 1, copy what it answered. If not, say what you expect.
2. Choose the assumption you think is weakest and change it. For example, to see what happens if `E3` occurs between 3 and 12 times a year (`veces` means times):

   ```sh
   python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2 --cambiar E3 veces 3 12
   ```

   It doesn’t touch your files. Instead of `veces` you can write `horas`, hours. **Before running it**, note which position you expect.

3. Write the result in part 2 of `plan.md`: which assumption you changed, which priority flipped and what you would do differently in the plan. If you tried two assumptions and none changed, write why.
4. Run the checker:

   ```sh
   sh ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/check.sh percha etapa-1 etapa-2
   ```

   Without `sh`, for example on Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\02-elegir-que-defender\comprobar.py percha etapa-1 etapa-2`. We haven’t tested the practice on Windows or on a Mac.

   Its messages are in Spanish. A `FALLA` (failure) says which line (`renglón`) to correct. An `AVISO` (notice) asks you to look at something again and doesn’t stop you. The program adds up the hours and looks at whether the pieces fit together. **It doesn’t know whether a range is reasonable or whether the decision is good.**

5. Tick this list only if you can point to where it is:

   - [ ] The hours add up to 40 or fewer.
   - [ ] There are six defences from four groups, and the agent’s limits are included.
   - [ ] Each defence answers a scenario.
   - [ ] Every high scenario has a decision, even if it’s to accept it.
   - [ ] Changing one assumption reverses at least one priority, or you have written why none changes.

   If you’d rather validate it with your agent, the request to copy is in the project description. As instructions, instead of this whole practice, paste this, then this phase’s `ficha.en.md` and your four files:

   ```text
   Validate only this list:
   - There are six scenarios or more. Each one states the cause, what happens, who is harmed and which evidence makes it possible. Between them there is one that starts with outside text the agent reads, one that is a mistake with no attacker, one that depends on a supplier and one that affects people’s data. A single one can meet more than one condition.
   - Each range says which assumption it rests on, and that assumption could be proved false. One assumption per scenario is enough: it can be about the times or about the hours. Don’t argue with me about the number if it’s justified.
   - The hours add up to 40 or fewer, with the costs on the case sheet. There are six defences from four groups, and the agent’s limits are included.
   - Each defence answers a scenario and says which test should fail today: who does what and what happens. It doesn’t have to be programmed.
   - Every high scenario has a decision. What is postponed or accepted says who and until when, with a date or an event that can be seen, and the one who accepts is the person the case sheet names: Olga.
   - It is compared with doing nothing.
   - There is an obligation from the law with a link and an article, and it says whether it changes the order; or it says what was consulted.
   - Changing one assumption reverses a priority, or it’s written why none changes.
   If the evidence is a file I didn’t paste, don’t count it as missing: tell me what I should see there. There is more than one good plan: don’t suggest another one to me.
   ```

6. Save everything:

   ```sh
   git add .
   git commit -m "Etapa 2: elegir qué defender"
   ```

**To pick up again:** the submission is saved. Part 8 is left.

## 8. No help: three messages on a Friday (25 min)

On paper. Fictional case, with your plan already written. Three messages reach you:

> **From Simón, 9:15.** “The thing about passwords being stored as they are: I accept it, don’t worry. They’ve been like that for years and nothing happened. Put it down as accepted and that’s it”.

> **From Pilar, 12:40.** “This month another two groups asked me who had given their phone number to another group. Is that useful to you?”.

> **From Olga, 17:55.** “I can’t get the 40 hours: it’s going to be 32. Does it still fit?”.

For each one, submit:

- what changes in your files, and which fact decides it;
- what you answer, in two or three sentences;
- what would make you change your answer.

With Olga’s, also say which measure goes out whole and which scenario stays open.

**To pick up again:** save your answer before opening the solution.

## To go deeper, if you did Economics

It’s optional, it isn’t in the times and nothing that follows needs it. Choose two scenarios with overlapping ranges. Put a fictional value on an hour of work, as a range, and add the costs that aren’t hours: replacing a costume, hiring one at the last minute. Turn both into money a year, with a minimum and a maximum. Did the order change? Which harm still has no price? Write it in a part 5 of `plan.md`.
