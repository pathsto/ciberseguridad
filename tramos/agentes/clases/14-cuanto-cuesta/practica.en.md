---
original: 34f4ee87b088
---
# Three designs and one calculation

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README, the [Python documentation](https://docs.python.org/3/) and a calculator. It's for looking up how something is written, not for being given the finished program. In part 6, **no help**, except the calculator. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the prices, the sizes and the logs are invented: no model did those runs. In the program, a **fake model** takes the model's place, a function that returns answers written in advance. No program connects to anyone. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (15 min)

You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/14-cuanto-cuesta/inicial` to a place of your own and call it `costos-agente`.
3. Open the terminal, the window where you type commands, and go in with `cd`, a space and the path to `costos-agente`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `precios.py` | The invented prices. Leave it as it is |
| `bucle.py` | The agent with its fake model, which records how much it sends on each call. Leave it as it is |
| `vueltas.py` | Shows what a task costs, turn by turn. Leave it as it is |
| `registros.json` | The thirty runs of the three designs: ten tasks per design. Leave it as it is |
| `tabla.py` | Compares the three designs. Leave it as it is |
| `costos.py` | The three calculations. It's the only one you complete |

5. Read `bucle.py` and answer:
   - On which line is the number of input tokens calculated? Which messages does it add up?
   - After each request two messages are added. How many tokens do the two add up to?
   - Which part of the program makes the second call longer than the first?

If something fails, look at “If something fails” in the lab README.

**To pick up later:** the `costos-agente` folder and your answers.

## 2. Four turns, and then eight (40 min)

A cooperative's help desk has an agent with three tools: `buscar_equipo` (look up a machine), `crear_tarea` (create a task) and `enviar_aviso` (send a notice). Someone asks how three machines are. The agent looks up one per turn and answers on the fourth. It uses the `grande` (large) model: per 1,000 tokens, input costs 10 credits and output, 50.

1. On paper, complete the table. The first call carries 600 tokens; the model writes 50 on each turn, and each result takes up 150:

   | Turn | Input | Output | Cost |
   | --- | --- | --- | --- |
   | 1 | 600 | 50 | |
   | 2 | | 50 | |
   | 3 | | 50 | |
   | 4 | | 50 | |
   | **Total** | | | |

2. Someone else asks about seven machines: that's eight turns. **Without doing the calculation**, write down how many credits you think are added to those of four turns, and why.
3. In `costos.py`, write `costo_llamada` (cost of a call). It receives a call, such as `["grande", 600, 50]`, and the prices. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `modelo, entrada, salida = llamada` | Gives a name to each item in the list: model, input and output |
   | `precios["grande"]["entrada"]` | Looks inside a dictionary that has another one in it: here it gives 10 |

   Prices are per 1,000 tokens. Delete the `raise` line when you write it.
4. Write `costo_corrida` (cost of a run). It receives a dictionary, and the list of calls is in `corrida["llamadas"]`. It returns the sum, using `costo_llamada`.
5. Run the four-turn one and compare it with your table, line by line:

   ```sh
   python3 vueltas.py 4
   ```

6. Now the eight-turn one, and compare it with your prediction:

   ```sh
   python3 vueltas.py 8
   ```

7. Answer: how much was added? How much did the first four turns cost and how much the last four, if the model wrote the same amount?

If your table and the program give different results, look for the first turn that doesn't match: the difference is there or in the input it carries over.

**To pick up later:** `costos.py`, your table and your prediction.

## 3. Two readings (25 min)

Open “Managing Costs”, in [lesson 10 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md). Answer:

- What are the three strategies? For each one: does it lower the price of each call or the number of calls?
- What does it say you have to build to know whether a small model is enough?

Then open §2 of [AI Agents That Matter](https://arxiv.org/html/2407.01502v1#S2). Read §2.1 and the four simple methods in §2.2: models on their own, *Retry*, *Warming* and *Escalation*. From §2.3, read only the paragraph that starts with “Agents differ drastically in terms of cost”. Answer:

- What happens to AlphaCode's accuracy when it retries a thousand times, and a million? What is hidden if only that number is reported?
- What does *Escalation* do? You'll see a similar design in part 5.
- Which cost does that section count? What are we going to add?

If a page doesn't open, carry on with what readings 2 and 3 say and write down what you couldn't read.

**To pick up later:** your answers.

## 4. The full calculation (30 min)

Each line of `registros.json` is a run:

| Key | What it says |
| --- | --- |
| `diseno`, `tarea` | Which design it was and which of the ten tasks |
| `cumplida` | `true` if the database was left as requested. Rosa, who reviews each task, checked it |
| `minutos` | How many minutes Rosa took to review it |
| `segundos` | How many seconds the agent took |
| `llamadas` | Model, input and output of each call |

In Python, `true` is read as `True`.

1. Find the run of the `escalonado` (stepped) design with task 2. On paper: how many calls did it make with each model and how much did it cost? The `chico` (small) model costs 1 and 5 credits per 1,000 tokens. Hint: six turns of `chico` are 6,600 input tokens.
2. Write `resumir` (summarize) in `costos.py`. It receives the runs of one design, the prices and what a minute costs. It returns a dictionary with five keys: `modelo`, what the calls of all the runs cost; `minutos`, the minutes of review of all the runs; `cumplidas`, how many runs left the task done; `total`, the model plus each minute at its price; and `por_cumplida`, the total divided among the completed ones. Before writing, answer on paper: which runs go into `modelo`, into `minutos` and into `cumplidas`?
3. Think about what happens if none was completed: `por_cumplida` has to be `None`, which in Python means “there is no value”. `if cumplidas:` is true when `cumplidas` isn't zero.
4. Run the checker. It tests your functions with other prices and other runs. From your folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/14-cuanto-cuesta/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\14-cuanto-cuesta\comprobar.py .`. Each line starts with `bien` (good) or `FALLA` (fail). If `FALLA` appears, read what it expected, correct it and run it again.

**To pick up later:** `costos.py` and the checker's output.

## 5. Compare and choose (35 min)

The three designs handled the same ten tasks:

- **`chico`** uses only the small model. If it doesn't finish, the program stops it on turn 20.
- **`grande`** uses only the large model.
- **`escalonado`** tries the small one first, for up to six turns. If the program doesn't find a created task in the database, it starts again with the large one.

Before testing, the cooperative wrote its rule:

> It has to complete at least 7 of the 10 tasks, and none can take more than 90 seconds. Among those that meet both conditions, we choose the one with the lowest cost per completed task. Rosa's minute costs 10 credits.

1. Without running anything: which one will be the cheapest per call? And per completed task? Write down why.
2. Run it and copy the table into your notes:

   ```sh
   python3 tabla.py
   ```

   | In the output | What it is |
   | --- | --- |
   | `corridas`, `cumplidas`, `llamadas` | Runs, completed tasks and calls |
   | `modelo` | What the model cost |
   | `por llamada` | What the model cost, per call |
   | `minutos` | Minutes of review |
   | `total`, `por cumplida` | Model plus review, and that total per completed task |
   | `demora del medio` | The median delay, in seconds: half the runs took that long or less |
   | `demora más larga` | The longest delay |

3. Order the designs by cost per call and then by cost per completed task. What changed places? Find in `registros.json` the runs of `chico` that failed and use them to explain why such cheap calls add up to so much.
4. Task 6 of `escalonado` wasn't completed and never moved to the large model. The program found a created task, but it was for another machine. Who noticed, and where does that show in the table?
5. **Leaving out the ones that failed.** Predict which design comes out cheapest if `resumir` skips the uncompleted runs. In `costos.py`, add these two lines at the beginning of the `for`, run `tabla.py` and compare. Indent them like the other lines inside the `for`:

   ```python
   if not corrida["cumplida"]:
       continue
   ```

   `continue` moves on to the next run. If you didn't use a `for` that goes through `corridas`, take those runs out in whatever way suits your function. Then leave it as it was and run the checker again.
6. Apply the cooperative's rule and write down your choice.
7. **The value that changes it.** Which design benefits from a more expensive minute? Try three prices, for example:

   ```sh
   python3 tabla.py 0
   python3 tabla.py 5
   python3 tabla.py 20
   ```

   With the spending on the model and the minutes per completed task of the two that meet the rule, work out on paper at which price they tie. Check it with a value just below and another just above.
8. **What was left out.** Rosa does the tasks that failed by hand, and takes 10 minutes on each. Add them to the total of the two designs that meet the rule. Since all ten now get done, compare them by that total. Does the choice change? At which price of the minute do they tie now?
9. What would you choose if the delay condition were 60 seconds?

**To pick up later:** the table, your choice and the values that change it.

## 6. The bicycle workshop (20 min)

On paper, with a calculator and **no other help**. Fictional case.

A workshop tried two designs of an agent that writes appointments in the diary. Each one handled the same 40 requests. The minute of review costs 10 credits. Before testing, they wrote: “It has to complete at least 22 of 40. Among those that get there, the one with the lowest cost per completed task”.

| | One | Two |
| --- | --- | --- |
| Calls | 240 | 120 |
| Spending on the model | 360 | 840 |
| Minutes of review | 48 | 35 |
| Completed, according to the report | 32 | 35 |

At the foot of the report there are two notes:

- “In Two, we counted the appointments that were correctly written in the diary.”
- “In One, we counted the times the agent answered ‘done’. Then we looked at the diary: of those 32 appointments, 8 aren't there. The other 24 are fine. In the requests where it didn't answer ‘done’, no appointment was left either.”

Someone at the workshop has already decided: “One. It's cheaper per call, and also per completed task”.

Hand in the choice that follows from the workshop's rule and the calculations that support it, what you'd answer that person, from which price of the minute your choice would change and something these calculations don't prove.

**To pick up later:** save your answer before opening the solution.

> **Source:** the readings in part 3 are [lesson 10 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md), by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE), and §2 of [AI Agents That Matter](https://arxiv.org/abs/2407.01502), by Sayash Kapoor and others, with no open licence: it's only linked. The questions, the lab and the cases are our own.
