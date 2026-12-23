---
original: 522886f74a82
---
# Twenty messages and a cap

The practice adds up to 155 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished function. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the conversation and the model's answers are invented. There is no model: two fake models take its place. No program connects to anyone or creates real tasks. The programs, the conversation and the output are in Spanish; this page translates what you need.

## 1. Set up and read (25 min)

The **terminal** is a window where you type a command, press Enter and read the answer. You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/04-que-ve-el-modelo/inicial` to a place of your own and call it `contexto`.
3. Open the terminal and go in with `cd`, a space and the path to `contexto`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `conversacion.json` | The twenty messages and a summary of the first fourteen |
| `contar.py` | Counts the words of each message, with its labels |
| `contexto.py` | The three ways: one written, one to complete and one to write |
| `control.py` | The four checks |
| `modelos.py` | The two fake models |
| `correr.py` | Builds the context in one of the ways, checks it and gives it to both |

The last column is what `contar.py` gives for the message in Spanish:

| # | Role | Content | Words |
| --- | --- | --- | --- |
| 1 | `reglas` | “You run the help desk. Before sending a notice, show the person the text” | 19 |
| 2 | `persona` | “Hello. I need to create a task to have the printer in Administration checked” | 15 |
| 3 | `modelo` | “Of course. What number is on the label, and which day suits you? It's usually at the back, near the cable, with a letter and a number” | 29 |
| 4 | `persona` | “It's E-7. Thursday morning would be fine” | 13 |
| 5 | `modelo` | Asks for `buscar_equipo` for E-7, with `id` `"1"` | 11 |
| 6 | `herramienta` | `id` `"1"`: E-7, Administration, in use | 12 |
| 7 | `modelo` | “I found it: it's E-7, in Administration, and it's listed as in use. What's wrong with it? Tell me too whether it always fails or only sometimes” | 28 |
| 8 | `persona` | “Sheets come out with streaks. When the task is created, let Accounting know, since they use it too” | 19 |
| 9 | `modelo` | “Noted. Did you change anything lately, for example the paper or the cartridge?” | 18 |
| 10 | `persona` | “The cartridge, two weeks ago. At first it worked well, and then a thin line appeared that kept getting wider. In case it helps, Purchasing has the same one, E-4, and I don't know if the same thing happens to it” | 42 |
| 11 | `modelo` | Asks for `buscar_equipo` for E-4, with `id` `"2"` | 11 |
| 12 | `herramienta` | `id` `"2"`: E-4, Purchasing, up to date | 12 |
| 13 | `modelo` | “E-4 belongs to Purchasing and is listed as up to date, with nothing noted. If anyone in Purchasing sees streaks, they can write to us and we'll look at it separately” | 29 |
| 14 | `persona` | “Good. Thursday won't be possible, there's an assembly: have them come on Friday. Leave E-4 as it is” | 22 |
| 15 | `modelo` | “Understood, I'll change it. Do you have printed sheets with the streaks? They help to see where the fault comes from” | 22 |
| 16 | `persona` | “Yes, I kept three. I'll leave them next to the printer” | 13 |
| 17 | `modelo` | “Great. Will there be someone to open the office?” | 14 |
| 18 | `persona` | “Yes, we're here from eight” | 8 |
| 19 | `modelo` | “Perfect. Shall I create the task with everything we talked about?” | 14 |
| 20 | `persona` | “Go ahead, create it” | 5 |

Message 20 has just arrived. The program has to build the context for the next call, and the cap is **145 words**.

5. Read the whole conversation. Write down, with the message number: which one brings the task, which one the rules, which facts are still going to be used and which fact changed along the way.
6. Run the way that sends everything, `todo`:

   ```sh
   python3 correr.py todo
   ```

   `Entran` says which messages go in and `Palabras`, how many words they take up. Then come the four checks, in the order of the reading: the cap, the task, the results and the machine. They start with `bien` (fine) or `FALTA` (missing). Last comes what each fake model does. Which check isn't met?
7. Read `control.py` and answer: which exact text does it look for to know whether the task is still there? Does it ask about the rules? And about the day?

If something fails, see “If something fails” in the lab README.

**To pick up later:** the `contexto` folder and your list from point 5.

## 2. A reading about context (25 min)

Open [Context Engineering](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md), lesson 12 of AI Agents for Beginners, by Microsoft. It's the original; there is also a machine translation into Spanish.

1. Read “Managing Context”. Which of the six strategies is today's? Which two techniques does it name?
2. Read “Common Context Failures”, all of it. Make a table with four rows: the name of the failure, what it is, in your own words, and whether it can happen in today's conversation, with the message number.
3. In “Context Distraction”, does the window have to be full for a model to start making mistakes?
4. In “Context Clash”, what does it propose doing when a new instruction contradicts an old one? Which pair of today's messages resembles that example?

**To pick up later:** your answers and the table.

## 3. Predict what is lost (15 min)

On paper, without running anything, with the table from part 1 and the cap of 145.

1. **The latest.** Which messages go in? Between which two does the cut fall?
2. **The summary.** It replaces messages 1 to 14 and takes up 55 words in Spanish. It says this:

   > The person asked to create a task to have the printer in Administration checked on Friday, because sheets come out with streaks. It was looked up and is in use. E-4, in Purchasing, was also looked at: it's up to date and should be left as it is. When the task is created, Accounting still has to be told.

   How many words does it come to with what follows? Which facts on your list aren't there?
3. **What is pinned.** Choose your pinned messages and add up how much they take up. How far back do the latest ones reach?
4. Fill in with yes or no:

   | Does it reach the model? | The latest | The summary | What is pinned |
   | --- | --- | --- | --- |
   | The task | | | |
   | The rules | | | |
   | The number E-7 | | | |
   | That it's on Friday | | | |
   | That Accounting has to be told | | | |
   | No result without its request | | | |

**To pick up later:** save the table. Don't correct it afterwards: you're going to compare it.

## 4. Write the function (40 min)

Open `contexto.py`. This is what may be new:

| In the program | What it does |
| --- | --- |
| `reversed(mensajes)` | Goes through the list from the end. Doesn't change it |
| `[a] + [b, c]` | A new list: `[a, b, c]` |
| `mensajes[3:]` | The messages that follow the first three |
| `grupos[-1]` | The last one in the list |
| `continue` | Leaves this one and goes on to the next |
| `break` | Stops the `for` |
| `raise ValueError(...)` | Stops with a warning, instead of returning something that's no use |

The names mean: `mensajes`, messages; `tope`, cap; `resumen`, summary; `hasta`, up to; `fijos`, pinned; `grupos`, groups; `elegidos`, chosen.

1. **Look at the written one.** Read `lo_ultimo` (the latest) and run `python3 correr.py ultimo`. Compare with your table. On which line does it decide to stop?
2. **Step 1** (`Paso 1`). In `con_resumen` (with a summary), make `contexto` a list with `primero`, which is the message with the summary, followed by the messages after the first `hasta`. Run `python3 correr.py resumen`. Which check isn't met? Is there any machine number in that context?
3. **What is already there.** `agrupar` returns the numbers of the messages, joining each request with its result. `tomar` receives groups and returns the messages, always in the order of the conversation. Run this and look for the two groups of two:

   ```sh
   python3 -c "import json, contexto; print(contexto.agrupar(json.load(open('conversacion.json', encoding='utf-8'))['mensajes']))"
   ```
4. In `FIJOS`, write the numbers you chose, for example `FIJOS = [3, 9]`. Those two are a sample: they're no good.
5. **Step 2** (`Paso 2`). In `con_fijos` (with pinned messages), add to `elegidos` each group that has any number in `fijos`, and the last group of the conversation. None of them twice. Run `python3 correr.py fijos`. Does anything go in that you didn't choose? The last group is what has just arrived: without it, the model wouldn't know what it's being asked now. It takes up room too: if what is pinned only just fits, it may go over with it.
6. **Step 3** (`Paso 3`). If `contar(tomar(mensajes, elegidos))` goes over the cap, stop with `raise ValueError("lo fijo no entra en el tope")`, which says that what is pinned doesn't fit in the cap. Try it with a smaller cap, the second number:

   ```sh
   python3 correr.py fijos 30
   ```

   Why is it better to stop than to send part of what is pinned?
7. **Step 4** (`Paso 4`). Go through the groups from the newest. If it's already chosen, go on to the next. If it takes the count over the cap, stop: don't try an older one. If not, add it. What reaches the cap exactly goes in.

If you get stuck, first write in plain words what has to happen with a group, look at `lo_ultimo`, which does something similar, and only then turn it into Python.

**To pick up later:** save `contexto.py` and what came out after each step.

## 5. Compare and test (25 min)

1. Run the three ways and compare with your table from part 3. To see the texts, add `ver`:

   ```sh
   python3 correr.py fijos ver
   ```

   For each difference, write down what you had looked at and what you should have looked at.
2. **Two lists that aren't yours.** Change `FIJOS` to `[2, 4]`, run it and fill in the table for that context. Do the same with `[1, 2, 4, 8]`. What do the four checks say in each case? Which day reaches the model with the second one? (`jueves` is Thursday and `viernes`, Friday.) Then put yours back.
3. **The two fake models.** With your version, which machine does each one ask for? If it isn't the same, did the context change?
4. **One more word in the summary.** In `conversacion.json`, inside `resumen`, change «la impresora de Administración» to «la impresora E-7 de Administración». Predict the four checks and run `python3 correr.py resumen`. Is the context all right now? Then undo the change.
5. **The checker.** It tests your functions with another conversation. From your `contexto` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/04-que-ve-el-modelo/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\04-que-ve-el-modelo\comprobar.py .`. If `FALLA` (fails) appears, read the line, find which step produces it and run it again.
6. Write two things the four checks don't tell you, each one with the run that shows it.

**To pick up later:** save `contexto.py`, your table and the output.

## 6. The chain of the blue bike (25 min)

On paper and with **no help**. Fictional case.

A bicycle workshop has an agent with two tools: `ver_repuesto`, which reads the stock of a part, and `encargar`, which places an order. Its program builds each context with the same `con_fijos` you wrote. The cap is 95 and the pinned messages are `[1, 2, 4]`.

| | Record |
| --- | --- |
| A | The complete conversation up to message 12, below. The program keeps all of it |
| B | The function, the cap and the pinned messages above. Besides the context, the program sends only the name and description of the two tools, with no prices |
| C | What the model answered in the call that followed, message 13: “The total is 23,000 pesos. Shall I order it?” |

| # | Role | Content | Words |
| --- | --- | --- | --- |
| 1 | `reglas` | “Before ordering, say the total and wait for a yes” | 13 |
| 2 | `persona` | “I want to replace the chain of the blue bike” | 11 |
| 3 | `modelo` | “How many speeds is it? It's usually the number of sprockets at the back” | 17 |
| 4 | `persona` | “8. I can spend up to 15,000 pesos” | 10 |
| 5 | `modelo` | Asks for `ver_repuesto` for the 8-speed chain | 13 |
| 6 | `herramienta` | There are 2, at 14,000 each | 9 |
| 7 | `modelo` | “There are two, at 14,000 pesos each. Shall I order it?” | 14 |
| 8 | `persona` | “Wait. I also want brake pads. Are there any?” | 10 |
| 9 | `modelo` | Asks for `ver_repuesto` for the brake pads | 11 |
| 10 | `herramienta` | There are 3 sets, at 9,000 each | 9 |
| 11 | `modelo` | “There are three sets. Shall I add one to the order?” | 12 |
| 12 | `persona` | “Yes, one. And now I can spend up to 25,000. How much is the total?” | 15 |

The next day, someone at the workshop sums up what happened:

1. “The total the model gave matches the prices the tools returned.”
2. “When it wrote that total, the model had the price of the chain in the context.”
3. “In that context there was no result without its request.”
4. “Message 7 was left out because the function saw that it was no longer needed.”
5. “With message 7 among the pinned ones, the model would have used that price to do the sum.”

Hand in:

- which messages went into that call, in order, and how much they take up;
- a verdict on each point and based on which record: **correct** if the records show it, **wrong** if one of them contradicts it, **unsupported** if none of them shows it or contradicts it;
- another list of pinned messages, with the same cap, so that the model receives everything needed for the total. Say which messages go in with it and how much they take up;
- a question for this workshop's check that would have given a warning, and what it couldn't warn about even then;
- something you can't know from these records.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the reading in part 2 is [Context Engineering](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md), lesson 12 of AI Agents for Beginners, by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). The questions, the lab and the cases are our own.
