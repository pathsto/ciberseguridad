---
original: f99dba9ad1df
---
# Two defences against another page’s request

**Help allowed: documentation** in parts 1 to 6: the class texts, the MDN and OWASP pages that are named, and the Flask and Python documentation. They’re for looking up how something is written, not for getting the tests or the fix ready-made. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The practice adds up to 185 minutes in seven parts. You can stop at the end of any of them; the best place to split it over two days is after part 3.

**What you need.** A terminal, a text editor, a browser and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then make a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/10-un-pedido-que-no-quiso/inicial taller10
cd taller10
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. In each new terminal, go back to the folder and repeat only the line that activates.

Without `git`, download the ZIP from the repository page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We haven’t tried the practice on Windows or Mac: if something comes out differently, note it down.

The programs and the pages are in Spanish. This table says what each file is:

| File | What it is |
| --- | --- |
| `taller/proteccion.py` | The two defences, empty: today they let everything through. This is where you’ll write |
| `taller/cuenta.py` | The routes that change the email (`/correo`) and the notices (`/avisos`). You’ll change one |
| `taller/templates/` | The pages. You’ll touch `cuenta.html` and `marco.html` |
| `taller/ingreso.py` | Signing in, signing out and the session table. No need to touch it |
| `servir.py` | Opens the shop at `http://127.0.0.1:8018` and logs what each request brought |
| `otra_pagina.py` | A page that isn’t the shop’s, on port 8019 |
| `apoyo.py` | A test shop, with simulated browsers that say which page each request comes from |
| `quien_pasa.py` | Sends the same change with headers from different origins |
| `pruebas/test_origen.py` | One control. Your tests are missing |

The case, the accounts and the email addresses are fictional. Both programs listen only on your machine. This copy has flaws on purpose: don’t publish it, and use the other page only against it.

**If something fails, don’t go on to the next step.** Note down the command and the message.

- `No module named 'flask'`: the environment isn’t active in that terminal, or you still have to install.
- `No module named 'apoyo'` or `'taller'`: you’re not in the `taller10` folder.
- `Address already in use`: another program is using that port. It’s almost always another copy of `servir.py` or `otra_pagina.py` that was left open: stop it with Ctrl and C.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- You lost Ana’s password: stop `servir.py`, delete `taller.db` and open it again. It makes a new database.
- `localhost:8019` doesn’t open: try another browser, and if that doesn’t work either, use the solution’s observations for those rows.

**If you can’t install Flask,** read the programs, write the predictions, the tests and the fix all the same, and compare with the outputs and observations in the solution. In your report write “read”, not “run”.

## 1. What the browser sends (40 min)

1. On [MDN’s CSRF page](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/CSRF), read “Fetch metadata” and “Defense in depth: SameSite cookies”. Note down the two conditions under which a `Lax` cookie travels in a request that comes from another site.
2. Open one terminal for the shop and another for the other page, both with the environment active:

   ```sh
   python3 servir.py
   ```

   ```sh
   python3 otra_pagina.py
   ```

   The first time, `servir.py` makes the database and shows a random password for each account. Copy it: it won’t be shown again. The programs keep running until you stop them with Ctrl and C.
3. Sign in as `ana` at `http://127.0.0.1:8018`. Type the address like that, with numbers: to the browser, `localhost` is another name and has other cookies. Leave “Mi cuenta” (My account) open.
4. In another tab, open `http://localhost:8019`. It has three buttons: a form, a link and a form sent with `fetch`, the function a script uses to make requests. Read in `otra_pagina.py` what each one sends.
5. **Prediction.** Fill in the prediction columns before pressing anything. In “cookie”, write whether the browser sends it.

   | Cookie | Page | Button | I predict: cookie | I predict: does it change? | I saw: cookie | I saw: Sec-Fetch-Site | I saw: did it change? |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | `Lax` | `localhost:8019` | 1. form | | | | | |
   | `Lax` | `localhost:8019` | 2. link | | | | | |
   | without the attribute, just set | `localhost:8019` | 1. form | | | | | |
   | without the attribute, over two minutes old | `localhost:8019` | 1. form | | | | | |

6. Press the first button and look at two things: the new line in the `servir.py` terminal, and the email in “Mi cuenta”, after reloading it. Open the other page again and try the link. Between one try and the next, set the notices back to “si” (yes). 303 means “go to this other page”; it doesn’t say whether anything changed.
7. Now without the attribute. Stop `servir.py` and open it like this:

   ```sh
   python3 servir.py --sin-samesite
   ```

   The cookie you already have is the old one. Press “Salir” (Sign out), sign in again and, **before two minutes have passed**, send the form. Then wait until more than two minutes have passed since you signed in and send it again, without signing in again. The time is on each line: count from the `POST /ingresar`.
8. Note down the browser and its version. It’s under “About”, in the menu. Why is that needed for your table to be of use?

**If your browser shows something different from what the solution says, don’t correct it.** Write down what you saw and with which version.

**To pick up again:** save the table and the lines from `servir.py`, and stop both programs.

## 2. The same site and another origin (20 min)

1. Open both programs again, `servir.py` with no options. Sign out and sign in again, so that the cookie carries `SameSite=Lax`.
2. **Prediction.** The other page also answers at `http://127.0.0.1:8019`. It’s the same program. Will the cookie travel?

   | Cookie | Page | Button | I predict: cookie | I predict: does it change? | I saw: cookie | I saw: Sec-Fetch-Site | I saw: did it change? |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | `Lax` | `127.0.0.1:8019` | 1. form | | | | | |
   | `Lax` | `127.0.0.1:8019` | 3. fetch | | | | | |

3. Try both buttons and fill in the table. For the third, also note what the page says about the response.
4. Explain why `127.0.0.1:8019` and `127.0.0.1:8018` are the same site and two origins. Base it on which parts of the address each word compares.
5. The shop sends no CORS header. Someone says: “then the browser blocks the request”. Which line of your table contradicts that? What was it that the browser did prevent?

**To pick up again:** save the table and stop both programs.

## 3. No GET changes data (20 min)

From here on, for each rule: **first the test, then watching it fail, and only then the fix**.

1. Read the control in `pruebas/test_origen.py` and run:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `unittest` comes with Python. `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. Each dot is one that passed.
2. In `apoyo.py`, `ana.pedir(metodo, ruta, desde, **datos)` sends a request **always with the cookie**. `desde` (from) is a page’s set of headers: `PROPIA` (own), unless you say otherwise, `MISMO_SITIO` (same site) or `OTRO_SITIO` (another site). Why is it better to test the server with the cookie in place, even if a browser sometimes doesn’t send it?
3. Write two tests inside the `Origen` class:
   - after `self.ana.pedir("GET", "/avisos?recibir=no")`, Ana’s notices are still `si`. `self.taller.guardado("ana", "avisos")` reads the database;
   - Ana can change them with a `POST` to `/avisos`, which carries `recibir` in the form. Add the hidden fields to it, `**self.ana.ocultos("/avisos")`: today there are none, and you’ll need them in part 5.
4. **Prediction.** Do both fail? Run them and save the output:

   ```sh
   python3 -m unittest discover -s pruebas 2>> antes.txt
   ```

   `unittest` writes to the error output; `2>>` adds it to the end of the file.
5. Fix the route in `taller/cuenta.py` and the link in `taller/templates/cuenta.html`, which becomes a form. The route is still `/avisos`. In a form the data arrives in `request.form`, and a button with `name` and `value` sends that value.
6. Run everything again. Then look for any other route with `GET` that changes data.

**To pick up again:** save the files. It’s a good place to stop.

## The shop’s rules

| What is looked at | Rule, for every request that isn’t `GET`, `HEAD` or `OPTIONS` |
| --- | --- |
| Where it came from | If it brings `Sec-Fetch-Site`, it has to say `same-origin`. If it doesn’t, `Origin` has to be the shop’s. If it brings neither, it’s rejected |
| The token | Each session has one, at random. Every form of someone who has signed in carries it, and it has to be the one of that same session |
| What it answers | 403, and it changes nothing |

When signing in there’s no session or token yet: that form is left to the first rule. Another application could decide otherwise. These are this shop’s rules and the ones the checker looks at.

## 4. Where the request came from (35 min)

In this part there’s no token yet. That’s on purpose: this way you see what this defence stops on its own.

1. Run `python3 quien_pasa.py > sin-defensas.txt`. `>` sends the output to a file. Why are both columns the same?
2. Write the test. It has to send `/correo` and `/avisos` from the same site, from another site, with someone else’s `{"Origin": ...}` and no `Sec-Fetch-Site`, and with `{}`, neither of them. Each request expects a 403, and at the end the database has to be unchanged. Add Ana’s hidden fields to each one: once the token exists, those requests will carry **the correct one**. What is that for?
3. Also write what has to keep working: the shop’s form without `Sec-Fetch-Site` and with the shop’s `Origin`.
4. Run them with `2>> antes.txt`. `with self.subTest(...)` lets a test go on to the next case even if one fails.
5. Write `origen_propio` in `taller/proteccion.py`. `request.headers.get("Sec-Fetch-Site")` returns `None` if the header didn’t come. `request.host_url` is the shop’s address, with a slash at the end. **Start with the rule from MDN’s example,** which accepts `same-origin` and `same-site`.
6. **Prediction.** Which case will still get through? Run the tests and `python3 quien_pasa.py > regla-mdn.txt`. Explain why that example, which works where the whole site is trusted, lets `127.0.0.1:8019` in here.
7. Change it to the shop’s rule. Run the tests and `python3 quien_pasa.py > solo-origen.txt`.
8. Check it in the browser, with `servir.py` and `otra_pagina.py`: the other page’s form from both names, and the shop’s own, which has to work.

**To pick up again:** save the files and the three outputs.

## 5. One token per session (35 min)

1. In [OWASP’s CSRF guide](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), read “Synchronizer Token Pattern”. Note down three conditions the token has to meet.
2. Write the test, with `/correo` and `/avisos`. All the requests come from the application’s own page, so the first defence lets them through. There are three cases, and each one expects a 403:
   - **missing:** with no hidden fields;
   - **old:** the fields Ana had before signing out and in again;
   - **from another session:** the ones Bruno sees in their own account.

   Before sending “old”, check that those fields aren’t empty. What would happen if you didn’t look and you forgot the field in the template?
3. Run them with `2>> antes.txt`.
4. Write `token_nuevo` and `token_correcto`. `secrets.token_urlsafe(32)` gives 32 random bytes, written as text. `g.sesion["token"]` is the session’s, and `request.form.get("token", "")` is the one that arrived. Compare them with `hmac.compare_digest`, which takes the same time whether they match or not; give it both values with `.encode()`.
5. Add the field to the forms in `cuenta.html` and to the “Salir” one, which is in `marco.html`:

   ```html
   <input type="hidden" name="token" value="{{ token }}">
   ```

6. Ana’s session from part 4 is still open in `taller.db`, and it was born with an empty token. If a form arrives with no token, are they equal? Decide what `token_correcto` has to answer.
7. Run the tests and save the output in `despues.txt`, with `2> despues.txt`.
8. In the browser, sign out and in again. If “Salir” answers 403, explain why and delete the `127.0.0.1` cookie from the browser, or delete `taller.db` with `servir.py` stopped. Then change the email from “Mi cuenta”.

**To pick up again:** save the files and `despues.txt`.

## 6. What each one stops, and what neither stops (15 min)

1. **Prediction.** Put MDN’s rule back in `origen_propio`, now with the token in place. In which column of `quien_pasa.py` will it show? Run `python3 quien_pasa.py > regla-mdn-con-token.txt` and explain what you would have believed if you had looked only at the first column. Put the shop’s rule back.
2. In “Mi cuenta”, open the browser’s tools with F12 and type in the console:

   ```js
   document.querySelector("[name=token]").value.length
   ```

   It’s code running in the shop’s page. What was it able to read? If that code sent a request to the shop, with which `Sec-Fetch-Site` would it go out? With that, explain why an XSS flaw, which lets somebody else’s script run in your page, gets round both defences. Some browsers ask for confirmation before letting you paste into the console: type the line by hand.
3. Run the checker from `taller10`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/10-un-pedido-que-no-quiso/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\10-un-pedido-que-no-quiso\comprobar.py .`

The checker works on a copy. First it tries your application with its own cases. Then it makes eleven changes to it, one at a time, and with each one at least one of your tests has to fail: nine undo a rule and two reject too much. It doesn’t open a browser or look at your tables. Each line starts with `bien` (fine) or `FALLA` (fails), and it ends with “Todo bien.” (all fine) or “Para revisar” (to review) and a number.

**To pick up again:** save the checker’s output.

## 7. No help: the tool library (20 min)

On paper. Fictional case. A library lends tools through an application at `https://prestamos.example.org`. Members publish their own pages, with whatever HTML and scripts they like, at `https://foro.example.org`. The session cookie carries `Secure`, `HttpOnly`, `SameSite=Strict` and `Path=/`, and doesn’t carry `Domain`. The application sends no CORS headers. This is what runs before each route:

```python
def origen_ok(pedido):
    if pedido.method == "GET":
        return True
    sitio = pedido.headers.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio != "cross-site"
    return pedido.headers.get("Origin", "").startswith("https://prestamos.example.org")


def token_ok(pedido, base):
    if pedido.method == "GET":
        return True
    fila = base.execute("SELECT 1 FROM sesiones WHERE token = ?",
                        (pedido.form.get("token", ""),)).fetchone()
    return fila is not None
```

If either returns `False`, it answers 403. Every session has a random token, and none has an empty one. The routes are `GET /reservas/8/cancelar`, which cancels booking 8, and `POST /reservas/8/extender`, which extends it. Both check that the booking belongs to whoever has the session. Number 8 is Nora’s, who has their session open in a current browser. Dante is another member, with their own session.

| | What happens |
| --- | --- |
| A | Nora follows a link to `/reservas/8/cancelar` that is on `https://otra.example.net` |
| B | Nora follows the same link, which is on a page of the forum |
| C | A page of the forum sends, from Nora’s browser, the form to extend, with no token |
| D | Same as C, with the token Dante sees in their own session |
| E | A script on a page of the forum asks for `/reservas` with `fetch`, with the cookie, to read Nora’s token |
| F | Nora extends the booking from the application |

Whoever wrote it noted: “With `SameSite=Strict` the cookie doesn’t go out in any request built by another page. Besides, we sent the form from the forum with no token and it gave 403, so both checks work”.

Hand in:

- for each row, whether Nora’s cookie travels, what each check answers and what happens to the booking;
- the changes you would make, and which row each one corrects;
- a flaw in `origen_ok` that none of the six rows shows, and the request you would test it with;
- a verdict on the note: which part is true and which conclusion doesn’t follow;
- what you can’t know from what’s here.

**To pick up again:** save your answer before opening the solution.
