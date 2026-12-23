---
original: 5bb6450964be
---
# The two repair pages

**Help allowed: documentation** in parts 1 to 5: the texts of the class and the MDN pages that are linked. They are for looking up how something is written, not for getting the pages ready-made. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them and go on another day.

**What you need.** A browser, a text editor and Python 3.10 or later, on any system. Check the version with `python3 --version`. On Windows, type `py` where it says `python3`. We have not tested the practice on Windows or on a Mac: if something comes out differently, write it down.

**The files.** Download the repository and copy the starting files to a new folder, for example `web02`:

```sh
git clone https://github.com/pathsto/ciberseguridad
mkdir web02
cp ciberseguridad/tramos/desarrollo-web/labs/02-dos-paginas/inicial/* web02/
cd web02
```

Without `git`, download the ZIP from the repository’s page and copy that folder by hand. The cases and the data are fictional. The files keep their names and messages in Spanish; here is what each one is:

| File | What it is |
| --- | --- |
| `revisar.py` | The program that counts fields without a label. One function is missing |
| `prueba.html` | A form for offering a plant, with well and badly labelled fields, to test the program |
| `taller.html` and `taller.css` | Someone else’s page, for part 5: signing up for a bookbinding workshop |

You are going to create `arreglos.html`, `nuevo.html` and `estilos.css` in the same folder. To see a page, open it with a double click or drag it to the browser: the address starts with `file://`. No server is needed. After each change, save the file and reload the page.

**If something fails, do not go on to the next step.** Write down what you did and what you saw.

- You see the code instead of the page: the file was saved as `arreglos.html.txt` or with formatting. Use a code editor or a plain text one.
- `ñ` or accented letters come out wrong: the `charset` is missing or the file is not saved as UTF-8.
- The styles change nothing: check that `estilos.css` is in the same folder, with that exact name in the `<link>`, and that every `{` has its `}`.
- From some point on, the whole page is bold or inside a link: a closing tag is missing a little further up.
- `NameError: name '____' is not defined`: the function in `revisar.py` still has to be completed.

**If you cannot open a browser or run Python,** write the pages and the predictions anyway, and compare them with the results in the solution. Write “read”, not “run”.

## 1. Reading the sources (20 min)

In MDN’s [Structuring documents](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents), read “HTML for structuring content”. In [Responsive web design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design), read “Media Queries” and “The viewport meta tag”. Answer in your own words and copy the short sentence you rely on:

1. Why is it not enough for each part to stand out by its colour and its size?
2. Which elements does it name for the header, the navigation and the main content?
3. Which two conditions does the first media query in the text set?
4. What width does a phone assume if the `viewport` is missing, and why?

If a page does not open, answer from the readings and write down that you did not check it against the source.

## 2. Two pages without styles (45 min)

Write them by hand, without copying and pasting. Do not write `estilos.css` yet, but leave the `<link>` that asks for it in place.

**`arreglos.html`, the list.** Start from the skeleton in reading 1. It has to have:

- language, `charset`, `viewport`, a `<title>` of its own and the `<link>` to `estilos.css`;
- a `<nav>` with links to the two pages;
- a `<main>` with a single `<h1>` and a table with a `<caption>`, `<th>` headers and these repairs:

| No. | Repair | Area | Status |
| --- | --- | --- | --- |
| 4 | Courtyard tap, spare part CANILLA_PATIO_2026_0017_B | Courtyard | New |
| 3 | Dead light bulb in the corridor | Stairs | In progress |
| 2 | Water leak under the sink | Laundry | In progress |
| 1 | Loose tile in the entrance | Entrance | Closed |

**`nuevo.html`, the form.** With the same in the `<head>`, a different `<title>` and the same `<nav>`. Inside `<main>`, a single `<h1>` and a form with `method="post"` and `action="/arreglos"`:

- `titulo` (title): one line, required;
- `sector` (area): to choose among the four areas in the table;
- `detalle` (detail): several lines;
- each field with its `<label>`, tied with `for`, and its `name`;
- a `<button>` to save.

1. **Prediction.** Before opening them, draw on paper how each one will look without a style sheet.
2. Open them and compare.
3. On the list page, mark five things that stand out even though you have not written any styles, and which element does it.
4. **Prediction.** In `nuevo.html`, what will happen if you press the button with the title empty? And with the title filled in? Check it and go back.

**To pick up again:** save the two pages and your drawing.

## 3. The program that counts (25 min)

1. Read `revisar.py`. `Lector` (reader) goes through the page and builds two lists. The word `class` groups functions that share data, and here it is already written: it is enough to understand what it leaves in `campos` (fields) and in `destinos` (the targets of each `for`).
2. **Prediction.** Read `prueba.html` and write, for each field, whether it has a label and what the program will say: `nombre` (name), `correo` (email), `telefono` (phone), `comentario` (comment) and `turno` (time of day). Why does `origen` (origin) not show up?
3. Complete `campos_sin_etiqueta` (fields without a label): replace `____`. It receives the two lists and returns a list with the `name` of each field whose `id` is not in `destinos`, in the order in which they appear.
4. Check it:

   ```sh
   python3 revisar.py prueba.html
   ```

   The output says how many fields there are (*campos*) and how many have no label (*sin etiqueta*).

5. The program is wrong about one of the fields. Which one, and why? Relate it to the two ways of tying a label.
6. **Prediction** and check with your own page: `python3 revisar.py nuevo.html`.

**To pick up again:** save `revisar.py` and the two outputs.

## 4. The style sheet and the four tests (45 min)

1. Write `estilos.css`, no longer than 80 lines. Do not touch the meaning of the HTML: you may only add `class` attributes. It has to have:
   - a limit on the width of the content, without fixing it;
   - lines in the table that help you follow each row;
   - each label on a line of its own and fields that do not go past the width of the page;
   - a clear focus marker;
   - a media query that gives the table more space when there is room.
2. **Prediction.** Copy the table and fill in the second column before testing. There are four tests per page; the one on labels does not apply to the list.

   | Test | What I expect | `arreglos.html` | `nuevo.html` |
   | --- | --- | --- | --- |
   | It makes sense without the style sheet | … | … | … |
   | `Tab` gets to everything and you can see where the focus is | … | … | … |
   | Clicking each label activates **its** field | … | does not apply | … |
   | At 320 pixels there is no need to scroll sideways | … | … | … |

3. Test:
   - **No styles.** Comment out the `<link>` line: `<!-- <link rel="stylesheet" href="estilos.css"> -->`. Reload, read the page and remove the comment.
   - **Keyboard.** Reload, click once on an empty area at the start and go on with `Tab` alone. Write down, in order, each element that receives the focus.
   - **Labels.** Click the text of each one and look at which field becomes active.
   - **320 pixels.** In Chrome or Edge, open the developer tools with `F12` (on a Mac, `Cmd` + `Option` + `I`) and click the phone icon; in Firefox, `Ctrl` + `Shift` + `M` (on a Mac, `Cmd` + `Option` + `M`). Set a width of 320 and try to scroll sideways.
4. If something does not pass, fix it and repeat all four: one fix may break another test. The spare part row is usually the first to fail.
5. Run the checker from the `web02` folder, and write down first what you expect it to say:

   ```sh
   sh ../ciberseguridad/tramos/desarrollo-web/labs/02-dos-paginas/check.sh .
   ```

   On Windows: `py ..\ciberseguridad\tramos\desarrollo-web\labs\02-dos-paginas\comprobar.py .`

Each line starts with `bien` (fine) or with `FALLA` (failure). The checker does not open a browser: it does none of the four tests for you.

**To pick up again:** save the pages, the style sheet and the finished table.

## 5. Someone else’s page (25 min)

Fictional case. Someone made the page for signing up for a bookbinding workshop and says it is ready, because the program gives a good result. On the page, “Nombre” is name, “Correo” is email, “Turno” is time of day and “Anotarme”, sign me up.

1. Run `python3 revisar.py taller.html` and write down the output.
2. Open it and put it through the four tests. It has **five mistakes**, and none of them shows up in that output. For each one, write down which test showed it, what you saw and which line causes it.
3. Fix them in `taller.html` and `taller.css` and repeat the tests.
4. Choose one and write why the program does not see it. Could it be counted with another rule? What would that rule let through?

Do not go on until you have all five. If one is missing, repeat the tests without looking at the code.

**To pick up again:** save the corrected page and your five notes.

## 6. No help: the film club’s listings (20 min)

On paper. Fictional case. A film club’s listings have an `<h1>`, an `<h2>` per day, a table with the columns Film, Time and Tickets (“Available” or “Sold out”) and a form with one field and a `<button>`. Today they pass the four tests. There are four proposals:

- **A.** In the HTML, add `class="par"` to every other row. In the CSS, give those rows a very light grey background, to make the lines easier to follow.
- **B.** In the HTML, change the `<h2>` elements to `<h4>`, because the letters of the days are too large.
- **C.** Only in the CSS, hide the Tickets column and write the sold-out showings, which already have `class="agotada"`, in dark red.
- **D.** Only in the CSS, make the button taller and as wide as the page.

The coordinator wrote: “A and B touch the HTML, so they change the meaning: they are sent back. C and D touch only the CSS: they are accepted”. Hand in:

- your decision on each proposal, with the reason and the test that would show it. Send back the ones that take something away from someone even when they are done well, not the ones you would do differently;
- for the ones you send back, how to get what they wanted without losing anything;
- which part of the note is true and which conclusion does not follow;
- what you cannot know from what is here.

**To pick up again:** save your answer before opening the solution.
