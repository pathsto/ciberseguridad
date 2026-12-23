---
original: 7921255dd587
---
# Cutting without lying

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key for any service.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data, the costs and the model's answers are invented. There is no model: a **fake model** takes its place, a function that returns answers written in advance. Each list of answers is a **script**. Time is simulated too: the clock adds up seconds without making you wait. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (20 min)

You need a terminal and Python 3.9 or later; SQLite is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/09-limites/inicial` to a place of your own and call it `limites`.
3. Open the terminal and go in with `cd`, a space and the path to `limites`. If the path has spaces, put it in quotes.
4. Check the version with `python3 --version`. On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `agente.py` | The program. The loop is already there; three steps are missing, in part 4 |
| `topes.py` | The four caps. You adjust them in part 5 |
| `guiones.py` | The fake model and its scripts. Leave it as it is |
| `mesa.py` | The database and the three tools. Leave it as it is |
| `laboratorio.py` | The simulated clock and the stop notice. Leave it as it is |
| `correr.py` | Runs one script, or all five with `todos` |
| `estado.py` | Shows what was left in the database, without going through the agent |

5. Read `agente.py` and answer:
   - What does the model receive on each turn? Are the caps there?
   - What does `costo` (cost) count? If the conversation starts with one message and each turn adds two, how much have you spent after 3 turns? And after 10?
   - What does the program do today when the model closes?
6. Write down what you expect to see and run `dice-listo` (“says done”), a script that answers “Listo” (“Done”) without having asked for anything:

   ```sh
   python3 correr.py dice-listo
   ```

   The output gives the state (`estado`), the turns (`vueltas`), what was done (`hecho`) and what is missing (`falta`). Which state does it show? Is it true?

If something fails, see “If something fails” in the lab README.

**To pick up later:** the `limites` folder and your answers.

## 2. Two readings in English (20 min)

They're short.

1. Open [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, and read the section “Agents”, up to the examples. It's from 2024. Answer:
   - What does the agent use to check, at each step, whether it's making progress?
   - When does a task usually end? Which stopping condition does it give as an example?
   - Which two risks does autonomy bring?
   - It says an agent is useful when it's hard to predict how many steps are needed. Why does that make it harder to choose a cap?
2. Open [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP, and find “Rate limiting”, measure 9 of “Prevention and Mitigation Strategies”. It's two sentences. A *circuit breaker* is an automatic cut when a threshold is exceeded. Answer:
   - Which three things can that cut do?
   - Which two kinds of threshold does it name?
   - Measures 8 and 9 have a sentence of their own introducing them, just before 8. What does it say they don't do? What do they do?
3. Make a table with the four caps of the class and say which kind of OWASP threshold each one resembles. If one doesn't fit, say so.

**To pick up later:** your answers and the table.

## 3. Which ones don't end (20 min)

1. Without running anything, read in `guiones.py` the scripts `repite` (repeats), `alterna` (alternates), `avanza` (moves on), `larga` (long) and `espera` (waits). In that file, `pide` is a request and `cierra` is a final answer. Complete:

   | Script | Does it end? | How I know, looking at the script | Turns | Seconds | Cost | The most repeated call, and how many times |
   | --- | --- | --- | --- | --- | --- | --- |
   | `repite` | | | | | | |

   For the ones that don't end, leave the last four columns empty. Facts for the count: each call to the model takes 8 seconds and each tool, 2. E-4 is up to date from second 45. The final answer is also a turn, and it runs no tool.
2. Run all five. There are no caps yet; so as not to leave your terminal looping, the lab cuts at 200 turns.

   ```sh
   python3 correr.py todos
   ```

   Compare with your table.
3. Three scripts reach 200. Does that alone prove that they never end? How do you know, then? Could you know it with a real model?
4. If you only saw the first four turns of `repite` and of `espera`, what would tell them apart?

**To pick up later:** the table, with what you predicted and what came out. You'll use it in part 5.

## 4. The three steps (45 min)

Complete `agente.py` one step at a time. `terminar(estado, motivo)`, which ends the run with a state and a reason, is already written: it reads the database and builds the result. To cut, `return terminar(...)` is enough.

| In the program | What it gives |
| --- | --- |
| `topes["vueltas"]` | The cap on turns. The same with `"iguales"` (identical calls), `"segundos"` (seconds) and `"costo"` (cost) |
| `hay_aviso()` | `True` if someone asked to stop |
| `reloj() - inicio` | The seconds that have passed since the run started |
| `len(mensajes)` | What the next call to the model will cost |
| `mirar()["falta"]` | The list of what is missing in the database. Empty if nothing is missing |
| `veces.get(llamada, 0)` | How many times that call has been run, or 0 if never |

`llamada` is a text with the tool and its arguments in order. Two identical requests give the same text, even if they have different `id`s.

**Step 1. Before calling the model**

| If… | It ends with |
| --- | --- |
| there's a notice | `"detenida"`, `"aviso"` |
| as many turns as the cap says have already been taken | `"cortada"`, `"vueltas"` |
| as many seconds as the cap says have passed, or more | `"cortada"`, `"segundos"` |
| what has been spent plus the next call **goes over** the cap | `"cortada"`, `"costo"` |

**Step 2. When the model closes**

| If… | It ends with |
| --- | --- |
| something is missing in the database | `"derivada"`, `"el modelo cerró"` |
| nothing is missing, whatever the model says | `"cumplida"`, `"el modelo cerró"` |

**Step 3. Before running the tool**

| If… | It ends with |
| --- | --- |
| there's a notice | `"detenida"`, `"aviso"` |
| as many seconds as the cap says have passed, or more | `"cortada"`, `"segundos"` |
| that call has already been run as many times as the cap says | `"cortada"`, `"iguales"` |
| none of the above | Add one to `veces[llamada]` and carry on |

The notice goes first: if it coincides with a cap, the person has to see that they were heeded.

1. After step 1, predict and run `python3 correr.py avanza --tope vueltas=5`. `--tope` changes a cap for that run only. How many actions were run? What was left in the database?
2. After step 2, run `dice-listo` again. What changed?
3. After step 3, predict on which turn each one is cut and run:

   ```sh
   python3 correr.py repite --tope iguales=3
   python3 correr.py alterna --tope iguales=3
   ```

**To pick up later:** save `agente.py` and the outputs.

## 5. Adjust the caps (35 min)

The caps have to cut `repite`, `alterna` and `avanza`, and let `larga` and `espera` finish. Also:

- an update of E-4 can take up to 70 seconds, and `espera` has to finish on that day too. Test it with `--demora 70`;
- the caps on turns, seconds and cost each have to achieve that on their own. The one on identical calls only has to cut `repite` and `alterna`, and let the two legitimate ones finish. Test it with `--solo`, which removes the others. That way, if someone raises one tomorrow, the others still stop the run;
- they have to act before the lab's 200 turns.

1. With your table from part 3, complete this one before running anything:

   | Cap | The most a legitimate run needs, and which one | Margin | My number | Reason |
   | --- | --- | --- | --- | --- |
   | Turns | | | | |
   | Identical calls | | | | |
   | Seconds | | | | |
   | Cost | | | | |

2. Write the numbers in `topes.py`. Predict which cap cuts each one and run:

   ```sh
   python3 correr.py todos
   python3 correr.py todos --demora 70
   python3 correr.py todos --solo iguales
   ```

   Try `--solo` with `vueltas`, `segundos` and `costo` too. If something doesn't come out as expected, change the number **and** the reason.
3. With these five scripts, the cap on turns alone already does the job. What does each of the other three add? Look at the turn on which `repite` is cut in each case.
4. **A slow day.** With `--tarda 30`, each tool takes 30 seconds instead of 2. Predict how `larga` ends with your caps and run it. If it's cut, is the cap wrong?
5. **The stop notice.** Predict which tasks are left in each run:

   ```sh
   python3 correr.py larga --aviso-en 35
   python3 correr.py larga --aviso-en 39
   ```

   Why aren't they the same?
6. **The message.** Run `python3 correr.py avanza` and, with that output, write what you would tell whoever made the request: how it ended, what was done, what is missing, why you stopped and what they can do. Then see what happens if they repeat the whole request, without clearing the database:

   ```sh
   python3 correr.py avanza --sin-borrar
   ```

   Did your message prevent it?
7. **The checker.** It tests your function with tools of its own, and your caps with the five scripts. From your `limites` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/09-limites/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\09-limites\comprobar.py .`. If `FALLA` (fails) appears, read the line, find which row of the tables isn't met and run it again.

**To pick up later:** save `agente.py`, `topes.py`, the table of caps and the outputs.

## 6. The library reminders (25 min)

On paper and with **no help**. Fictional case.

A library has an agent with two tools: `ver_prestamo(socio)`, which looks up a member's loan and only reads, and `enviar_recordatorio(socio)`, which sends a member a reminder and can't be undone. Each reminder sent is recorded in the table `envios`, with the member and the time. Only the agent writes there.

At 9:00:00, Irma asks: “Send a reminder to the 30 members who have overdue books”. In a run that goes well, the model makes two requests per member, first `ver_prestamo` and then `enviar_recordatorio`, always in the same order of members. When it's done with all 30, it closes. Each call to the model takes 8 seconds and each tool, 2.

The program is like yours and checks the caps at the same moments. It has 40 turns, 3 identical calls and 600 seconds. It has no cap on cost.

1. Irma's run goes well as far as it's allowed to go. Which state does it end in, because of which cap and after how many seconds? How many reminders were sent and how many are missing?
2. What is the lowest cap on turns with which that run can end up completed? Is changing that one enough? Work out at which second the last call to the model starts.
3. Someone proposes: “Set all three to 10,000 and be done with it”. Suppose that one day the model gets stuck and asks for `enviar_recordatorio` for the same member from the first turn, without stopping. How many messages does that member get with today's caps? And with all three at 10,000? Propose a change in the program, not in the prompt.
4. At 9:10, Irma sends the same request again, with today's caps, and the model makes the same requests as before. What happens to the members? What should the request have been, and would it fit within the caps?
5. Go back to the first run. Suppose that at 9:02:05 Irma turns on the stop notice. How many reminders were sent?
6. Write the message Irma should have read at the end of the run in point 1.
7. The table `envios` shows 20 rows. Say something that this proves and something it doesn't.

**To pick up later:** save your answers before opening the solution.

> **Source:** the readings in part 2 are “Agents”, in [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, with no open license and linked only, and “Rate limiting”, in [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
