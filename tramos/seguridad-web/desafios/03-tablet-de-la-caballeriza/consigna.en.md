---
original: a1cfe05c9eab
---

At a stable, several people use the same tablet to authorise expenses. They sign out and believe their account is closed. You show what fails in the session, fix it on the server and leave tests that warn you if it happens again.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Do parts 1, 2 and 3, which use class 9. Parts 4 and 5 use classes 8 and 10, to go deeper: you can skip them. The essential one takes about 80 minutes.
-->

- **Help allowed: documentation.** Classes 8 to 10 and Python’s documentation, for [secrets](https://docs.python.org/3/library/secrets.html), [hashlib](https://docs.python.org/3/library/hashlib.html) and [unittest](https://docs.python.org/3/library/unittest.html), are fine. The assistant is optional and only comes in once you have finished.
- **Where it is done.** On your computer, with Python 3.9 or later. There is nothing else to install.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case, with made-up people and data. A stable looks after horses that belong to other people. Each owner signs in with their email, sees the expenses for their horse and authorises them: the shoeing, a vaccine. They do it from their phone or from the tablet at the entrance, which everyone uses.

This is what the stable wants. First, the **session**:

1. On signing in, the application gives a new identifier. The one the browser brought stops working.
2. Signing out closes that session on the server. The ones the same person has on other devices carry on.
3. Changing the password closes all the sessions of that account. Whoever changed it stays in, with a new identifier.
4. A session expires after 20 minutes without use. It also expires 6 hours after signing in, even if it is used. The server decides.
5. What is in the `sesiones` table is not enough to get in.
6. The cookie cannot be read by a script, travels only over HTTPS and does not go in a `POST` that comes from another site.

Then, **sign-in and recovery**<!-- con-niveles  (to go deeper)-->:

7. When signing in with a wrong password and when asking for a link, the answer is the same whether or not there is an account with that email: the same code and the same text. When signing in, the same work too.
8. On the third failure in a row with the same email, there is a wait of 20 seconds. Each failure after that doubles the wait, up to 10 minutes. While it lasts, the answer is `429`, also with the right password, and those attempts neither count nor make it longer. Signing in correctly sets the count back to zero.
9. The link to recover the password expires after 15 minutes, works once and only for the account that asked for it. What is in the `enlaces` table is not enough to use it. When the password is changed with it, the account’s sessions are closed, its other links stop working and the wait ends.

And **requests**<!-- con-niveles  (to go deeper)-->:

10. A `GET` does not change any expense or any password. Authorising is a `POST`.
11. A `POST` is accepted only if it came from one of the stable’s pages. It is valid when `Sec-Fetch-Site` says `same-origin`. If that header does not come, it is valid when `Origin` is `https://caballeriza.example`. If neither of the two comes, or they say something else, it answers `403` and changes nothing.

## The files

- [`caballeriza.py`](caballeriza.py): the application, with its faults put there on purpose.
- [`pruebas.py`](pruebas.py): for your tests. It comes with one written and a pretend browser.

Download both from here or from “Working files”, further up. Make two folders, `recibido` (received) and `mio` (mine), with a copy of both files in each. In `recibido`, `caballeriza.py` is not touched. Open the terminal in one of them and run `python3 pruebas.py`; on Windows, `py pruebas.py`. It has to end in `OK`.

The application does not use Flask, so there is no need to install it, and it does not open any port. `Navegador`, in `pruebas.py`, keeps the cookie it receives and sends it with each request. These steps sign in with Irma’s account, copy her cookie to another browser and look at the expenses from there:

```python
import caballeriza
from pruebas import IRMA, Navegador

servidor = caballeriza.Servidor()
tablet = Navegador(servidor)
print(tablet.entrar(IRMA))
copia = Navegador(servidor, tablet.cookie)
print(copia.pedir("GET", "/gastos"))
```

There are two accounts, Irma’s and Saúl’s. The passwords are in `pruebas.py`. The clock is `servidor.ahora`, in seconds: to make ten minutes go by, add 600 to it. `servidor.correos` keeps the emails that went out, and `servidor.trabajo` counts how many times the slow function for passwords was used.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `cuentas`, `sesiones`, `enlaces`, `intentos`, `gastos` | accounts, sessions, links, attempts, expenses |
| `correo`, `clave`, `sal`, `codigo` | email, password, salt, code |
| `creada`, `vista`, `vence`, `fallas`, `hasta` | created, last seen, expires, failures, until |
| `ahora`, `trabajo`, `correos`, `lenta` | now, work, emails, slow |
| `quien`, `trae`, `abrir_sesion`, `guardar_clave` | who is asking, what the browser brings, open a session, save the password |
| `/entrar`, `/salir`, `/gastos`, `/autorizar` | sign in, sign out, expenses, authorise |
| `/clave`: `actual`, `nueva` | change the password: current, new |
| `/olvide`, `/recuperar` | I forgot it, recover |
| `Navegador`, `cabeceras`, `ultima` | browser, headers, last one |
| `adentro` | a browser that has already signed in |

## What to do

**1. The six rules.** The program you received breaks rules 1 to 6. For each one write:

- the steps that show it, with what it answered. For 5, what is in the table; for 6, the `Set-Cookie` header;
- the line, or what is missing and where;
- what someone can do, and what they need to have to do it.

A comment in the program says `dura 20 minutos` (“it lasts 20 minutes”). Explain why that does not keep rule 4.

**2. The fix.** In `mio`, correct the program so that it keeps rules 1 to 6.

- The cookie is still called `sesion`. The routes, the data they receive and what they answer when everything goes well do not change.
- You can change the tables and add functions. `lenta`, `guardar_clave`, `ahora`, `trabajo` and `correos` stay as they are.
- One account’s sessions do not affect another’s.

**3. The tests.** In `pruebas.py`, write tests for rules 1 to 6.

- Each one has to **fail with the program you received and pass with yours**. Use the same `pruebas.py` in both folders and write down what each one gave.
- Check what has to carry on as well: the session that is used every so often, the one on the phone when someone signs out on the tablet, the one of whoever changed the password and the one of the other account. Otherwise a program that always closes everything would pass.

**4. Signing in and recovering<!-- con-niveles  (to go deeper)-->.** Correct `/entrar`, `/olvide` and `/recuperar` so that they keep rules 7, 8 and 9. The table `intentos` is already there, and nobody uses it. Write the tests.

**5. The request nobody meant to make<!-- con-niveles  (to go deeper)-->.** Correct the program so that it keeps rules 10 and 11 on **every** route, also on those added later. Write the tests. `Navegador.pedir` sends `Sec-Fetch-Site: same-origin`; to send others, pass it `cabeceras`:

```python
tablet.pedir("POST", "/salir", {"Sec-Fetch-Site": "cross-site"})
```

## What you submit

A single text with the five parts<!-- con-niveles , or the first three in the essential version-->: the six rules, `caballeriza.py` corrected and your tests with what they gave in each folder. The program and the tests go in only once, with everything inside.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the faults, a program that does what is asked, a complete set of tests you can run against yours and the faults to put back in.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A broken rule:** repeat the steps in `recibido`.
   - **Your program:** run your tests and the ones in the solution.
   - **Your tests:** put one fault at a time into your program and see whether one of them notices it.
   - **A time:** add up the seconds you moved the clock forward.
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

- **You do not know how to show rule 1.** Start with a `Navegador` that already brings a cookie, put there by someone else. Go back to [reading 2 of class 9](../../clases/09-la-sesion/lectura-2.en.md).
- **The session expires, but it is not renewed when it is used.** They are two different time limits and they need two saved times. Go back to [reading 3 of class 9](../../clases/09-la-sesion/lectura-3.en.md).
- **If you save a hash in the table, nobody can get in.** You also have to hash what the cookie brings before searching. Go back to [reading 1 of class 9](../../clases/09-la-sesion/lectura-1.en.md).
- **The wait gives away which accounts exist.** Look at which email you count by. Go back to [reading 2 of class 8](../../clases/08-entrar-y-recuperar/lectura-2.en.md).
- **You do not know when the link is used up.** Go back to [reading 3 of class 8](../../clases/08-entrar-y-recuperar/lectura-3.en.md).
- **You do not know which headers to accept.** Go back to [reading 2 of class 10](../../clases/10-un-pedido-que-no-quiso/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the program and the tests are our own. Changing the identifier on sign-in, the two time limits and closing on the server, from [Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summarised in our own words. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2, which is only linked.
