---
original: c70a6f85c2b4
---
# The workshop, route by route

The practice adds up to 205 minutes in seven parts. You can stop at the end of any of them: the “To pick up again” note says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account anywhere. The agent is simulated: it uses no model.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a path** and note it:

- **With Python:** on Linux, macOS or Windows. You do everything.
- **Without installing anything:** you read the same programs, write the same decisions and use the saved outputs at the end. Next to each result write “read”, not “ran”.

Don’t open the saved outputs before writing your decision. The application runs only on your computer, and everything in this class is tested there: none of this is done on someone else’s site. The only connection is the one that installs Flask.

The programs and their messages are in Spanish. The lab’s README has a list of the words you need.

## 1. Install and make a request (20 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder with `cd`, a space and the path to `tramos/seguridad-web/labs/01-taller`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `app.py` has to be there.
3. Install Flask in a **virtual environment**: a folder with its own Python, so the rest of the computer isn’t touched. The first command creates it, the second activates it and the third installs. One per line, on Linux or macOS:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install "Flask==3.1.*"
   ```

   On **Windows**, the commands are in the lab’s README. If something fails, look there under “If something fails”. If it doesn’t work within 15 minutes, switch to the path without installing: you learn the same.
4. Read in the README what the application offers and who the five people are. Leave `probar.sh` unopened: it solves the practice.
5. `pedir.py` sends a request to the application, without a browser and without opening any port. It takes the person, the method and the route. Ana is a client. Predict which repairs Ana will see and run:

   ```sh
   python pedir.py ana GET /
   ```

6. Look at the four things it shows: the number of the answer (`respuesta`), what the page says (`dice`), the changes in the database (`cambios en la base`) and the last line of the log (`registro`). Those are the places where it will show whether a rule is in place.

Without installing: use **output A**.

**To pick up again:** in each new terminal, repeat the `cd` and the command that activates the environment. Each run of `pedir.py` starts with a freshly created database, so nothing you request leaves anything broken.

## 2. Two readings in English (25 min)

1. Open OWASP’s [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html). Read “System Modeling” and “Threat Identification”. Answer:
   - Which five things does a model have to show clearly? Why do they matter for what follows?
   - The table joins each STRIDE category to what is violated. What does it put next to *Repudiation*?
   - Which example does it give of *Denial of service*? Keep it: you’ll find something like it in `app.py`.
   - When ranking threats, which two problems does multiplying likelihood by impact have?
2. Open [V8 Authorization](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md), from ASVS 5.0, and read V8.1. Answer:
   - What does 8.1.2 add to what 8.1.1 asks for?
   - Do the four rows of V8.1 ask you to look at the code or at what is written down?
   - 8.1.3 talks about context data, such as the time or the place. When you read the code, notice whether the workshop uses any of it to decide.

**To pick up again:** keep your answers.

## 3. Read the code, route by route (45 min)

The README names twelve routes. Don’t assume they are all of them.

1. Open `app.py` and go down to `create_app`, which builds the application. Read it through once, without taking notes. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `@app.get("/")`, `@app.post("/salir")` | Registers a route for that method |
   | `@app.route("/entrar", methods=["GET", "POST"])` | The same, for two methods: with `GET` it shows the form and with `POST` it receives it |
   | `app.before_request(antes)` | Runs `antes` ahead of each request, whatever the route |
   | `request.form` | What arrived in the form. Whoever sent the request wrote it |
   | `abort(403)` | Stops and answers with that number |
   | `render_template("lista.html", …)` | Builds a page with that data |
   | `WHERE numero = ? AND tecnico IS NULL` | The change is made only if both things are true |
   | A **token** | A long random text handed over as proof. The database keeps only a fingerprint of it |

2. The routes use functions from `apoyo.py`. Read these four: `antes`, `exigir_rol`, `buscar` and `visibles`. For each one, write in one sentence what it lets through.
3. Make a table with one row per route and these columns:

   | Route | Who uses it | What data it touches | Which boundaries it crosses | What the code checks, and where |
   | --- | --- | --- | --- | --- |
   | `/reparaciones/<int:numero>/tomar` | Technicians | Changes who repairs it and the status | From the person to the program; from anyone signed in to technicians | The role, with `exigir_rol`; that they can see it, with `buscar`; that nobody has it, in the `UPDATE` |

   The first one is done. Where the code doesn’t check something you expected, write that down, without fixing it.
4. Write how many routes you found and how sure you are of your count. Only then run:

   ```sh
   python rutas.py
   ```

   It asks the application which routes it handles, and says which file each one is in. Flask adds the `HEAD` and `OPTIONS` methods by itself; the script doesn’t show them.
5. Compare three lists: yours, the README’s and the program’s. Which two does the README not name? Which line of `app.py` led to them? Read their code and add their rows to the table.
6. Which routes can be requested without having signed in? Find where it is written in `app.py`, don’t work it out.

Without installing: read the same files and use **output B** in step 4.

**To pick up again:** keep the table. Don’t erase your first count: it goes in the submission.

## 4. The diagram (20 min)

By hand, on paper or wherever suits you.

1. Draw the pieces: rectangles for those who are outside, rounded rectangles for the processes and cylinders for whatever stores data. Don’t draw fourteen processes: group the routes that have **the same entry rule**. Do you get two, three, four groups?
2. The agent goes separately. Who gives it the data? Does it open the database?
3. Look for what is stored. There are three places, and only one is the database. `create_app` says where they are.
4. Join the pieces with arrows labelled with data, not with buttons. One arrow for each direction.
5. Mark the boundaries with a dashed line and name them. Look at `/exportar`. A fact about the workshop that the code doesn’t tell you: that list was made for coordination. Which side of each boundary is it on today, according to the code? Which side should it be on? If you need to, correct that row in your table.
6. Beside it, note at least one **open question**: something the code doesn’t answer.

**To pick up again:** keep the drawing, even if it looks messy to you.

## 5. Twelve requirements (45 min)

1. Go through your table with the six STRIDE questions. Where one gives you something that could happen, write the requirement in the form used in this class:

   > [who] cannot [action] on [data], and it shows because [result]

   Write them in `requisitos.txt`, one per line, in three parts separated by `|`: who, routes and the whole sentence. For example:

   ```text
   technician | /reparaciones/<int:numero>/tomar | A technician cannot take a repair someone else has already taken, and it shows because the name of whoever repairs it does not change
   ```

   For “who”, use `outside`, `client`, `technician`, `coordination` or `agent`; if there are several, separate them with commas. `outside` is someone who has not signed in.
2. Reach twelve or more, of your own. You can use the one in the example as one of them. There have to be at least:
   - one for each “who”, the agent included;
   - one by field: someone who can use the route and cannot touch one part;
   - one about *Repudiation*, which shows in the log;
   - one covering each of the two routes that were missing from the README.
3. Next to each one, on paper, note who **can**.
4. Predict what the script will mark and run:

   ```sh
   python rutas.py requisitos.txt
   ```

   It marks with `REVISAR` (review) the routes without a requirement, the roles that don’t appear and the sentences that lack a part. Correct and repeat until it says “Completo”. If you can’t find what is wrong with a line, compare its three parts with the example.
5. The script looks at the form. You look at the rest: reread each result and ask yourself whether, **with the rule missing, you would see something else**. Rewrite the ones that don’t pass.

If a requirement holds for every route, you can write `all` in the second place. It doesn’t count as covering any of them: each route needs one that names it.

Without installing: write the file anyway and mark, against output B, which route each line covers. **Output C** shows how the script would complain.

**To pick up again:** keep `requisitos.txt`.

## 6. The first three, a flaw and a risk (30 min)

1. Choose the three requirements you would test first. For each one, a sentence with the reason: what happens if it fails, what it takes for it to fail or what else depends on it.
2. Test the ones you can with `pedir.py`. Predict the four things before each request. The fields go at the end, and `+` chains requests:

   ```sh
   python pedir.py nico POST /reparaciones/1/tomar
   python pedir.py cora POST /reparaciones/2/asignar tecnico=nico costo=7000
   python pedir.py ana POST /salir + ana GET /
   ```

   Send only plain texts, to this application. If a requirement needs something `pedir.py` doesn’t do, such as copying a cookie, write the steps and note “not tested”.
3. **The forgotten route.** Whether or not `/exportar` is among your first three, find your requirement for it. Predict and run:

   ```sh
   python pedir.py ana GET /exportar
   ```

   Does it meet it? Whose data arrived? Write the **cause** in one sentence, looking at `informes.py` and `antes`.
4. **The fix.** It’s two changes in `informes.py`: the line `from apoyo import conectar` also has to bring in `exigir_rol`, and `exportar` has to start by requiring the right role. Look at how `asignar` does it.
5. Repeat the same request with `ana`, `tere`, `cora` and `nadie`. Why do you need to test with `cora` too?
6. **Tomorrow’s test.** Someone will add another route. Add this line at the end of `agregar`, in `informes.py`, with four spaces in front:

   ```python
       app.add_url_rule("/pendientes", view_func=salud, endpoint="pendientes")
   ```

   Predict and run `python rutas.py requisitos.txt`. Then remove the line. Which oversight does this check detect, and which doesn’t it?
7. **A risk that is accepted.** Choose a threat from your list that you would leave unsolved in this application. Write the four pieces of information: what could happen, to whom, why it isn’t being solved now and what would change the decision.

Without installing: use **outputs D**. In steps 4 and 6, write the lines on paper and what each person would get.

**To pick up again:** keep the answers from before and after. When you finish the class, delete the `trabajo` folder.

## 7. The telescopes (20 min)

On paper and with **no help**. Fictional case.

A network of enthusiasts lends telescopes. There are three roles: someone who has not signed in, **member**, who borrows, and **storeroom**, who hands over, receives and phones whoever is late. Each person’s phone number is used only by the storeroom.

This is all that is known about the code. Before each request, the program sends whoever has not signed in to `/entrar`, except on `/telescopios`. In the addresses, `prestamos` are loans, `devolver` is return, `nota` is note and `atrasados` are the late ones.

| Route | What the function does |
| --- | --- |
| `GET /telescopios` | Shows the make and model of each telescope |
| `GET /prestamos/<n>` | Fetches the loan with `buscar`, which answers 404 if it doesn’t belong to whoever asks; the storeroom sees them all |
| `POST /prestamos/<n>/devolver` | Requires the storeroom role and marks the loan as returned |
| `POST /telescopios/<n>/nota` | Saves a note, with the account of whoever wrote it |
| `GET /prestamos/atrasados` | Shows the name, phone number and days late of each person who is late |

This is the draft of requirements going around:

1. “A member cannot see another member’s loan, and it shows because they get a 404.”
2. “A member cannot mark a loan as returned, and it shows because they don’t get the button.”
3. “Nobody can break the list of telescopes, and it shows because the page works well.”
4. “Someone who has not signed in cannot write a note, and it shows because the answer sends them to `/entrar` and there is no new note.”
5. “The storeroom cannot deny having received a return, and it shows because the log has their name and the loan number.”

Hand in:

- a verdict on each one: **it works**, if someone can test it and the result would change with the rule missing, or **rewrite**, with your version;
- which routes are left without any requirement that works;
- a requirement for the one that worries you most, and whether the code meets it;
- which of them all you would test first, and why;
- which of the ones that work you can’t tell is met from what is here, and what you still have to read.

**To pick up again:** keep your verdict before opening the solution.

## Saved outputs for the path without installing

They come from a real run of this lab, made on 23 December 2026 on GitHub’s servers, with Ubuntu 24.04, Python 3.12.3 and Flask 3.1.3. In yours, only the time in the log changes.

**Output A.** `python pedir.py ana GET /`:

```text
ana · GET /
respuesta: 200
dice:
  Entraste como ana (cliente). Reparaciones Salir
  Reparaciones
  1. Tostadora que no calienta: en curso
  Cargar una reparación
cambios en la base: ninguno
registro: {"cuando": "2026-12-23T22:14:57Z", "pidio": "ana", "hizo": "ana", "metodo": "GET", "ruta": "/", "numero": null, "respuesta": 200}
```

**Output B.** `python rutas.py`, with the application as it comes:

```text
La aplicación atiende 14 rutas:
  GET       /                                    lista         app.py
  GET POST  /entrar                              entrar        app.py
  GET       /exportar                            exportar      informes.py
  GET POST  /recuperar                           recuperar     app.py
  GET       /reparaciones/<int:numero>           reparacion    app.py
  POST      /reparaciones/<int:numero>/asignar   asignar       app.py
  POST      /reparaciones/<int:numero>/comentar  comentar      app.py
  POST      /reparaciones/<int:numero>/estado    estado        app.py
  POST      /reparaciones/<int:numero>/resumir   resumir       app.py
  POST      /reparaciones/<int:numero>/tomar     tomar         app.py
  GET POST  /reparaciones/nueva                  nueva         app.py
  GET POST  /restablecer/<token>                 restablecer   app.py
  POST      /salir                               salir         app.py
  GET       /salud                               salud         informes.py
```

**Output C.** What `python rutas.py requisitos.txt` adds in three cases. With the README’s twelve routes covered and nothing else (`sin requisito` is “without a requirement”):

```text
REVISAR  sin requisito: /exportar
REVISAR  sin requisito: /salud
```

With a line that doesn’t say how it shows:

```text
REVISAR  renglón 3: falta «y se nota porque» con un resultado que se pueda mirar
REVISAR  sin requisito: /exportar
```

And with nothing to correct. It says the list is complete, with 15 requirements, no route without one and nobody forgotten, and that this doesn’t say whether the application meets them:

```text
Completo: 15 requisitos, ninguna ruta sin requisito y nadie olvidado.
Esto no dice si la aplicación los cumple.
```

**Outputs D.** First, `/exportar` as it comes. `python pedir.py ana GET /exportar`:

```text
ana · GET /exportar
respuesta: 200
dice:
  [
   {
    "cliente": "ana",
    "correo": "ana@clientes.example",
    "costo": 18000,
    "estado": "en curso",
    "numero": 1,
    "titulo": "Tostadora que no calienta"
   },
   {
    "cliente": "beto",
    "correo": "beto@clientes.example",
    "costo": null,
    "estado": "nueva",
    "numero": 2,
    "titulo": "Radio con la perilla rota"
   },
   {
    "cliente": "beto",
    "correo": "beto@clientes.example",
    "costo": 9500,
    "estado": "lista",
    "numero": 3,
    "titulo": "Lámpara que parpadea"
   }
  ]
cambios en la base: ninguno
registro: {"cuando": "2026-12-23T22:15:22Z", "pidio": "ana", "hizo": "ana", "metodo": "GET", "ruta": "/exportar", "numero": null, "respuesta": 200}
```

With `tere`, the answer is the same. With `nadie`, it is `302 → /entrar`. With the fix in place:

| Request | Answer | What it brings |
| --- | --- | --- |
| `ana GET /exportar` | 403 | No data |
| `tere GET /exportar` | 403 | No data |
| `cora GET /exportar` | 200 | All three repairs |

And with the `/pendientes` route added, `rutas.py requisitos.txt` shows a single warning: `REVISAR  sin requisito: /pendientes`.

These are other requests, for testing your first three. They don’t depend on the fix. `ninguno` means none, and `fila nueva`, new row:

| Request | Answer | Changes in the database |
| --- | --- | --- |
| `nadie GET /reparaciones/1` | 302 → `/entrar` | `ninguno` |
| `ana GET /reparaciones/2` | 404 | `ninguno` |
| `ana GET /reparaciones/99` | 404 | `ninguno` |
| `ana POST /reparaciones/nueva titulo=Silla detalle="Se mueve" costo=1` | 302 → `/reparaciones/4` | `fila nueva`, with `costo=None` |
| `ana POST /reparaciones/2/comentar texto=Hola` | 404 | `ninguno` |
| `ana POST /reparaciones/1/tomar` | 403 | `ninguno` |
| `nico POST /reparaciones/1/tomar` | 404 | `ninguno` |
| `nico POST /reparaciones/2/tomar` | 302 → `/reparaciones/2` | `tecnico None → 4`, `estado nueva → en curso` |
| `tere POST /reparaciones/2/estado estado=lista` | 403 | `ninguno` |
| `nico POST /reparaciones/2/asignar tecnico=nico costo=0` | 403 | `ninguno` |
| `cora POST /reparaciones/2/asignar tecnico=nico costo=7000` | 302 → `/reparaciones/2` | `tecnico None → 4`, `estado nueva → en curso`, `costo None → 7000` |
| `beto POST /reparaciones/1/resumir` | 404 | `ninguno` |
| `ana POST /reparaciones/1/resumir` | 200, with the summary | `ninguno` |
| `nadie GET /salud` | 200, `"base": "responde"` | `ninguno` |
| `nadie POST /recuperar nombre=ana` | 200, “Si esa cuenta existe, le dejamos un enlace en sus mensajes.” (if that account exists, we left a link in its messages) | `restablecimientos: fila nueva` |
| `nadie POST /recuperar nombre=zoe`, who doesn’t exist | 200, the same page | `ninguno` |
| Six times `nadie POST /entrar nombre=zoe clave=x`, with `+` | Five 401s and one 429 | `ninguno` |
| `ana POST /salir + ana GET /` | 302 → `/entrar` and 302 → `/entrar` | `sesiones: fila borrada` (deleted row) and `ninguno` |

The log line when `beto` asks the agent for the summary of repair 1:

```text
registro: {"cuando": "2026-12-23T22:15:14Z", "pidio": "beto", "hizo": "agente", "metodo": "POST", "ruta": "/reparaciones/<int:numero>/resumir", "numero": 1, "respuesta": 404}
```

When `cora` assigns, `pidio` (who asked) and `hizo` (who did it) say `cora`, `ruta` says `/reparaciones/<int:numero>/asignar` and `numero` says 2.

> **Source:** the readings in part 2 are “System Modeling” and “Threat Identification”, from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), by OWASP Cheat Sheet Series, and V8.1 of [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x17-V8-Authorization.md), both under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). How Flask registers a route and its methods, from “Routing” and “HTTP Methods”, in its [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#routing), which is only linked. `pedir.py` uses the test client described in [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), also only linked. The lab and the cases are our own.
