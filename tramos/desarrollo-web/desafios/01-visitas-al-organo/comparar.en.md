---
original: 796d5b895abd
---

It follows the same order as the assignment: you can read one part and fix yours before moving on to the next. If you use an assistant, it also helps you check what it answers.

<!-- con-niveles
**If you did the essential version,** go straight to part 4: it is the only one that counts.
-->

## 1. The requests

**a. The first time.** There are five files:

| Requested | What names it |
| --- | --- |
| `visitas.html` | the address the person opened |
| `organo.css`, `visitas.js` and `tubos.jpg` | `visitas.html` |
| `papel.png` | `organo.css`, in `url("papel.png")` |

`historia.html` is named and not requested: it is a link, and nobody followed it. `/reservas` is not requested either until someone sends the form. If you added `favicon.ico`, that is fine too: the browser may request it on its own.

**b. The two 404s.** Without `papel.png`, the background picture is missing. Without `favicon.ico`, the little picture on the tab. Everything else works: each request has its own response.

**c. No: the styles were used the second time too.** `10:05:41 "GET /papel.png" 404` shows it. Only `organo.css` names that file, so the browser read it. It used the copy it had stored, without asking, and that is why there is no request. “It is not in the log” is not enough to answer, one way or the other.

**d. The two bookings.** The form uses `get`, so the data ends up in the address. Reloading repeats that `GET`, and the server stores it again.

- In the form: `<form method="post" action="/reservas">`.
- On the server: store only when a `POST` arrives. A `GET` to `/reservas` stores nothing. Without this, the old address, kept in the history or in a link, goes on creating bookings.
- **It is not impossible.** `POST` promises nothing about repeating: if the same submission arrives twice, the server can store two. It happens, for example, when you reload the answer to a `POST`: the browser usually asks first and, if you agree, sends it again. Class 7 shows how to avoid that case.

**Objective 1 is “achieved”** with the five files and what names them, the two 404s, the `papel.png` line, the two changes and the “no” at the end. Changing only the form is not enough.

## 2. The page

| | How it ends up | Which test shows it |
| --- | --- | --- |
| 1 | `<h1>Visitas al órgano de tubos</h1>` | Without the style sheet, the title is one more line of text |
| 2 | `alt="El frente del órgano: once tubos de metal, con los más altos en el medio"` (the front of the organ: eleven metal pipes, with the tallest ones in the middle) | Read the `alt` without seeing the photo: “foto1” says nothing |
| 3 | `<td class="completa">Completa</td>` and `<td class="libre">Hay lugar</td>` (there is room), in the five rows | Without the style sheet, the “Lugares” column is empty |
| 4 | `<label for="celular">Celular</label>` | Click “Celular”: the “Nombre” field is activated |
| 5 | `<input id="celular" name="celular" type="text">` | Send it and look at what arrives: the cell phone is not in the log |
| 6 | `<button type="button" id="vaciar">Vaciar la lista</button>` | `Tab` never reaches “Vaciar la lista” |
| 7 | Remove `outline: none`, or put in a mark that can be seen: `:focus-visible { outline: 3px solid #b3261e; }` | Move along with `Tab`: you cannot see where the focus is |
| 8 | `main { max-width: 40rem; }`, or remove the width | Narrow the window to 320: you have to scroll sideways |

**These work too:** other words in the `alt` and in the places column, in Spanish or in English; an icon with text; `<button>` without `type`; and keeping the color classes. The color can stay if it goes along with the text.

**These look fine and are not enough:**

- Adding `tabindex="0"` to the `<div>`. It gets the focus, but neither `Enter` nor the space bar activates it.
- Adding a media query and leaving `width: 640px` for the narrow screen too.
- Swapping the colors for others. Without the style sheet, the column is still empty.
- Putting a `placeholder` on the cell phone and leaving the wrong `for`.

**Objective 2 is “achieved”** with the eight things, each with its line and a test that shows it. It can be a different test, if the problem really is noticeable there.

## 3. The program

**a. The five rows are shown and the notice says “Visitas: 5”.** `filtrar()`, with parentheses, ran once on opening and nothing was left listening.

**b. No row is shown, and the notice says “Visitas: 2”.** “Jueves” hid the Saturdays. “Sábado” hid the Thursdays, and nobody showed the Saturdays again. The count adds up the ones that match, whether they are in view or not.

**c. It reads “Coro : 3” and “Ana: 2”, and the total says “Personas: 032”.** `innerHTML` took `<norte>` for a tag and did not draw it. The total started at the number 0, and `0 + "3"` gives `"03"`. Then `"03" + "2"` gives `"032"`.

**d. The five fixes:**

| How it ends up | Which case shows it |
| --- | --- |
| `dia.addEventListener("change", filtrar);` and, on another line, `filtrar();` | Choose “Jueves”: nothing changes |
| `fila.hidden = false;` at the beginning of the `else` | Choose “Jueves” and then “Sábado” |
| `function (evento) {` and, inside, `evento.preventDefault();` | Press “Sumar”: the page reloads and the list is lost |
| `item.textContent = quien.value + ": " + personas.value;` | Add `Coro <norte>` |
| `sumadas = sumadas + Number(personas.value);` | Add 3 and then 2 |

The first one is two lines. Without `filtrar();`, the notice is empty when the page opens, and it has to say how many visits are shown.

With everything fixed, in **b** the two Saturdays are shown and the notice says “Visitas: 2”. In **c** it reads “Coro <norte>: 3” and “Ana: 2”, and the total says “Personas: 5”.

**These work too:** `fila.hidden = dia.value !== "" && fila.dataset.dia !== dia.value;`, showing all the rows before filtering, or counting the ones left in view. Deleting the `<` and `>` signs is **not** valid: the page promises to show what was typed. Reloading loses the list even with everything fixed, and that is not an error: the case says so.

**Objective 3 is “achieved”** with answers a, b and c, the five fixes with their case, and the two predictions at the end.

## 4. The changes

**a. Three commits.** One per reason, even though two of them are in the same file:

| What goes in | Message, for example |
| --- | --- |
| `folleto.txt`: Sábados, from 11:00 to 10:00 | Move Saturday to 10: the tower closes at 11 |
| `folleto.txt` **and** `cartel.txt`: puerta de la torre | Change the meeting point: the side door is under repair |
| `guia.txt`: Al final, apagar el motor | Remind the guide to switch off the motor: it was left on one night |

For the first one:

```text
git add -p folleto.txt       y to the Saturday hunk, n to the other one
git diff --staged            "Sábados: 11:00" goes out, "Sábados: 10:00" comes in, and nothing else
git commit -m "Move Saturday to 10: the tower closes at 11"
```

The order of the three does not matter. If you started with the meeting point, the answer to each hunk is the other way round, `cartel.txt` goes in too, and both of its changes have to show. It is fine to undo one line by hand, save the other one and type it again. Separating the sign from the leaflet is **not** valid: it is the same change, and if only one of them is undone, the two texts send people to different doors.

**b. The two files.** First, **change the email password**. Three people have the history, and `tubo-8812` is in it. Then:

```text
(write pedidos.csv and acceso.txt in .gitignore, one per line)
git rm --cached acceso.txt
git add .gitignore
git commit -m "Stop tracking the bookings and the email password"
```

`pedidos.csv` never went in: `.gitignore` is enough. `acceso.txt` was already tracked, so without `git rm --cached` it would go on being saved. With `--cached`, the file stays in the folder. **A new commit does not change the old ones:** `git show c2e9adb:acceso.txt` still shows the password. That is why what helps is that it no longer opens anything. Doing it in two commits is fine, and so is doing it before part a.

**c. The price.** `bfaa285` has two reasons: the price and the limit of 15.

```text
git revert --no-commit bfaa285
(in guia.txt, type "Contar cuánta gente sube. No más de 15 a la vez." again)
git add guia.txt
git diff --staged            "Entrada general: 950" goes out, "Entrada general: 800" comes in, and nothing else
git commit -m "Take admission back to 800: fewer people came at 950"
```

With `git revert --no-edit bfaa285` and nothing else, the guide loses the limit of 15 the fire department asked for. The price would be right, and that is why it is easy to miss.

**These work too:** correcting the 950 in `folleto.txt` by hand and saving it in a commit with its reason, or undoing the whole commit and putting the limit back in another commit right after. The changes from part a go first: with those files unsaved, Git refuses to do the `revert`. Rewriting the history or taking the files back to `5cb6057` is not valid: the rest would be lost.

**d. The history,** if you followed that order:

```text
Take admission back to 800: fewer people came at 950
Stop tracking the bookings and the email password
Remind the guide to switch off the motor: it was left on one night
Change the meeting point: the side door is under repair
Move Saturday to 10: the tower closes at 11
Precios nuevos
Pasar el jueves a las 18: a las 17 hay ensayo
Primera versión del folleto, el cartel y la guía
```

“Precios nuevos” **is still there**: undoing adds a commit, it does not delete any. The files say `Entrada general: 800`, `Sábados: 10:00` and “Contar cuánta gente sube. No más de 15 a la vez.”.

**Objective 4 is “achieved”** with one commit per reason and a message that says it; what you expected to see before saving; the password changed first; the two files out of the new commits and still in the folder; the price at 800 with the limit in place; and the three commits from the beginning in the history.

## What to do next

- **<!-- con-niveles Your version's objectives--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> are “achieved”:** the challenge is complete.<!-- con-niveles  In the essential one, it is the fourth.--> Keep your work.
- **One is “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the specific case and follow it yourself.

> **Source:** the case and the solutions are our own. The Git steps were run in a repository with these texts. The page's program was run, before and after the fixes, against a small imitation of the page made for testing it, not in a browser. That `POST` is not idempotent and `GET` is, from “[Safe, idempotent, and cacheable request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)”, on MDN; that `git revert` requires having no unsaved changes, from [its manual](https://git-scm.com/docs/git-revert); that `.gitignore` does not remove what is already tracked, from [gitignore](https://git-scm.com/docs/gitignore). Linked only.
