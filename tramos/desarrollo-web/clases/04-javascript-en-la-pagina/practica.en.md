---
original: bac951f662ce
---
# The filter and the new row

**Help allowed: documentation** in parts 1 to 3 and 5: the texts of the class and the MDN pages that are linked. In part 4 too, for looking up how something is written, not for getting the program ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them and go on another day.

**What you need.** An up-to-date browser, a text editor and Python 3.10 or later, on any system. Check the version with `python3 --version`. On Windows, type `py` where it says `python3`. We have not tested the practice on Windows or on a Mac: if something comes out differently, write it down.

**The files.** Download the repository and copy the starting files to a new folder, for example `web04`:

```sh
git clone https://github.com/pathsto/ciberseguridad
mkdir web04
cp ciberseguridad/tramos/desarrollo-web/labs/04-filtro-y-fila/inicial/* web04/
cd web04
```

`git clone` downloads the repository, `mkdir` creates the folder, `cp` copies the files and `cd` goes in. Without `git`, download the ZIP from the repository’s page and copy that folder by hand. The cases and the data are fictional. The files keep their names and messages in Spanish; here is what each one is:

| File | What it is |
| --- | --- |
| `arreglos.html` and `nuevo.html` | The cooperative’s two pages, ready-made: the list of repairs and the full form. The list also has a quick form for adding one |
| `estilos.css` | The look of both |
| `arreglos.js` | The list’s program. **It is the one you are going to write** |
| `comparar.py`, `comparar.js` and `comparar.html` | The program for part 2, in both languages, and the page that runs the second one |
| `pruebas.html` and `pruebas.js` | The same list, with a program that uses it and checks your `arreglos.js` |

On the list page, “Mostrar” is show, with the options “Todos” (all), “Nuevos” (new), “En curso” (in progress) and “Cerrados” (closed). The columns are number, repair, area and status. “Carga rápida” is the quick form and “Agregar”, its button. The notice says “Se ven 2 de 3.” (2 of 3 are shown) or “Ningún arreglo coincide.” (no repair matches). In the code, `filtro` is filter, `filas` is rows, `aviso` is notice, `resumen` is summary, `elegido` is chosen, `visibles` is visible and `coincide` is matches.

You are going to edit `arreglos.js` and, in part 2, `comparar.js`. There is no need to touch the others. Open the pages with a double click: the address starts with `file://` and no server is needed. After each change, **save the file and reload the page**.

**If something fails, do not go on to the next step.** Open the console with `F12` and read the first error: it gives the file and the line. The exact words change in each browser; these are Chrome’s.

- `____ is not defined`: there is still a gap to complete.
- The console is empty and the filter does nothing: check the name of the event and that `filtrar` goes without parentheses in `addEventListener`.
- `Unexpected end of input` or `Unexpected token`: there is a brace or a parenthesis missing or left over. Look for the pair of each one.
- `null` in the message: the program looked for an element and did not find it. Compare the `id` with the one in `arreglos.html`.
- You changed something and it looks the same: check that you saved and that the tab is from the `web04` folder.

**If you cannot open a browser or run Python,** write the program and the predictions anyway, and compare them with the results in the solution. Write “read”, not “run”.

## 1. Reading the sources (25 min)

In MDN’s [JavaScript language overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Language_overview), read “Variables”, “Control structures” and “Functions”. In [Introduction to events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events), read “Using addEventListener()” and “Preventing default behavior”. Answer in your own words and copy the short sentence you rely on:

1. Which three words declare a variable, and with which one can it not be given another value?
2. What does a function without a `return` return?
3. Which two things does `addEventListener()` receive in the button example?
4. In the form example, when is `preventDefault()` called, and what does it prevent?
5. The page says that that check is weak. What would it let through?

If a page does not open, answer from the readings and write down that you did not check it against the source.

## 2. The same program in two languages (30 min)

1. Open `comparar.py` and `comparar.js` side by side. They count dry plant pots (`macetas`, pots; `seca`, dry; `regada`, watered). For each line of Python, write down the JavaScript one that does the same and **what changed in the writing**. Which lines of JavaScript have no partner?
2. **Prediction.** What will each one show? Run `python3 comparar.py`. For the other one, open `comparar.html` and look at the console.
3. These are four versions of `comparar.js`. Each one has **a single change** from the original. Before trying any of them, write what will come out in the console with each one, and why:

   | Version | Change |
   | --- | --- |
   | 1 | `return total;` with four more spaces of indentation, without moving it to another line |
   | 2 | `for (const estado in lista)` |
   | 3 | `let total = "0";` |
   | 4 | `if (estado = buscado)` |

4. Try them one at a time: make the change, save, reload `comparar.html`, write down what you see and **go back to the original** before the next one.
5. Choose two. What would have happened with the same change in Python? If you are not sure, try it in `comparar.py`.

**To pick up again:** save the comparison and the table with what you predicted and what you observed.

## 3. The filter (30 min)

Open `arreglos.html`. You see the list, and the filter does not work yet.

1. Look at the console and relate the error to the code.
2. Read the whole of `arreglos.js`. In `arreglos.html`, find which `value` each option of “Mostrar” has and which `data-estado` each row has.
3. **Prediction.** With the filter finished, how many rows will be shown and what will the notice say with each option?

   | I choose | Rows I expect | Notice I expect | Rows I saw | Notice I saw |
   | --- | --- | --- | --- | --- |
   | Todos | … | … | … | … |
   | En curso | … | … | … | … |
   | Cerrados (a single repair) | … | … | … | … |
   | Nuevos (no match) | … | … | … | … |

4. Complete the four gaps, `____`:
   - `coincide` is true if the row has to be shown. “Todos” has `value=""`: with that option, all of them match.
   - `fila.hidden` is true if the row has to be hidden.
   - If it matches, there is one more in view.
   - The name of the event is missing.
5. Try the four options and complete the table. Go back to “Todos” at the end: did all three appear?
6. With “Cerrados” chosen, open the browser’s inspector (“Inspector” or “Elements”) and look for the rows you cannot see. Are they there?

**To pick up again:** save `arreglos.js` and the table.

## 4. Adding a row (45 min)

Before writing, try the quick form as it is. **Prediction:** what happens when you type a title and press “Agregar”? Check it and go back.

Now write the program, at the end of `arreglos.js`. There is no step-by-step guide: this is what it has to do.

- When the quick form is sent, the page does not go away.
- The new row appears **at the very top**, because the list goes from newest to oldest. It has four cells:
  - under “N.º”, the text `sin guardar` (not saved);
  - the title and the area that were entered;
  - `Nuevo` (new).
- It has its `data-estado`, like the others, so that the filter recognises it.
- What you see and the notice always match the option chosen in “Mostrar”, also right after adding.
- The title field is left empty for the next one.
- With the title empty, nothing is added. The `required` is already in the HTML.

1. First write the steps in order, on paper or in comments.
2. **Prediction.** Before testing, write what you expect in these cases. Then try them.

   | Case | What I expect | What I saw |
   | --- | --- | --- |
   | Title “Timbre roto” (broken doorbell), with “Todos” | … | … |
   | Then, choosing “Nuevos” | … | … |
   | Another repair, with “Cerrados” chosen | … | … |
   | Empty title | … | … |

3. Answer: why does it say `sin guardar` and not the number 4? What could go wrong if the program made it up?

**To pick up again:** save `arreglos.js`, the steps and the table.

## 5. A repair called `<b>gotera</b>` (30 min)

`gotera` is a leak, and `Canilla <la del patio>` is “Tap <the courtyard one>”.

1. Find the line in your program that puts the title in its cell. You are going to test it in two ways: with `textContent` and with `innerHTML`.
2. **Prediction.** Complete the second and third columns before testing.

   | Title | With `textContent` I expect | With `innerHTML` I expect | I saw with `textContent` | I saw with `innerHTML` |
   | --- | --- | --- | --- | --- |
   | `Timbre roto` | … | … | … | … |
   | `<b>gotera</b>` | … | … | … | … |
   | `Canilla <la del patio>` | … | … | … | … |

3. Try the three titles each way. After changing the program, save and reload.
4. **Choose one** and leave it in the program. Write the reason and which row of the table shows it. Which of the three titles was no use for deciding?
5. **Prediction.** Add a repair. What will happen on reloading? And on going to “Cargar un arreglo” (add a repair) and coming back with the “Arreglos” link? Check both.
6. Explain, in two or three sentences, why the row disappears. Name what your program changed and what it did not.
7. Run the checker from the `web04` folder. Write down first what you expect it to say:

   ```sh
   sh ../ciberseguridad/tramos/desarrollo-web/labs/04-filtro-y-fila/check.sh .
   ```

   On Windows: `py ..\ciberseguridad\tramos\desarrollo-web\labs\04-filtro-y-fila\comprobar.py .`

   It uses your program in Chrome, Chromium or Edge, without opening a window. If it does not find any of them, or if it does not start, open `pruebas.html` with your browser: it runs the same tests and shows the result at the bottom. Each line starts with `bien` (fine) or with `FALLA` (failure).
8. Use the page once more, with the console open: filter, add and filter. It has to stay **without errors**.

If you come back with the “Back” button, the row may still be there. Some browsers keep the page for a while just as you left it. It is not a place where it is saved: reload and you will see.

**To pick up again:** save `arreglos.js`, the table, the explanation and the checker’s output.

## 6. No help: the radio station’s greetings (20 min)

On paper. Fictional case. A community radio station has a page with a table of greetings: Who, Greeting and Status. The presenter opens it on the studio’s computer and copies into it, with a form, the greetings that come in by phone. The program on the page adds them to the table and sends nothing anywhere. There are four proposals (`quien` is who, `saludo` is greeting, `fila` is the row and `estado` is the status cell):

- **A.** When there are no greetings, `aviso.innerHTML = "<strong>Todavía no hay saludos.</strong>";` (“There are no greetings yet.”)
- **B.** When adding, `fila.innerHTML = "<td>" + quien.value + "</td><td>" + saludo.value + "</td><td>Nuevo</td>";`
- **C.** To mark one as read, on the row: `fila.textContent = fila.textContent + " (leído)";` (“(read)”)
- **D.** To mark one as read, on the status cell: `estado.textContent = "Leído";` (“Read”)

The coordinator wrote: “A and B use `innerHTML`: they are sent back. C and D use `textContent`: they are accepted. And with D, whoever presents the evening programme, from home, will see which ones have already been read”. Decide on each proposal by what it says it does (“When adding”, “To mark one as read”), and answer separately what the note promises. Hand in:

- your decision on each proposal, with the reason and what you would see in a case that shows it;
- for the ones you send back, how to get what they wanted;
- which part of the note is true and which two conclusions do not follow;
- what you cannot know from what is here.

**To pick up again:** save your answer before opening the solution.
