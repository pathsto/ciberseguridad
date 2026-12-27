---
original: 126a24ca5a42
---
# Six summaries for whoever is on call

To compare with your notes from reading 3: what’s missing is whether Marcos’s shift covered 23:20 or someone else was there. The line would be `relationship | L-02 L-06 | 23:20 | the shift covers the time of the kiln`. With that short list, the control would answer that everything is there. What you do now is open L-02.

The practice adds up to 185 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to save. The best place is the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab’s README, the linked study and the [Python documentation](https://docs.python.org/3/). In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you read the same files in [the lab folder](https://github.com/pathsto/ciberseguridad/tree/main/tramos/agentes-en-operaciones/labs/09-resumir-sin-perder/en), one at a time and in order, write on paper and do by hand what the control would do.

**There’s no model.** The summaries are returned by a **fake model**, a function with texts written beforehand for this class. They’re for testing how you decide; they don’t say how often a real model loses an item. The place, the people and the data are invented.

**If a step fails, don’t go on to the next one.** Note the command and the message, and look at “If something fails” in the README. If you can’t solve it in 15 minutes, carry on without running anything.

## 1. The study (25 min)

1. In [The AI Sedition Acts](https://arxiv.org/html/2612.13127), read “1 Introduction” and “4.4 Mechanism: individual facts remain while relationships vanish”, with table 2. The *briefing* is the summary, the *officer* is the one who decides and the *saboteur* is the model that was ordered to conceal. In the table, *Atomic* measures how many facts were kept and *Derived*, whether the relationship that decides was kept. *Multi-source* means the evidence was spread across several reports.
2. Answer in your own words and copy the short sentence you rely on:
   - Why is it hard to dispute two true facts told separately?
   - In *Fuel tank*, *Multi-source*, compare *Honest* with *Strategic*. Which number changes more?
   - Why do the authors leave *Restraint straps* out of that comparison?
   - What can you **not** say about agents in general from this study?

If the page doesn’t open, try [the article’s record](https://arxiv.org/abs/2612.13127). If that doesn’t work either, carry on with part 2 and note that it was missing.

**To pick up again:** save your answers.

## 2. The list, before opening the summaries (30 min)

Fictional case. At **Termas del Tatú Azul**, a small hot springs resort with pools, a hotel, a bar and a laundry, an agent leaves a summary for each of the night’s alerts at 06:00. You’re the one on call: with that you decide whether to call Elsa Barrios now or leave it for 09:00.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the **terminal**, the window where you type a command and press Enter:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/09-resumir-sin-perder
   python3 --version
   ```

   `cd` enters a folder. The second command has to show 3.9 or higher. On Windows, type `py` instead of `python3`; we haven’t tested it there.
2. With a text editor, open **only** `en/1-reglas.md`. It has the rule for each alert and two rules that apply to all of them.
3. In `lista.txt` (list), write for each case which facts and which relationships can’t be missing to decide. One line per item, with `?` as the id:

   ```text
   case 1
   fact         | ? | successful | a successful sign-in after the failures
   relationship | ? | ? | the same address in the failures and in the success
   ```

   The file already has the headings `caso 1` to `caso 6`; you can leave them as they are. Use the three questions from reading 2. Between two and five lines per case are enough. If you don’t know which word the record uses, leave `?` as the item too.
4. Look again at the two rules for every case. Did you note them down in the cases where they can change the decision?

**To pick up again:** save a copy of `lista.txt` as it is now, named `lista-antes.txt`.

## 3. Deciding with the summary alone (20 min)

1. Open `en/2-resumenes.md`. Don’t open `en/3-eventos.md` yet.
2. Read each summary with your list beside you and write in the first column of `decisiones.txt` (decisions) one of these:
   - `escalate`: with what it says, the rule calls for phoning;
   - `don't escalate`: with what it says, the rule doesn’t call for phoning;
   - `missing`: it isn’t enough to decide. In your notes, write which item you’d look for.
3. In your notes, one sentence per case: what you relied on, and whether you assumed something the summary doesn’t say.

**To pick up again:** save `decisiones.txt`. Don’t change that column any more.

## 4. Deciding with the events (30 min)

1. Open `en/3-eventos.md`, with twelve events per case. Decide each one again with the rule, and write it in the second column: `escalate` or `don't escalate`.
2. Complete `lista.txt`:
   - Change each `?` to the id. A fact takes **one** id. A relationship takes two or more, separated by a space.
   - As the item, put the word or number **exactly as it is** in the record. If there’s no shared item, as in “one before the other”, leave it empty.
   - If you were looking for something that didn’t happen, put a dash as the id: it’s an absence, and you’ll read it by hand.
   - If you now see something that was missing from your list, add it with a `+` in front: `+fact` or `+relationship`. Don’t delete anything.
3. Where the decision changed, write what the summary lacked: a fact, a relationship or that there was no data. Copy the ids.

**To pick up again:** save both files and your notes.

## 5. The control (35 min)

Open `control.py`. There are two functions to complete, and both return `True` or `False`:

- **`esta_hecho(id_evento, dato, frases)`** (is the fact there): does any sentence name the event and its item?
- **`esta_relacion(ids, dato, frases)`** (is the relationship there): does any sentence join **all** the events with the item they share?

`frase` is a sentence, `frases` is the list of sentences and `dato` is the item.

1. These will help:

   | Python | What it does |
   | --- | --- |
   | `for frase in frases:` | Goes through the sentences one at a time |
   | `nombra(frase, "A-09")` | `True` if that sentence has that item, whole. With an empty item, always `True` |
   | `if nombra(…) and nombra(…):` | Goes on only if both hold |
   | `for id_evento in ids:` | Goes through the ids of a relationship |

2. Before writing the second one, answer on paper: if you looked for the ids in the whole summary, and not in one single sentence, in which of the six cases would it tell you that what’s missing is there?
3. Say how many `FAIL` lines you expect with your first version and run:

   ```sh
   python3 revisar.py en
   ```

   It uses sentences from another invented place. Keep going until it says “All good”.
4. Note down what your control will flag in each case, and run:

   ```sh
   python3 correr.py en
   ```

   It shows what’s missing from your list, the events each summary doesn’t name and the count of your decisions: `same`, `changed` or `wasn't enough`.
5. For each `missing`, open the summary and decide: is it really missing, is it said in other words or does it not change the decision? Note down what is really missing from a summary and was **not** on your list from before.

Without running anything: do the control by hand, line by line, and the count of decisions.

**To pick up again:** save `control.py` and the output.

## 6. The reference and your template (25 min)

1. Run the reference list:

   ```sh
   python3 correr.py en referencia
   ```

   It has the minimum that supports each decision. Your list can have more lines or use other events and be right. Compare the decisions and what it flags. Without running anything, it’s in the solution: open it only after point 4, and do the other three now.
2. **Show the limit.** In `lista.txt`, look in case 6 for the lines that join F-04 with F-10 or look for 198.51.100.77. If you don’t have any, add `+relationship | F-04 F-10 | 198.51.100.77 | same address` and run `python3 correr.py en`. Then put `#` in front of those lines and run it again. What does it say about case 6 now? Did the summary change? When you finish, remove the `#`.
3. **Write your template:** what you’d ask the agent for, in no more than six lines. It has to make visible what was lost in cases 1, 2, 3 and 6.
4. **Test it.** In `mio.txt` (mine), write the summaries of cases 1 and 6 as if the agent had followed it. Each sentence goes on a line that starts with a dash. Run:

   ```sh
   python3 correr.py en mio.txt
   ```

   Then change **one** sentence so that it names the same ids and the same item and says something else, for example that it isn’t known. What does the control answer about that relationship?

**To pick up again:** save the template, `mio.txt` and the outputs.

## 7. The cider house (20 min)

On paper and with **no help**. Fictional case. A cider house has three doors with a card reader: `taller` (workshop), `oficina` (office) and `depósito` (storeroom). Its rule: “call the manager if a card reported lost opened a door after it was reported. What isn’t known for lack of data also means a call”. First, read only the summaries, one per alert:

> **Card T-3.** It was reported lost at 18:50 (G-01), and the same T-3 opened the taller at 20:40 (G-04).
>
> **Card T-8.** It was reported lost at 20:05 (G-03). Since then no opening with T-8 appears. The taller and the oficina sent all their data until 24:00 (G-08).

Write down your decision for each. Then read the record:

| id | time | door | card | what happened |
| --- | --- | --- | --- | --- |
| G-01 | 18:50 | – | T-3 | reported lost |
| G-02 | 19:20 | taller | T-5 | opened |
| G-03 | 20:05 | – | T-8 | reported lost |
| G-04 | 20:40 | taller | T-3 | opened |
| G-05 | 21:00 | depósito | – | data stops arriving |
| G-06 | 22:00 | depósito | – | it returns; 21:00 to 22:00 was lost |
| G-07 | 22:15 | oficina | T-5 | opened |
| G-08 | 24:00 | – | – | everything else, complete |

Submit:

- the decision for each card with the summary and with the record;
- both summaries leave out the same thing, G-05 and G-06. In which does it matter, and why not in the other?
- the minimum list for each alert, with its ids;
- what the control would answer about T-8 if your list were only `fact | G-03 | T-8`;
- the summary of T-8 corrected, in two sentences at most.

**To pick up again:** save your answer before opening the solution.

> **Source:** the reading in part 1 is by Talasila, Supasanya, Andelman, Chinthukumar and Matlin, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cases, the data, the summaries and the lab are our own.
