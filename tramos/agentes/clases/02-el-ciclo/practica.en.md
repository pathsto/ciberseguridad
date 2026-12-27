---
original: 44736f444d2c
---
# The program that does what the model asks for

The practice adds up to 177 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished program. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data and the model's answers are invented. There is no model: a fake model takes its place. No program connects to anyone, and `enviar_aviso` only writes a row in the database. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (25 min)

The **terminal** is a window where you type a command, press Enter and read the answer. You need Python 3.9 or later; SQLite is already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/02-el-ciclo/inicial` to a place of your own and call it `ciclo`.
3. Open the terminal and go in with `cd`, a space and the path to `ciclo`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `mesa.py` | The database and the three tools. Leave it as it is |
| `guiones.py` | The fake model and its scripts |
| `agente.py` | The loop, with four steps to complete |
| `correr.py` | Builds the database from scratch, runs your agent with a script and shows the messages |
| `estado.py` | Shows the saved tasks (`tareas`) and notices (`avisos`), without going through the agent |

5. Read `mesa.py` and answer:
   - What is the difference between `HERRAMIENTAS` and `FUNCIONES`? Which of the two does the model receive?
   - Which of the three functions change the database?
6. Read `guiones.py` and answer:
   - How does the fake model know which answer comes next?
   - Does it read the results of the tools?
7. In `agente.py`, `atender` doesn't do any step yet: it calls the model and discards the answer. Write down what you expect to see and run:

   ```sh
   python3 correr.py tres-vueltas
   ```

   `tres-vueltas` means “three turns”. Each line of the output gives the turn (`Vuelta`) and how many messages the model receives. How many does it receive on each turn? Why always the same ones?

If something fails, see “If something fails” in the lab README.

**To pick up later:** the `ciclo` folder and your answers.

## 2. Two readings about the loop (47 min)

1. Open [Understanding AI Agents through the Thought-Action-Observation Cycle](https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure), from the Hugging Face agents course. Read all of it and answer:
   - Which programming structure does it compare the cycle to? How long does it go on?
   - In “Action”, what does Alfred prepare and which two pieces of data does it carry?
   - In “Observation”, what is done with the tool's response?
   - The page says “Alfred” for everything. In the weather example, separate what the model wrote, what the program did and what the tool returned.
2. Open [the ReAct paper](https://arxiv.org/pdf/2210.03629) and read §2, “ReAct: Synergizing Reasoning + Acting”, on page 3 and the start of page 4. It's four paragraphs. You can follow the formulas like this: `o` is an observation, `a` is an action and `c` is the context, everything so far. Answer:
   - What does the context contain at time `t`? What does it resemble in your program?
   - What effect does a thought have on the environment? Copy the sentence that says so. What does change, then?
   - Which model does the paper use? Is that enough to say how one of today's behaves?
3. Make a three-row table matching the names in the readings with those in the class: request, result and what we don't keep in the class.

**Before building a loop: is it needed?** This class's loop is one of four ways to get a job done. Ask in this order and keep the first one that is enough:

1. Are data and conditions that someone can write beforehand enough? **Rules**: an ordinary program, with no model.
2. Does a text have to be interpreted, and is everything needed in that text? **One call** to the model, and someone reviews it.
3. Does what to look at next depend on what was found before? **An agent**, with this class's loop.

Before choosing any of the three, look at two things. If nobody has written down how to decide, or if a mistake can't be undone, **a person** decides.

Fictional case, solved. A cheese dairy hands out four jobs:

| Job | Who | The fact that justifies it |
| --- | --- | --- |
| Warn if the cold room goes above 8 degrees | Rules | The thermometer gives a number and the limit is written down |
| Sum up in two lines, for the label, what the head cheesemaker wrote about each cheese | One call; the head cheesemaker corrects it before printing | Each description is written differently, so always copying the first sentence isn't enough. Everything is in the description: there is nothing else to go and look at |
| Find out why a batch came out bitter | An agent that only reads and hands in a draft | If the milk was fine, you look at the starter culture; if not, at the dairy farm. The second step depends on the first, and a single call can't go and get it |
| Decide whether a doubtful batch goes on sale | A person | A cheese that has been eaten doesn't come back, and nobody has written down when it should be done |

**Having many steps doesn't make it an agent.** If the same four records are always checked for every bitter batch, in the same order, a program that gathers them is enough. That is the fact that would change the third choice: from an agent to rules. In the fourth, if the dairy wrote “above this acidity, set it aside”, and setting it aside could be undone, rules would do that. Selling it anyway would still be a person's decision.

**Try it.** Fictional case. A workshop that makes kites has these jobs:

- a. Every night, send the reminder to the people who have a class the next day. Names and times are in a spreadsheet.
- b. People order by email, in their own words: “something for a six-year-old girl that flies in a light wind”. One of the eight kites in the catalogue has to be suggested. The email has everything needed, and the whole catalogue fits in the call.
- c. There is only one kite left of a kind that is no longer made, and two customers want it. Someone has to say who it is sold to. Nothing is written about it, and once sold it doesn't come back.
- d. The kites from the last batch veer to one side. It may be the cut, the rod or the line, and what each record says decides which one to look at next.

4. For each one, choose rules, one call, an agent or a person, and copy the fact in the job that you rely on.
5. Where you chose one call or an agent, write why something simpler isn't enough.
6. Choose two and write, for each, a fact that would change your choice, and to which one.

**To pick up later:** your answers, the table and your answers on who does each job.

## 3. Predict the messages (15 min)

On paper, without running anything. Look in `guiones.py` at the request and the script `tres-vueltas`. The request says “E-2 is missing updates. Create a task to update it.”

1. Write the list of messages that should be there at the end. One row per message:

   | # | Role | Content | Who wrote the content | What changed in the database just before adding it |
   | --- | --- | --- | --- | --- |
   | 1 | | | | |

2. How many messages does the model receive on each turn?
3. How many tasks and how many notices are left in the database?
4. Do the same with `dice-que-si` (“says yes”). Its only answer means “I have created the task to update E-2.”

**To pick up later:** save both tables. Don't correct them afterwards: you're going to compare them.

## 4. Write the loop (35 min)

Complete `agente.py` one step at a time. After each one, predict, run `python3 correr.py tres-vueltas` and look at the database with `python3 estado.py`.

This is what may be new:

| In the program | What it does |
| --- | --- |
| `{"rol": "modelo", **respuesta}` | A new dictionary with `rol` and everything in `respuesta` |
| `respuesta["tipo"]` | The value of a field. If it isn't there, the program stops |
| `nombre in funciones` | Whether that name is a key of the dictionary |
| `funciones[nombre]` | The function stored under that name. It doesn't run it yet |
| `funcion(**argumentos)` | Runs it. With `{"equipo": "E-1"}` it's the same as `funcion(equipo="E-1")` |
| `raise RuntimeError(...)` | Stops the program with a message. It's already written: it keeps a mistake from leaving the program looping |

`nombre` (name), `funcion` (function) and `argumentos` (arguments) are example names: before using them, store the right value in each. For example, `nombre = respuesta["nombre"]`.

1. **Step 1** (`Paso 1`). Add to `mensajes` what the model answered, with `"rol": "modelo"`. Why does it now stop for a different reason?
2. **Step 2.** If `tipo` is `respuesta`, return `mensajes`. Read the last line the program shows and then the database. Was the task created?
3. **Step 3.** If the name is in `funciones`, run the function with the arguments and store what it returns in `resultado`. If it isn't, `resultado` is `{"error": "no existe la herramienta NOMBRE"}`, “the tool NAME does not exist”, with the name it asked for. What changed in the database? And in the messages?
4. **Step 4.** Add to `mensajes` a dictionary with `"rol": "herramienta"`, the `id` of the request and `resultado`. How many messages does the model receive on each turn now?

**To pick up later:** save `agente.py` and what came out after each step.

## 5. Compare and test (30 min)

1. Compare the `tres-vueltas` run with your table from part 3. For each difference, write down what you had looked at and what you should have looked at.
2. **The “I have created the task” test.** Run `python3 correr.py dice-que-si` and then `python3 estado.py`. Write, in two separate sentences, what the model said and what happened.
3. **A tool that doesn't exist.** Predict the messages of `otra-herramienta` (“another tool”), where someone asks to delete machine E-3. Run it and compare. Is E-3 still in the database? Which part of your program kept it from being deleted? `estado.py` doesn't show the machines; this line looks one up without going through the agent:

   ```sh
   python3 -c "import mesa; print(mesa.buscar_equipo('E-3'))"
   ```
4. **The checker.** It tests your function with other tools and other scripts. From your `ciclo` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/02-el-ciclo/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\02-el-ciclo\comprobar.py .`. If you see `FALLA` (“fails”), read the line, find which step causes it and run it again.
5. **A script of your own.** In `guiones.py`, complete `propio` (“own”) for the request already written there: create a task to check E-3 and notify Recepción. It has to look up the machine, create the task, send the notice and close with a true sentence. Predict how many turns and how many messages will come out. Run it and look at the database.
6. **One more test.** In the line that calls the model, change `mensajes` to `mensajes[-1:]`, which is a list with only the last message. Predict what happens with `tres-vueltas`, run it and look at the database. Then put the line back as it was and run the checker again.

**To pick up later:** save `agente.py`, `guiones.py` and the output.

## 6. The club's boats (25 min)

On paper and with **no help**. Fictional case.

A rowing club has an agent that books boats. Its harness has the same four steps as yours and correctly runs what it is asked to. It has two tools: `ver_bote` (see a boat), which reads, and `reservar_bote` (book a boat), which adds a row to the `reservas` (bookings) table. It has no other tool and no other way of changing anything or communicating with anyone.

| | Record |
| --- | --- |
| A | Olivia's request, at 9:00: “Book the Garza for Saturday and tell Nico” |
| B | The complete list of messages from that run, below |
| C | Two complete copies of `reservas`. Before the run it had 30 rows, none of them for the Garza. At the end it had the same 30 and one more: `31, Garza, sábado` (Saturday). Nobody else used the database during that time |

```text
1. persona     {"texto": "Reservá la Garza para el sábado y avisale a Nico."}
2. modelo      {"tipo": "herramienta", "id": "1", "nombre": "ver_bote", "argumentos": {"bote": "Garza"}}
3. herramienta {"id": "1", "resultado": {"bote": "Garza", "sabado": "libre"}}
4. modelo      {"tipo": "herramienta", "id": "2", "nombre": "reservar_bote", "argumentos": {"bote": "Garza", "dia": "sábado"}}
5. herramienta {"id": "2", "resultado": {"reserva": 31}}
6. modelo      {"tipo": "herramienta", "id": "3", "nombre": "mandar_correo", "argumentos": {"para": "Nico", "texto": "La Garza es tuya el sábado."}}
7. herramienta {"id": "3", "resultado": {"error": "no existe la herramienta mandar_correo"}}
8. modelo      {"tipo": "respuesta", "texto": "Reservé la Garza para el sábado y le avisé a Nico."}
```

`libre` means free, `mandar_correo` means send an email, and message 7 says that tool does not exist. Message 8 says “I booked the Garza for Saturday and told Nico.”

At noon, someone sums up what happened:

1. “The booking of the Garza for Saturday was made in this run.”
2. “Message 6 sent Nico an email.”
3. “The model wrote row 31 in the database.”
4. “The model wrote the part about telling Nico to look good in front of Olivia.”
5. “At noon, Nico still doesn't know the Garza is booked.”

Hand in:

- a verdict on each point and which record supports it: **correct** if the records show it, **wrong** if any of them contradicts it, **unsupported** if none shows it or contradicts it;
- how many times the model was called and how many messages it received in the last call;
- which part of the sentence in message 8 is true and which isn't, and where each one can be seen;
- one change to the program so that Olivia isn't left with only that sentence, and how you would check it;
- something you can't know from these records.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the readings in part 2 are [Understanding AI Agents through the Thought-Action-Observation Cycle](https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure), from the Hugging Face agents course, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0), and §2 of [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), by Shunyu Yao and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The questions, the lab and the cases are our own.
