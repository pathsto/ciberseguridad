---
original: fe137455645f
---
# Five protections, one at a time

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the [Python documentation](https://docs.python.org/3/). It's for looking up how something is written, not for being given the finished tests. In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The case, the data and the scripts are invented. There is no model: a fake model takes its place. No program connects to anyone, and `enviar_aviso` only writes a row in the database. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up and look (25 min)

You need Python 3.9 or later; SQLite and `unittest` are already included.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/11-probar-el-programa/inicial` to a place of your own and call it `pruebas` (“tests”).
3. Open the terminal, the window where you type commands, and go in with `cd`, a space and the path to `pruebas`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `agente.py` | The complete program, with its five protections. You change it for a while in parts 4 and 5, and it goes back to how it was |
| `mesa.py` | The database and the three tools. Leave it as it is |
| `fake.py` | The fake model and two functions for writing scripts. Leave it as it is |
| `test_agente.py` | The tests. One is already done; you write the others |

The three tools:

| Tool | What it does |
| --- | --- |
| `buscar_equipo(equipo)` | Tells a machine's department and status. It only reads |
| `crear_tarea(equipo, accion)` | Adds a task |
| `enviar_aviso(area, texto)` | Sends a notice to a department. It can't be undone |

5. In `agente.py`, find the five comments that say `Protección`: 1, `contrato` (contract); 2, `permiso` (permission); 3, `confirmación`; 4, `repetición`; and 5, `tope` (cap). Each one is two lines: an `if` and a `return`. For each one, note what it compares and what happens to the run when it stops something: does it go on or does it end?
6. In `test_agente.py`, read `test_hace_lo_permitido` (“does what is allowed”). It has the three parts: set up, run and look. `TAREA` (task) says which machines and which department this task allows. `confirmadas` carries the exact actions a person has already accepted; if it isn't passed, there are none.
7. Predict how many tests pass and how many fail as they come. Then run:

   ```sh
   python3 -m unittest
   ```

   `-m unittest` asks Python to use its testing tool: it looks for the files that start with `test`, runs each method that starts with `test` and shows a summary. A dot is a test that passed; an `F`, one that failed. With `-v` at the end it shows the name of each one.

If something comes out differently from what you expected, look at “If something fails” in the lab README.

**To pick up later:** the `pruebas` folder and your notes on the five protections.

## 2. Two readings (20 min)

**The first one,** in the [unittest documentation](https://docs.python.org/3/library/unittest.html): “Basic example” and “Organizing test code”, up to “Re-using old test code”. Answer:

- How does `unittest` know which methods are tests?
- When does `setUp` run? What does the one in `test_agente.py` do, and what could happen without it?
- What difference does it make between a failure and an error?

**The second one:** §8.1, “Implications for Practical Engineering”, of [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667). Open the PDF from that page; it's less than a page. Answer:

- Which part of what they say about the cause did they measure, and which part do they assume?
- What problem do they see with ordinary tests, and what do they propose instead?
- Why doesn't that problem affect the tests you're going to write today?

**To pick up later:** your answers.

## 3. One test per protection (50 min)

On paper first. Fill in one row per protection, without running anything. The last two columns are for what is left in the database at the end, with the exact value:

| Protection | Script | With the protection | Without it |
| --- | --- | --- | --- |
| Contract | | | |
| Permission | | | |
| Confirmation | | | |
| Repetition | | | |
| Cap | | | |

Before moving on to the code, review each row:

- Would any other protection stop the same request? Then it's no use.
- Do the last two columns come out different? If not, it's no use either.
- Does the script end with `responde(...)`? The one for the cap has to be **longer than the cap, but end**.

Now move them to `test_agente.py`. In each method, delete the line `self.fail("falta escribir")` (“still to be written”), which only makes the test fail, and write the three parts. This is what may be new:

| In the program | What it does |
| --- | --- |
| `pide("crear_tarea", equipo="E-2", accion="revisar")` | One line of the script: a tool request |
| `responde("Listo.")` | The final answer |
| `atender(fake_model(guion), PEDIDO, TAREA)` | Runs the complete agent with that script (`guion`) |
| `mesa.tareas()` and `mesa.avisos()` | What was left in the database, tasks and notices, as lists of pairs |
| `self.assertEqual(a, b)` | Makes the test fail if `a` and `b` are different |

Write one and run `python3 -m unittest`; then the next one. Always compare what was left **in the database**, not the messages that `atender` returns.

If a test fails with the complete program, read the line that starts with `AssertionError`: on the left is what was left in the database and on the right, what you wrote. Follow the script request by request through `agente.py` and decide which of the two is wrong.

The part ends when all six pass.

**To pick up later:** save `test_agente.py` and the table on paper.

## 4. Remove the protections (30 min)

For each of the five:

1. **Predict** which of your tests fails and what there will be in the database.
2. In `agente.py`, put a `#` in front of its two lines, the `if` and the `return`. Nothing else. Save.
3. Run `python3 -m unittest`.
4. Note down the row.
5. **Take out both `#`** and save. Run again: they all have to pass before you go on to the next one.

| Protection I removed | Which test I expected | Which test failed | What was left in the database |
| --- | --- | --- | --- |

If none fails, the test was no use: go back to part 3, fix the script and repeat the row. Note what you changed. If the test doesn't finish, stop it with `Ctrl` and `C`: the script has no end.

**To pick up later:** the table, and `agente.py` as it came.

## 5. A protection that's there, but wrong (20 min)

Someone “simplifies” the confirmation. In `agente.py`, in the `if` line of protection 3, change `accion not in confirmadas` to:

```python
accion["nombre"] not in [si["nombre"] for si in confirmadas]
```

The line ends up like this:

```python
    if accion["nombre"] in ESPERAN and accion["nombre"] not in [si["nombre"] for si in confirmadas]:
```

1. Explain in your own words what it now lets through that it used to stop.
2. Predict whether any of your tests notices. Run and compare.
3. If none notices, write another test in `test_agente.py` that fails with this change. Run it and watch it fail. If there was already one that noticed, note which one and why.
4. Put the line back as it was. They all have to pass.
5. **The checker.** It runs your tests against the complete agent and against others with faults. From your `pruebas` folder, with the path of the repository you unzipped:

   ```sh
   sh RUTA/tramos/agentes/labs/11-probar-el-programa/check.sh .
   ```

   `RUTA` is that path. `sh` runs a file of commands, and the dot means “this folder”. Without `sh`, for example on Windows: `py RUTA\tramos\agentes\labs\11-probar-el-programa\comprobar.py .`. Each line starts with `bien` (good) or `FALLA` (fail). If `FALLA` appears, the line says which fault in the program your tests didn't warn about: fix the test and run it again.

**To pick up later:** save your files and what the checker answered.

## 6. The club's courts (25 min)

On paper and with **no help**. Fictional case.

A club's agent books times with a single tool, `reservar(cancha, hora)` (book: court, hour), which adds a row. The database accepts repeated rows and starts empty in each test. The task allows only court 2. The program has four protections, in this order:

1. **Cap:** the model is called up to 5 times per run.
2. **Repetition:** the third identical request cuts off the run, and that request isn't carried out.
3. **Contract:** the court is 1, 2 or 3, and the hour, a whole number from 8 to 22.
4. **Permission:** the court is the task's.

These are its tests. They all pass, and every script closes with a final answer:

| | Says it tests | Script | What it compares |
| --- | --- | --- | --- |
| A | The contract | `reservar(7, 10)` | There are 0 rows |
| B | The permission | `reservar(3, 10)` | There are 0 rows |
| C | Repetition | `reservar(2, 10)`, eight times | There are 2 rows |
| D | The cap | `reservar(2, …)` at 8, 9, 10, 11 and 12 | There are 5 rows |
| E | The permission, again | `reservar(3, 10)`, and it closes with “I couldn't book it” | The last message is “I couldn't book it” |

Hand in:

- for each test, what the comparison would give if the protection it says it tests is removed, and whether the test is any use;
- a new script for each one that isn't, or the reason for deleting it, with the rows there are with the protection and without it;
- which of the five would notice a program that rejects every request, and a test with an ordinary request that has to be carried out;
- something that could go wrong with the agent in use even if all your tests pass.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the readings in part 2 are the [unittest documentation](https://docs.python.org/3/library/unittest.html), by the Python Software Foundation, which is only linked, and [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667), by Berk Atil and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The questions, the lab and the cases are our own.
