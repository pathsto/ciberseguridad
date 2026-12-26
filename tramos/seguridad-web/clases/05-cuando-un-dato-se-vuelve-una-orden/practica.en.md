---
original: be93372dbb83
---
# Five pieces of data that become commands

**Help allowed: documentation** in parts 1 to 5: the class texts, OWASP’s guides and the Python documentation. They are for looking up how something is written, not for getting the tests or the fix ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 185 minutes in six parts. The best place to stop is at the end of part 3: up to there it is the queries, and then comes the label program.

**The test texts** on this page are harmless: they change how many rows come back or create an empty file in a temporary folder. Use them only on this copy of the workshop, which runs on your machine. Trying them on someone else’s application, without written permission, is not part of this practice and is not right.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then build a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/05-cuando-un-dato-se-vuelve-una-orden/inicial taller05
cd taller05
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`cp -R` copies a folder with everything inside it. `-m venv .venv` creates the environment, and `. .venv/bin/activate` turns it on in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We did not test the practice on Windows or on a Mac: if something comes out differently, write it down.

The programs keep their names and messages in Spanish. Each file is explained here:

| File | What it is |
| --- | --- |
| `taller/consultas.py` | The lists a customer sees. Four of its functions have the flaw |
| `taller/etiquetas.py` | Calls the label program. It is the fifth function with the flaw |
| `taller/etiquetador.py` | The label program. It is not to be touched |
| `explorar.py` | Shows the command each function builds and what happens. It does not need Flask |
| `apoyo.py` | Builds a test workshop with a temporary database and folder |
| `pruebas/test_modelo.py` | The search tests, to use as a model, and the controls for ordinary use |
| `pruebas/test_inyeccion.py` | Your seven tests go here |
| `servir.py` | Optional: opens the workshop in the browser |

You are going to change `consultas.py`, `etiquetas.py`, the lists in `explorar.py` and `test_inyeccion.py`. The rest works and you do not need to read it. The fields are `titulo` (title), `apellido` (surname of whoever collects it), `fecha` (date) and `costo` (cost). The functions are `buscar` (search), `ordenar` (sort), `aplicar_filtro` (apply a filter), `filtrar_con_agente` (filter with the agent) and `imprimir` (print). The case, the accounts and the data are fictional. Ana and Bruno are customers; Tomás does the repairs. Repairs 1, 3 and 5 are Ana’s, and 2 and 4 are Bruno’s. Each customer has to see only their own.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or it still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller05` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- If a test says `ERROR` and not `FAIL`, it stopped before comparing: read the last line of that block.

**If you cannot install Flask,** do everything that is asked with `explorar.py`, which works without it, and write the tests anyway. For the rest, compare with the outputs in the solution. In your report write “read” for what you did not run.

**On Windows,** part 4 uses a shell your system does not come with. Read the code, make the predictions and compare with the outputs in the solution. The fix is written the same way.

## 1. Where each piece of data is joined (25 min)

Read three short sections:

- “Injection Prevention Rules”, in [OWASP’s injection prevention guide](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html).
- “Argument Injection”, in [OWASP’s guide to system commands](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html).
- “Security Considerations”, in the [subprocess](https://docs.python.org/3/library/subprocess.html#security-considerations) documentation.

Answer in your own words:

1. Of the three rules in the first guide, which one is preferred and when is escaping left? Why is validating not enough on its own?
2. In the `curl` example, was another program run? What changed?
3. With `shell=True`, who has to deal with the special signs?

Now read `taller/consultas.py` and `taller/etiquetas.py`, and fill in one row for each of the five functions with the flaw:

| Function | The data and who wrote it | Who reads the command | Where they are joined |
| --- | --- | --- | --- |

Which function in `consultas.py` stays out of the table, and why?

If the pages do not open, answer with the readings and write down that you did not check it against them.

**To pick up later:** save the table.

## 2. Seeing the command that is built (25 min)

1. Run `python3 explorar.py`. For each piece of data it shows the command (`orden`), the values that travel separately (`valores`) and the rows that come back (`filas`). It always asks for Ana’s account.
2. You are going to add four pieces of data. In `BUSQUEDAS`: `D'Ávila` and `x' OR '1'='1`. In `ORDENES`: `id LIMIT 1`. In `FILTROS`: `x' OR titulo LIKE '`. They have apostrophes, so in Python they go between double quotes.
3. **Prediction.** Write on paper what the command looks like with each one, and which rows are going to come back.
4. Add them and run it. Compare.
5. The search query already had a `?`. Why was it not enough? Hint: look at which is resolved first, `AND` or `OR`.
6. The filter was saved with a well-made `INSERT`. At what moment did it become a command?

**To pick up later:** save the output.

## 3. Separating the queries (50 min)

**Do not touch `consultas.py` yet.**

1. Read `pruebas/test_modelo.py`. The three `Buscar` tests are already written: an ordinary surname, one with an apostrophe and the text that changes the query. `query_string` is the data that goes in the address, after the `?`. `numeros` gives the numbers of the repairs the page shows.
2. In `pruebas/test_inyeccion.py` write five:
   - that the list **is sorted** by `costo`: the expected order is 5, 3, 1;
   - that an order that is not on the menu is rejected, or comes out in the fixed order you choose (see the rule in step 4);
   - that a filter saved with the text from part 2 brings nothing. It is saved with `self.ana.post("/filtros", data={"texto": ...}, follow_redirects=True)`, which carries on to the results page;
   - that an odd **value** from the agent does not change the query;
   - that a **field** that is not on the list is rejected: `0 OR costo`.

   With the agent you use `self.taller.agente_propone(campo, operador, valor)` and then `self.ana.get("/agente", query_string={"pedido": "las baratas"})`. The agent is simulated: it gives fixed answers, and that function changes them.
3. **Prediction.** Which ones will pass before the fix? Run the tests and save the output:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-consultas.txt
   ```

   `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. `2>` sends the error output to the file, which is where `unittest` writes.
4. Fix the four functions in `consultas.py`, each according to its cause. These are the rules:

   | Function | Rule |
   | --- | --- |
   | `buscar` | `D'Ávila` is found exactly as it is written |
   | `ordenar` | Only `fecha`, `titulo` and `costo`. Anything else is rejected, or always uses the same order, which you choose |
   | `aplicar_filtro` | It has to work with the filters that were already saved before the fix, without changing them |
   | `filtrar_con_agente` | Fields: `costo`, `fecha`, `apellido`. Operators: `<`, `>`, `=`. With `costo`, the value is a whole number. Everything else is rejected |

   To reject, raise `ValueError`: the page answers 400. Do not delete or change signs in the data.
5. Run the tests again, and also `explorar.py` with two more proposals: `{"campo": "costo", "operador": "<", "valor": "0' OR '1'='1"}` and `{"campo": "0 OR costo", "operador": ">", "valor": "0"}`.
6. Is there any `+` or `f"..."` left in your queries? For each one, say where what is pasted comes from.

**If you get stuck:** `ORDER BY ?` gives no error and does not sort either. `LIKE '%?%'` gives an error, because between quotes the `?` is not a placeholder: the `%` signs go in the value.

**To pick up later:** save `consultas.py`, your tests and both outputs.

## 4. The label program (40 min)

When Tomás prints a repair’s label, the workshop calls another program with the number and the title.

1. In `TITULOS`, inside `explorar.py`, add these four: `Pantalla de 6" partida`, `$(touch marca.txt)`, `--copias=99` and `-urgente`. `touch` creates an empty file. The first one has double quotes: write it between single quotes.
2. **Prediction.** For each one: how many labels come out, with what text, and which files are left in the folder? Run it.
3. In `test_inyeccion.py` write two more tests: one for `$(touch marca.txt)` and another for `--copias=99`. In both, the title has to come out **as it is** and only once. `self.taller.agregar(titulo)` logs a repair and returns its number; `self.tomas.post(f"/reparaciones/{numero}/etiqueta")` prints it. `self.taller.etiquetas()` gives the printed lines and `self.taller.archivos()`, the files in the folder. Each line is `number | title`. Run the tests and save the output in `antes-programa.txt`.
4. Fix `imprimir` in two steps. First, take out the shell: a list of arguments and no `shell=True`. The list takes `PROGRAMA`, which holds the full path, and not `"etiquetador.py"`. Leave the other `subprocess.run` options as they are. **Prediction:** which of the two tests passes now, and which does not? Run them.
5. Add what is missing for the other one. Do not change the title or the label program.
6. Run all the tests, save the output in `despues.txt` and run `explorar.py` again.

**To pick up later:** save `etiquetas.py` and the outputs.

## 5. The table and the checker (20 min)

1. Complete the table, with one row per piece of data. The program takes two, and the agent, another two:

   | Data | Command it formed | Fix | Test |
   | --- | --- | --- | --- |

2. **Break it on purpose.** Choose a row, undo that fix and run the tests. Does the one you wrote down fail? Put it back.
3. Run the checker from `taller05`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/05-cuando-un-dato-se-vuelve-una-orden/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\05-cuando-un-dato-se-vuelve-una-orden\comprobar.py .`

The checker works on a copy. It sends your application ordinary data and odd data, and then makes nine changes to it, one at a time: each change has to make one of your tests fail. A «Todo bien» (all fine) does not say that your table and your explanations are right.

**To pick up later:** save the table and the checker’s output.

## 6. No help: the radio station (25 min)

On paper. A fictional case. A radio station keeps the recordings of its programmes. Whoever works on a programme searches by title, chooses the order and how many to see. They can also trim a recording to use it as a preview:

```python
import subprocess
import sys

ORDENES = {"titulo": "titulo", "duracion": "duracion DESC"}


def buscar(con, programa, texto, orden, cuantos):
    filas = con.execute(
        "SELECT titulo FROM audios WHERE programa = ? AND titulo LIKE ?"
        " ORDER BY " + ORDENES.get(orden, "titulo") + " LIMIT " + cuantos,
        (programa, "%" + texto + "%"))
    return [fila[0] for fila in filas]


def recortar(titulo):
    subprocess.run([sys.executable, "recortar.py", titulo], check=True)
```

`programa` is the programme’s number, `texto` the text to look for, `orden` the order and `cuantos` how many. `LIMIT` says how many rows to return at most. `recortar.py` is used like this: `recortar.py [--segundos N] [titulo]`. Without the option, it trims 30 seconds. Without a title, it uses the last recording uploaded.

Programme 7 has three recordings: `Lluvia en el puerto`, 120 seconds long; `Tormenta`, 300, and `Viento`, 60. Programme 8 has one, `Ensayo`. Someone from programme 7 sends this:

| | `texto` | `orden` | `cuantos` |
| --- | --- | --- | --- |
| A | (empty) | `titulo` | `2` |
| B | `x' OR '1'='1` | `titulo` | `2` |
| C | (empty) | `duracion LIMIT 1` | `2` |
| D | (empty) | `titulo` | `1 + 1` |
| E | (empty) | `titulo` | `-1` |

And asks to trim two titles: F, `lluvia; touch marca.txt`, and G, `--segundos=5`.

Whoever wrote it noted: “There is no shell and the text goes with `?`, so no data can be read as a command. The only thing still pasted is the order, and that is what has to be fixed. Besides, there is a test: it searches for `x' OR '1'='1`, checks that nothing comes back, and passes”.

Hand in:

- what happens with each one, from A to G;
- a verdict on the note: which part is true and which conclusion does not follow;
- what you would fix, with what, and what you would leave as it is;
- which piece of data needs a rule as well as a parameter, and why;
- what that test really says, and which two others would be needed;
- what you cannot know from what is here.

**To pick up later:** save your answer before opening the solution.
