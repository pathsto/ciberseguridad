---
original: d2fb93c83af3
---

A theatre’s costume store lends costumes and keeps the body measurements of the people who act. Each company should see what is its own, and today it sees too much. You look for every path, close them where they start and leave tests that warn you if one opens again.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Do parts 1, 2 and 3, which use class 3. Parts 4, 5 and 6 use classes 1, 2 and 4, to go deeper: you can skip them. The essential one takes about 80 minutes.
-->

- **Help allowed: documentation.** Classes 1 to 4 and Python’s documentation, for [sqlite3](https://docs.python.org/3/library/sqlite3.html) and [unittest](https://docs.python.org/3/library/unittest.html), are fine. The assistant is optional and only comes in once you have finished.
- **Where it is done.** On your computer, with Python 3.9 or later. There is nothing else to install.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case, with made-up people and data. A theatre’s costume store lends costumes to outside companies. Each loan keeps the play, the garment, the days, the deposit and the measurements of whoever will wear it. There are three roles:

- **company** (`compania`): asks for costumes for its plays. There are two accounts, `Telón de Barro` and `La Otra Pata`;
- **seamstress** (`costurera`): alters the garments of all the companies;
- **manager** (`encargada`): hands out the costumes and takes them back.

These are the theatre’s rules:

1. A company sees, searches, counts, downloads and changes only its own loans. If it asks for someone else’s by number, the application answers `404`, the same as if it did not exist.
2. The seamstress and the manager see the loans of all the companies.
3. Measurements are changed by the company, in its own loans, and by the seamstress, in any loan. Not by the manager.
4. Only a company requests a loan, and it goes under its own name. The play’s title has between 1 and 80 characters, not counting spaces at the ends. The garment is in the catalogue. The days are a whole number between 1 and 30. The deposit is the one in the catalogue.
5. Only the manager records a return and sees the accounts’ phone numbers.
6. Each account changes its own phone number, and nothing else about itself.
7. A route that has no written rule is closed to every account.

When a role cannot do something, the answer is `403`. When a value is no good, it is `400`. In both cases, the database stays as it was.

## The files

- [`roperia.py`](roperia.py): the application, with its faults put there on purpose.
- [`pruebas.py`](pruebas.py): for your tests. It comes with one written.

Download both from here or from “Working files”, further up. Make two folders, `recibido` (received) and `mio` (mine), with a copy of both files in each. In `recibido`, `roperia.py` is not touched. Open the terminal in one of them and run `python3 pruebas.py`; on Windows, `py pruebas.py`. It has to end in `OK`.

The application does not use Flask, so there is no need to install it, and it does not open any port. Routes are registered with `@ruta`. The function `pedir` does what Flask’s test client did: it sends a request on behalf of an account that has already signed in, and returns the code and the answer. This request brings the list for `Telón de Barro`, which is account 1:

```python
import roperia

con = roperia.nueva()
print(roperia.pedir(con, 1, "GET", "/prestamos"))
```

Values go as text, like those from a form: `roperia.pedir(con, 1, "GET", "/prestamo", id="1")`.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `cuentas`, `prendas`, `prestamos` | accounts, garments, loans |
| `obra`, `prenda`, `dias`, `sena`, `medidas` | play, garment, days, deposit, measurements |
| `estado`: `afuera`, `devuelto` | state: out, returned |
| `nombre`, `rol`, `telefono` | name, role, phone number |
| `ruta`, `pedir`, `quien`, `datos` | route, make a request, who is asking, the data sent |
| `/prestamos`, `/prestamo`, `/buscar` | loans, one loan, search |
| `/planilla`, `/resumen`, `/medidas` | sheet to download, summary, measurements |
| `/pedido`, `/devolucion` | new request, return |
| `/telefonos`, `/mi-cuenta` | phone numbers, my account |

## What to do

**1. The paths.** Look at these six routes: `/prestamos`, `/prestamo`, `/buscar`, `/planilla`, `/resumen` and `/medidas`. Through some of them, a company reaches the other one’s loans. Find them all. For each one write:

- the exact request and from which account;
- what it answered or what was changed, and which piece of someone else’s data is seen or can be worked out;
- the line of the program that allows it.

**2. The fix.** In `mio`, correct the program so that it keeps rules 1 and 2 on those six routes.

- Leave `nueva`, `pedir` and `ruta` with their names and with what they receive. Inside, you can change whatever you need. Keep answering in the same shapes too: a list of loans, one loan or `{"afuera": number}`.
- For a company, its loans come from the account that signed in. If the request brings another company, it changes nothing. In `/planilla`, the seamstress and the manager still choose a company with `compania`.
- Saving measurements in a loan that does not exist answers `404` too.

**3. The tests.** In `pruebas.py`, write tests for the paths you found.

- Each one has to **fail with the program you received and pass with yours**. Use the same `pruebas.py` in both folders and write down what each one gave.
- Check what has to keep working as well: that each company reaches its own loans and that the staff reach all of them. Otherwise a program that always refuses would pass.
- When the request changes something, look at the database as well as the answer. That is what `self.prestamo(number)` is for.

**4. The routes and the requirements<!-- con-niveles  (to go deeper)-->.** Whoever made the application left this note:

> Routes: `/prestamos`, `/prestamo`, `/buscar`, `/resumen`, `/medidas`, `/pedido` and `/mi-cuenta`.

- Take the list from the program and write down which routes are missing from the note. For each one, say which rule or rules cover it.
- Write a requirement for each of rules 1, 3, 4, 5, 6 and 7, in the form from class 1: “[who] cannot [do what], and you can tell because [what is seen]”. One case of each rule is enough.

**5. The new request<!-- con-niveles  (to go deeper)-->.** Look at `/pedido`. Correct it so that it keeps the values in rule 4: which title, which garment, how many days and which deposit. Write the tests, with what is refused and what has to get in. A title such as “¿Y si O'Hara vuelve? 🎭” is correct. If the request brings a deposit, you can refuse it or ignore it: what matters is that it is not saved.

**6. The roles<!-- con-niveles  (to go deeper)-->.** Enforce rules 3 to 7 in a single place, before reaching each route’s function. Rule 6 also needs you to watch which fields are saved: if one arrives that does not belong, you can refuse the request or ignore the field. A number that does not exist answers `404` in `/devolucion` too. Write the tests, with what each role can and cannot do, and one for rule 7.

## What you submit

A single text with the six parts<!-- con-niveles , or the first three in the essential version-->: the paths, `roperia.py` corrected, your tests with what they gave in each folder, and what parts 4 to 6 ask for. The program and the tests go in only once, with everything inside.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the paths, a program that keeps the rules, a complete set of tests you can run against yours and the faults to put back in.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**. Parts 5 and 6 are a single objective.
3. **Find the fact in your work that shows it** and check it:
   - **A path:** make the request again in `recibido`.
   - **Your program:** run your tests and the ones in the solution.
   - **Your tests:** put one fault at a time into your program and see whether one of them notices it.
   - **A requirement:** see whether you could write the test from what it says.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all five objectives are “achieved”** and you have checked one case of each.<!-- con-niveles  In the essential version the first three count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the beginning of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all six parts<!-- con-niveles , or the first three if you did the essential version,--> in a single message.
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something when it did not, or call something achieved when it is not. Do not believe it without looking:

- **If it says your program fails,** ask it for the exact case. Write it as a test and run it.
- **If it says a test of yours does not show anything,** ask it which bad program passes it all the same. Make that change in yours and try.
- **If it says “achieved”,** check one case yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You cannot find another path.** Look at where the company comes from in each query: the account that signed in, the request or nowhere? Go back to [reading 1 of class 3](../../clases/03-de-quien-es-esta-reparacion/lectura-1.en.md).
- **The query names the company and still shows too much.** Read how `AND` and `OR` are grouped. Go back to [reading 2 of class 3](../../clases/03-de-quien-es-esta-reparacion/lectura-2.en.md).
- **The test gives `ERROR` instead of `FAIL`.** The program stopped before reaching what you wanted to check. Read the last line of the message. Go back to [reading 2 of class 2](../../clases/02-el-servidor-no-puede-confiar/lectura-2.en.md).
- **Your requirement is vague.** See whether “you can tell because” names something that is seen: a code, a list or a value in the database. Go back to [reading 1 of class 1](../../clases/01-que-puede-salir-mal/lectura-1.en.md).
- **You do not know where to put the permissions by role.** Look for the one place every request goes through. Go back to [reading 2 of class 4](../../clases/04-cada-rol-y-cada-campo/lectura-2.en.md).
- **You do not know how to limit the fields.** Go back to [reading 3 of class 4](../../clases/04-cada-rol-y-cada-campo/lectura-3.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the program and the tests are our own. Looking for an item among those of whoever signed in, from [Insecure Direct Object Reference Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), and denying by default, from [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summarised in our own words. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2, which is only linked.
