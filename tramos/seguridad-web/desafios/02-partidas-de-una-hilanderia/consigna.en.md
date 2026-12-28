---
original: 06dec7da2935
---

A spinning mill receives texts from outside workshops and uses them to search, print labels and build pages. In some places, the text ends up in charge. You find them, keep the data apart from the command and leave tests that warn you if they get mixed again.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Do parts 1, 2 and 3, which use class 5. Parts 4 and 5 use classes 6 and 7, to go deeper: you can skip them. The essential one takes about 80 minutes.
-->

- **Help allowed: documentation.** Classes 5 to 7 and Python’s documentation, for [sqlite3](https://docs.python.org/3/library/sqlite3.html), [subprocess](https://docs.python.org/3/library/subprocess.html) and [argparse](https://docs.python.org/3/library/argparse.html), are fine. The assistant is optional and only comes in once you have finished.
- **Where it is done.** On your computer, with Python 3.9 or later. There is nothing else to install.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case, with made-up data. A spinning mill sells dyed wool in lots. Each lot is entered by the dyer who made it, from their own workshop: name, colour, kilos, a note and the address of their page. In the office they search for a lot, sort the list, save a filter by colour, print labels and look at the page for each lot.

The dyers are people from outside. This is what the office wants:

1. What a dyer writes, or what is typed into a search box, **is data**. It never decides what the application does.
2. **Any text is valid** in the name, the colour and the note: with apostrophes, quotes, hyphens, `&` or `<`. It is saved, searched and shown as it was written.
3. A lot with `publica = 0` is a recipe being tried out. It does not appear in any search, list, filter or page. Its label can be printed.
4. The list is sorted by `nombre` or by `kilos`, from lowest to highest.
5. The workshop’s page is an address that starts with `https:` or `http:`. If something else arrives, the text is shown, with no link.
6. Even if one day someone forgets to take care of a text on a page, the browser does not run anyone else’s code.

## The files

- [`hilanderia.py`](hilanderia.py): the application, with its faults put there on purpose.
- [`rotulo.py`](rotulo.py): the program that makes a label. It belongs to another team and is not touched.
- [`pruebas.py`](pruebas.py): for your tests. It comes with two written and a page reader.

Download all three from here or from “Working files”, further up. Make two folders, `recibido` (received) and `mio` (mine), with a copy of the three in each. In `recibido`, `hilanderia.py` is not touched. Open the terminal in one of them and run `python3 pruebas.py`; on Windows, `py pruebas.py`. It has to end in `OK`.

The application does not use Flask, so there is no need to install it, and it does not open any port. The function `pedir` does what the test client did: it returns the code, the answer and the headers. Values go as text.

```python
import hilanderia

con = hilanderia.nueva()
print(hilanderia.pedir(con, "GET", "/buscar", texto="Mus"))
```

There are two functions already written, with no faults, that do what Jinja did in the classes: `escapar(texto)` and `para_script(dato)`, which is like `tojson`.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `partidas`: `nombre`, `color`, `kilos`, `nota`, `taller`, `publica` | lots: name, colour, kilos, note, workshop, public |
| `filtro`, `orden`, `rotulo` | filter, order, label |
| `ruta`, `pedir`, `datos`, `cabeceras` | route, make a request, the data sent, headers |
| `/partida`, `/buscar`, `/lista` | a lot, search, list |
| `/filtro`, `/mi-filtro`, `/rotulo` | save the filter, my filter, label |
| `escapar`, `para_script` | escape, for a script |
| `--muestra`, `MUESTRA GRATIS` | sample, free sample |
| `Lector`: `etiquetas`, `textos`, `atributos`, `dato` | reader: tags, texts, attributes, data |
| `cargar` | enter a lot |

## What to do

**1. The places.** Look at the queries and the call to `rotulo.py`: they are the routes `/partida` (`POST`), `/buscar`, `/lista`, `/filtro`, `/mi-filtro` and `/rotulo`. In several, a text from someone else is read as part of the command. Find them all. For each one write:

- who wrote that text and when;
- the exact request, or requests, and what happened that should not have;
- the line where the data and the command mix. If the text comes in through one route and gets mixed in another, the fault is where it gets mixed.

In one of the places, the data can take control in **two different ways**. Look for both. Only try harmless texts, such as `echo HOLA`.

**2. The fix.** In `mio`, correct those routes.

- In queries, whatever comes from outside travels apart from the command. Escaping by hand is not valid, and deleting characters breaks rule 2. `%` and `_` acting as wildcards in the search box does not count as a fault.
- For `/lista`, if an order that does not belong arrives, you can answer `400` or use the usual one.
- The name reaches `rotulo.py` without going through a shell, and the label shows the whole name, also if it starts with a hyphen.
- Leave `nueva` and `pedir` with their names and with what they receive, and keep returning the same for correct requests.

**3. The tests.** In `pruebas.py`, write tests for the places you found.

- Each fault has to be noticed by a test that **fails with the program you received and passes with yours**. Use the same `pruebas.py` in both folders and write down what each one gave.
- Check as well that correct texts keep working: at least an apostrophe in a search, both orders, a saved filter and a name that starts with a hyphen. Otherwise a program that refuses anything unusual would pass.

**4. The page<!-- con-niveles  (to go deeper)-->.** `GET /partida` builds a page with the dyer’s texts. In some places they are escaped correctly; in **four** the escaping is missing or not enough. Find them, correct them according to the place and write a test for each one. `Lector`, which is already in `pruebas.py`, reads the page like a browser: it gives you the tags with their attributes, the texts and the data the script receives.

**5. The second layer<!-- con-niveles  (to go deeper)-->.** There is a content policy, and today it blocks nothing.

- Make **every** response carry, the `404` and `500` ones too: `Content-Security-Policy` with `script-src` and a new nonce per response, `object-src 'none'` and `base-uri 'none'`; and `X-Content-Type-Options: nosniff`. On a response with no scripts, `script-src 'none'` is valid too.
- The “Avisar” (Notify) button has to keep working with the policy in place.
- Write the tests.
- Answer in one or two sentences: if tomorrow someone forgets to escape the note, what does the policy prevent and what does it not?

## What you submit

A single text with the five parts<!-- con-niveles , or the first three in the essential version-->: the places, `hilanderia.py` corrected, your tests with what they gave in each folder, and what parts 4 and 5 ask for. The program and the tests go in only once, with everything inside.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the places, a program that does what is asked, a complete set of tests you can run against yours and the faults to put back in.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A place:** make the request again in `recibido`.
   - **Your program:** run your tests and the ones in the solution.
   - **Your tests:** put one fault at a time into your program and see whether one of them notices it.
   - **The page:** look at it as text, or save it to a file and open it in the browser.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all five objectives are “achieved”** and you have checked one case of each.<!-- con-niveles  In the essential version the first three count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the beginning of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all five parts<!-- con-niveles , or the first three if you did the essential version,--> in a single message.
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something when it did not, or call something achieved when it is not. Do not believe it without looking:

- **If it says your program fails,** ask it for the exact case. Write it as a test and run it.
- **If it says a test of yours does not show anything,** ask it which bad program passes it all the same. Make that change in yours and try.
- **If it says “achieved”,** check one case yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know whether a place is wrong.** Ask yourself the three questions: who reads it, which part is from someone else and whether it travels separately. Go back to [reading 1 of class 5](../../clases/05-cuando-un-dato-se-vuelve-una-orden/lectura-1.en.md).
- **The order does not accept a `?`.** That is how it is: a column’s name is not a value. Go back to [reading 2 of class 5](../../clases/05-cuando-un-dato-se-vuelve-una-orden/lectura-2.en.md).
- **You removed the shell and a name with a hyphen still fails.** `rotulo.py` reads it as one of its options. Go back to [reading 3 of class 5](../../clases/05-cuando-un-dato-se-vuelve-una-orden/lectura-3.en.md).
- **You escaped a text and it still gets out.** Look at which part of the page it lands in: an attribute without quotes, an address and a script are handled differently. Go back to [reading 2 of class 6](../../clases/06-texto-ajeno-en-la-pagina/lectura-2.en.md).
- **The button stops working with the policy.** Go back to [reading 2 of class 7](../../clases/07-cabeceras-que-limitan/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the programs and the tests are our own. Keeping data apart from the command, from [Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html); the content policy as a second layer, from [Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html); both by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summarised in our own words. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2, which is only linked.
