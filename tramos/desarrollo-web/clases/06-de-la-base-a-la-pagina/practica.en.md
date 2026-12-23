---
original: 4eb2ed79238a
---
# The repairs, stored

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative shows on a page the **repairs** that need doing. The application is in Spanish: its word for repair is *arreglo*; `titulo`, `detalle`, `sector`, `estado`, `creado_por` and `creado_en` are title, detail, area, state, created by and created on; and the states `nuevo`, `en_curso` and `cerrado` are new, in progress and closed. **A request** is always an HTTP request. The application already works, with the data in a Python list. You’re going to move it to a database.

You need Python 3.10 or later, a browser and the Internet to install Flask once. After that, everything runs on your machine. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install it, use the **saved output** at the end: still write your code and your predictions before looking at it, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README. The data are made up and can be loaded again with one command: if the database is left in a bad state, close the server, delete `arreglos.db` and repeat from part 2, step 5.

## 1. Read and prepare (30 min)

1. Read “Connect to the Database” in [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), from Flask’s tutorial. Copy the sentence that says what the connection is tied to in a web application.
2. Read “Create the Tables” on the same page. Look for which lines of `schema.sql` would lose data if the command is run twice. Which other sentence in the code warns that this will happen? Write it down: in part 4 you decide what to do instead.
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into `tramos/desarrollo-web/labs/06-de-la-base-a-la-pagina`, build your copy and go into it. `en` asks for the table and the messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   **From here on, everything runs in `trabajo`.**
4. Create a **virtual environment**, a folder with its own Python and its own packages, and activate it. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   In that terminal, `python` becomes the environment’s. If you open another one, activate it there too. Install Flask 3.1.3 and the packages it needs, with the versions and fingerprints listed in `requirements.txt`:

   ```sh
   python -m pip install -r requirements.txt
   ```

5. Start the server and leave that terminal in view:

   ```sh
   python -m flask --app app run --host 127.0.0.1 --port 8061
   ```

   `--app app` says that the application is in `app.py`; `--host 127.0.0.1`, that only your machine can connect; `--port 8061` is the port. It has to say `Debug mode: off`.
6. In **another terminal**, in `trabajo` and with the environment activated, request the list. `pedir.py` makes a request and shows the code and the HTML that arrived:

   ```sh
   python pedir.py GET /arreglos
   ```

   Write down the numbers of the five repairs, in the order they come out: they’re in the links. When you finish part 3, the page has to look the same. Close the server with Ctrl-C.

**To pick up again:** save your notes and the list of numbers. Next time, go into `trabajo` and activate the environment.

## 2. One connection per request (35 min)

1. Open `base.py`. It already has a command, `crear-base`, which runs what `esquema.sql` says, and a function, `registrar`, which `app.py` calls on starting. Three things are missing, and you’re going to write them. Which are they?
2. Write `conexion()`. It has to:
   - return the same connection if one was already opened in this request, and if not, open it with the path in `current_app.config["DATABASE"]`;
   - let the rows be read by column name;
   - turn on foreign keys.

   Remove the `raise`, which was there to warn that it was missing.
3. Write `cerrar()` and add to `registrar` the line that makes Flask call it at the end. A request that never opened the database mustn’t break when closing it.
4. Open `esquema.sql` and read it without changing it. There are three tables: `personas` (people), `arreglos` and `sesiones` (sessions). In this class `sesiones` stays empty, and there are no passwords. Which two columns are foreign keys and which table do they point to?
5. Create the database:

   ```sh
   python -m flask --app app crear-base
   ```

   It has to answer `Listo.` (done) and leave a new file, `arreglos.db`. If it stops with an error, read the last line: it usually names `conexion`.
6. **Predict** the six lines `conexiones.py` is going to show: open it, follow it and note what you expect on each one. Then run it. It stores nothing in the database:

   ```sh
   python conexiones.py
   ```

7. Why are the first two lines different, if it’s the same file?

**To pick up again:** save `base.py` and the output of `conexiones.py`.

## 3. The list and the detail (35 min)

1. Open `casos.txt`. **Before going on**, complete “expected” on the six lines. You’ll test case 5 in part 4, and cases 2, 3 and 4 in part 5. In case 3, another program changes repair 9 to `cerrado`: 3a is before it commits, and 3b, after. From here on, don’t change any “expected”.
2. `create_app` is the function that builds the application and returns it; Flask looks for it by that name, and the routes go inside. In `app.py`, change the list’s function so that it reads from the database. The cooperative asked for this order: **newest date first; if two have the same date, the one with the highest number first.** The order goes in the query. Think about which columns the template uses and ask only for those.
3. Do the same with the detail. The number goes as a parameter. If there’s no repair with that number, answer 404 with your message.
4. Remove the line `from datos import ARREGLOS`. If something still uses the list, you’ll notice.
5. In `templates/lista.html`, add a notice for when there are no repairs.
6. The database is empty, and that’s case 1. Start the server, request `/arreglos` with `pedir.py` and open `http://127.0.0.1:8061/arreglos` in the browser. Complete “observed”.
7. Without closing the server, load the sample data from the other terminal:

   ```sh
   python cargar.py
   ```

   Reload the page. Did you need to restart?
8. Compare the order with the one you wrote down in part 1. If it doesn’t match, look at which repair is out of place: 15 was loaded later, with an earlier date, and 12 and 13 have the same one. Also open two or three details.

Without debug mode, Flask doesn’t notice changes in the code. **After touching `app.py`, `base.py` or a template, close the server and start it again.** With the data there’s no need, and the difference between the two is today’s topic.

**To pick up again:** save `app.py`, `lista.html` and `casos.txt`, and close the server.

## 4. Creating without deleting (25 min)

1. Your database has five repairs. **Predict** what will happen if you run `crear-base` again, with `esquema.sql` as it is. Run it and read the last line. Was anything lost? Start the server and check it on the page, not in the message.
2. On paper: if `esquema.sql` began with the lines you found in the tutorial, one for `sesiones`, another for `arreglos` and the last for `personas`, what would the command show the second time? And the page? **Don’t try it on `arreglos.db`.**
3. Decide what your command has to do the second time. There’s more than one good answer. These are the conditions:
   - the first time it creates the three tables, even if `arreglos.db` already exists and is empty: it’s left like that if someone opens the page too early;
   - it never deletes or changes what’s there.

   Write your decision in one sentence, with what it gains and what it doesn’t solve. Then make the change, if your decision needs one: letting it fail also meets the conditions.
4. Close the server, run `crear-base` again, start the server once more and count the rows in the list. Complete case 5.

**To pick up again:** save `esquema.sql`, `base.py` and your sentence, and close the server.

## 5. The remaining cases (25 min)

1. **Case 2.** Start the server and run `python pedir.py GET /arreglos/99`. Is the text yours or Flask’s?
2. **Case 3.** A program that isn’t your application is going to change the state of repair 9. First look at it with `python pedir.py GET /arreglos/9`. Then, in a **third terminal**, with the environment activated:

   ```sh
   python cambiar.py 9 cerrado
   ```

   The program makes the change and waits, without committing. **Don’t press Enter.** Request `/arreglos/9` again and complete 3a. Now press Enter, request it once more and complete 3b. If you want to repeat it, first go back with `python cambiar.py 9 en_curso`.
3. **Case 4.** Count the rows in the list. Close the server with Ctrl-C, start it again and count them once more. What is repair 9 like now? Compare it with what would have happened with the Python list.
4. **Before checking your work**, note which part you’re least sure about. Then run, without leaving `trabajo`:

   ```sh
   python ../laboratorio.py revisar
   ```

   It uses neither the server nor your `arreglos.db`: it creates new databases in a temporary folder, with other repairs, and makes the requests directly to your application. Having predicted wrongly isn’t an error.

**To pick up again:** save `casos.txt` and close the servers.

## 6. The toy library’s loans (25 min)

On paper, without help. Fictional case: the code was written for the class.

A toy library lends games and keeps track of the loans with this application. *Juegos* are games, *prestamos* are loans, and `salio_en` is the date the game went out. `esquema.sql`:

```sql
CREATE TABLE IF NOT EXISTS juegos (
  id     INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL
);

DROP TABLE IF EXISTS prestamos;
CREATE TABLE prestamos (
  id       INTEGER PRIMARY KEY,
  juego_id INTEGER NOT NULL REFERENCES juegos (id),
  salio_en TEXT NOT NULL
);
```

From `base.py` and `app.py`, the part that matters:

```python
def conexion():
    if "base" not in g:
        g.base = sqlite3.connect(current_app.config["DATABASE"])
        g.base.row_factory = sqlite3.Row
    return g.base


@app.get("/prestamos")
def ver_prestamos():
    filas = conexion().execute("SELECT id, salio_en FROM prestamos").fetchall()
    return render_template("prestamos.html", prestamos=filas)


@app.get("/prestamos/<int:numero>")
def ver_prestamo(numero):
    fila = conexion().execute(
        "SELECT id, salio_en FROM prestamos WHERE id = ?", (numero,)
    ).fetchone()
    return render_template("prestamo.html", prestamo=fila)
```

The rest is complete and is the same as in your application: the `crear-base` command runs the whole of `esquema.sql`, and `cerrar` is registered. The templates show the rows in the order they arrive and write the data with `{{ … }}`. On that computer, a new connection answers 0 to `PRAGMA foreign_keys`.

Olivia maintains it and wrote six sentences. Each one is about **any database created with that schema**, not about the one there is today:

1. “`crear-base` can be run with loans loaded without losing any: the schema says `IF NOT EXISTS`.”
2. “`/prestamos` always shows the most recent loan first.”
3. “If loan 80 isn’t there, `/prestamos/80` answers 404.”
4. “A loan that another program adds and commits appears on reloading `/prestamos`, without restarting the server.”
5. “Through the connection `conexion()` gives, a loan of a game that doesn’t exist can’t go in: the schema says `REFERENCES`.”
6. “The number in the address reaches the database apart from the query’s text.”

Hand in:

- each sentence, true or false, with the line that decides it; if it’s false, an example of a database or a request that shows it;
- the changes you’d make in the code, written out;
- which change you’d make first and why;
- how you’d check sentence 1 without risking the toy library’s loans.

**To pick up again:** save your ruling before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with the solution’s application. Only part of each page is shown; `[…]` marks what is missing. Look at it only after predicting.

**A. The first time**, with `python -m flask --app app crear-base`:

```text
Listo.
```

**B. The connections**, with `python conexiones.py`:

```text
foreign_keys, conexión suelta / plain connection: 0
foreign_keys, tu aplicación / your application: 1
mismo pedido, misma conexión / same request, same connection: True
arreglo de la persona 999 / repair by person 999: FOREIGN KEY constraint failed
al terminar / at the end: cerrada / closed
otro pedido, misma conexión / another request, same connection: False
```

**C. The list with an empty database**, with `python pedir.py GET /arreglos`:

```text
GET /arreglos -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
        <tbody>

          <tr>
            <td colspan="4">Todavía no hay arreglos cargados.</td>
          </tr>

        </tbody>
[…]
```

**D. Loading**, with `python cargar.py`, and the list afterwards, without restarting:

```text
personas: 3, arreglos: 5
```

```text
GET /arreglos -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
        <tbody>

          <tr>
            <td><a href="/arreglos/13">Portero eléctrico que no suena</a></td>
            <td>Entrada</td>
            <td>nuevo</td>
            <td>2027-03-14 18:20</td>
          </tr>

          <tr>
            <td><a href="/arreglos/12">Cambiar el cartel &lt;b&gt;SALIDA&lt;/b&gt; del garaje</a></td>
            <td>Garaje</td>
            <td>nuevo</td>
            <td>2027-03-14 18:20</td>
          </tr>

          <tr>
            <td><a href="/arreglos/9">Canilla del patio que gotea</a></td>
            <td>Patio</td>
            <td>en_curso</td>
            <td>2027-03-10 09:05</td>
          </tr>

          <tr>
            <td><a href="/arreglos/15">Baranda floja en la escalera</a></td>
            <td>Escalera</td>
            <td>nuevo</td>
            <td>2027-03-05 11:30</td>
          </tr>

          <tr>
            <td><a href="/arreglos/7">Luz quemada en el pasillo</a></td>
            <td>Pasillo</td>
            <td>cerrado</td>
            <td>2027-03-02 20:40</td>
          </tr>

        </tbody>
[…]
```

**E. The second time**, with `esquema.sql` as it comes. It is the last line of the error; the list went on showing the five rows:

```text
sqlite3.OperationalError: table personas already exists
```

With the solution’s change, the command answered `Listo.` and there were still five rows.

**F. A repair that isn’t there**, with `python pedir.py GET /arreglos/99`:

```text
GET /arreglos/99 -> 404 NOT FOUND
Content-Type: text/html; charset=utf-8

<!doctype html>
<html lang=en>
<title>404 Not Found</title>
<h1>Not Found</h1>
<p>Ese arreglo no está en la base.</p>
```

**G. The change from another connection.** What `python cambiar.py 9 cerrado` shows:

```text
9: en_curso -> cerrado. Sin confirmar / Not committed yet.
Enter para confirmar / Enter to commit:
Confirmado / Committed.
```

Repair 9’s page while the program was waiting:

```text
GET /arreglos/9 -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
      <dl>
        <dt>Sector</dt>
        <dd>Patio</dd>
        <dt>Estado</dt>
        <dd>en_curso</dd>
        <dt>Fecha</dt>
        <dd>2027-03-10 09:05</dd>
      </dl>
[…]
```

And after pressing Enter:

```text
GET /arreglos/9 -> 200 OK
Content-Type: text/html; charset=utf-8

[…]
      <dl>
        <dt>Sector</dt>
        <dd>Patio</dd>
        <dt>Estado</dt>
        <dd>cerrado</dd>
        <dt>Fecha</dt>
        <dd>2027-03-10 09:05</dd>
      </dl>
[…]
```

**H. After restarting the server**, the list showed five rows and repair 9’s page still said `cerrado`.

**I. If someone opens the page before creating the tables.** This arrives, and in the server’s terminal the last line of the error is the one below. A 0-byte `arreglos.db` was left behind:

```text
GET /arreglos -> 500 INTERNAL SERVER ERROR
Content-Type: text/html; charset=utf-8
```

```text
sqlite3.OperationalError: no such table: arreglos
```

> **Source:** [Define and Access the Database](https://flask.palletsprojects.com/en/stable/tutorial/database/), by Flask, from Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), is linked and read in part 1; the shape of `base.py` comes from there. Virtual environments, from the [Python tutorial](https://docs.python.org/3/tutorial/venv.html), which is only linked. The lab and the cases are our own.
