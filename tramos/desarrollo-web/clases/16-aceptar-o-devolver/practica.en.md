---
original: 4856a081bb5c
---
# Four proposals and a change of your own

The practice adds up to 240 minutes in eight parts. It’s best done over two days: parts 1 to 3 are for reviewing other people’s changes; parts 4 to 8, for making one of your own. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 3: the class texts, the lab’s README and the linked pages. It’s for looking up how something is written, not for being given the decision. In parts 4 to 8, **no help**: only the class, your code and what the application already brings. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative records the **repairs** its residents ask for. The application is in Spanish: its word for repair is *arreglo*; `titulo`, `detalle`, `sector`, `estado`, `creado_por` and `creado_en` are title, detail, area, state, created by and created at; and the states `nuevo`, `en_curso` and `cerrado` are new, in progress and closed. **An HTTP request** is always called that; what someone wants changed is **what was requested**. The four proposals were written for the class.

You need Git, Python 3.10 or later, a browser and the internet to install Flask once. After that, everything runs on your machine. The commands say `python3` until you activate the environment; on Windows, type `py`. If you can’t install Flask, read the patches, decide, and still write your tests and your change; compare with the **saved output** and with the solution, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README.

## 1. Read and prepare (30 min)

1. Read “Tests”, “Every Line” and “Context” in [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), and “What is Small?” in [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html). *CL* (*changelist*) is what they call a change there. Copy the question about the tests and the broken code, and the sentence that says how many things a small change addresses.
2. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository. Go into `tramos/desarrollo-web/labs/16-aceptar-o-devolver`, build your copy and go into it. `en` asks for the table and the messages in English:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   `trabajo` is a new Git repository, with one commit and a made-up identity that holds only there. **From here on, everything runs in `trabajo`,** except where it says otherwise.
3. Create a **virtual environment**, a folder with its own Python and its own packages, activate it and install what the file says. On Linux and macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   On Windows, the first two lines are `py -m venv .venv` and `.venv\Scripts\activate`. If you open another terminal, activate it there too.
4. Run the tests it already brings and create the database:

   ```sh
   python -m unittest
   python -m flask --app app crear-base
   ```

   The second command shows **only once** the made-up passwords of three accounts. Copy them into `notas.txt`, which Git ignores. `vera` and `omar` live in the cooperative; `taller` is maintenance.
5. Go through the code: `app.py`, `permisos.py`, `sesiones.py`, `reglas.py`, `base.py` and `test_arreglos.py` (permissions, sessions, rules, database and tests). A **session** is the way to remember who signed in: at sign-in, the server gives the browser a random text, the **token**; the browser keeps it in a **cookie** and sends it with each request. The server stores only its **hash** in the `sesiones` table, a fingerprint it can’t be recovered from, and uses it to find the account. All of that is already made. Find where each **promised** thing is met:
   - Whoever lives there sees only their own repairs. Someone else’s number answers 404, the same as one that doesn’t exist.
   - Maintenance sees them all and is the only account that changes the state. Whoever lives there gets 403 if they try it with one of their own.
   - With no session, the pages lead to `/entrar` with a 303.
   - Signing out ends the session on the server: a copy of the cookie, kept somewhere else, stops working.
   - A submission that breaks the rules answers 422 and stores nothing.
   - The list shows the newest first.

**To pick up again:** save the two sentences and `notas.txt`. Next time, go into `trabajo` and activate the environment.

## 2. Read all four, without running anything (35 min)

In `propuestas/` there are four patches, `a.patch` to `d.patch`. Each one starts with what was requested and with the message of whoever made it, in Spanish and in English. All four say the tests pass, and it’s true. **We don’t tell you how many go in.**

This is the group’s agreement. A proposal goes in if:

- it does everything that was requested;
- it keeps what was promised, and the tests still check it;
- it brings nothing that wasn’t requested. A new package needs a reason: what it does that Python or what’s already installed can’t do in a few lines.

For each one:

1. Read **only** what was requested. Write in `notas.txt` one case that has to work and one that doesn’t.
2. Read the patch line by line: the ones that come in, the ones that go out and those of the tests. When something can’t be understood from the lines around it, open the whole file.
3. In `decisiones.txt`, complete “expect”: what will happen with your two cases when you try it, and what makes you doubt. Once you’ve run it, that column isn’t touched.

**To pick up again:** save `decisiones.txt` with the four “expect”.

## 3. Run and decide (55 min)

1. Apply the first one on a **copy**, so as not to touch your version. `git clone` copies your repository and `git apply` applies a patch to the files:

   ```sh
   git clone . copias/a
   git -C copias/a apply ../../propuestas/a.patch
   cd copias/a
   python -m unittest
   ```

   `-C copias/a` tells Git to work in that folder. Your environment works there too.
2. Write your two cases as tests, in a new file in that copy, `test_revision.py`. `apoyo.py` brings what you need already made: `self.poner(…)` adds a repair, `self.como("vera")` gives a client with an open session and `self.con_token(…)`, one that sends that cookie. It starts like this:

   ```python
   from apoyo import Caso


   class Revision(Caso):
       def test_mi_caso(self):
           ...
   ```

   Run only that file with `python -m unittest test_revision`, and go back to `trabajo` with `cd ../..`.
3. **Decide**, and complete “decision” with `goes in` or `goes back`. If it goes back, copy into “line” the line of the patch that decides, just as it is. It can be one that goes out.
4. If it goes back because **something ended up wrong**, leave in `test_revision.py` a test that fails with the proposal as it arrived. A check has to fail (`F`), not stop with an error (`E`). Then make the smallest correction in the copy and run them all: now they pass. The correction is for checking your test; the change would have to be sent again by whoever wrote it.
5. If it goes back because **it brings extras**, you don’t need a test. Point out what’s extra, take it out in the copy and check that what was requested still works.
6. Repeat with the other three, changing the letter. One asks you to install something. Read what it adds and decide **whether you need to install it in order to decide**. If you want to run it as it arrived, do it in a separate environment, inside its copy, so as not to mix it with yours:

   ```sh
   cd copias/b
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python -m unittest
   cd ../..
   ```

   On Windows, `py -m venv .venv` and `.venv\Scripts\python`.
7. **Before checking your work**, note which one you’re least sure about. Then, in `trabajo`:

   ```sh
   python ../laboratorio.py revisar propuestas
   ```

   It applies each patch in a temporary folder, makes HTTP requests to it and compares with your decision. It also runs your test with the proposal as it arrived and with your corrected copy. Having expected something else isn’t an error.
8. What goes in, goes in. With each one you accepted, replacing `X` with its letter:

   ```sh
   git apply propuestas/X.patch
   python -m unittest
   git add -A
   git diff --staged
   git commit
   ```

   An editor opens for the message: what changes and why. If you’d rather write it in the same command, `git commit -m "…"`.

**To pick up again:** save the whole of `trabajo`, with `copias/`. **The first half ends here.** It’s a good place to stop until another day.

## 4. The rule, before the code (15 min)

The cooperative’s request: “We want to know when each repair was closed”. These are the rules it agreed on:

| | Rule |
| --- | --- |
| 1 | On moving to `cerrado`, the server records that moment’s date and time in `cerrado_en`, in UTC and in the same form as `creado_en`. If the form brings a date, it’s ignored. |
| 2 | If it was already closed and someone saves `cerrado` again, `cerrado_en` stays as it was, with its date or empty. |
| 3 | On reopening it, that is, moving it to `nuevo` or `en_curso`, `cerrado_en` is left empty. |
| 4 | Whoever could already change the state closes and reopens. Whoever can see the repair sees the date, on its page. |
| 5 | For those closed before this change, the date isn’t known: `cerrado_en` stays empty and the page says «sin fecha» (“no date”). For those that aren’t closed, the page doesn’t mention closing. |

On paper, without opening the editor:

1. Which files will you touch, and what for? Which one must **not** be touched, even though it defines the table?
2. Write a test in words for each rule: what’s there before, which HTTP request is made, what has to be left.
3. In rule 2, what date has to be there beforehand for the test to fail if the code is wrong, even if both saves happen within the same second?
4. Split the change into commits, at least three, with each one’s message.

**To pick up again:** save the paper.

## 5. Your change (55 min)

1. Close the server if you have it open, and start a branch:

   ```sh
   git switch -c fecha-de-cierre
   ```

2. **The migration.** Open `migrar.py`. It brings one step, number 1, and the program that applies them. Add number 2. `esquema.sql` isn’t edited: a new database is built with it and then runs every migration. Predict what each run will show, and apply it **twice** to the database you created in part 1:

   ```sh
   python -m flask --app app migrar
   python -m flask --app app migrar
   ```

   Run the tests and make the commit.
3. **The rule and the permission.** Write the tests first, in a new file, `test_cierre.py`: at least one for each rule, from 1 to 4. They have to make HTTP requests to the application, like the ones already there, and not call your functions. Run them before writing the code, and note which ones fail, which already pass and why. One that already passes isn’t necessarily wrong: in step 4 you’ll see whether it warns. Then write the code and run them again. In `apoyo.py`, `self.sql(…)` runs a statement on the test’s database, to set a date by hand, and `self.leer(numero)` returns a repair’s row.
4. **Do they warn?** In rule 2, break the code for a moment: have the date recorded every time `cerrado` is saved. Does your test fail? Put it right again. Make the commit.
5. **What’s seen.** Change the repair’s page so that it meets rules 4 and 5, with its test. Make the commit.
6. Before each commit, look at `git diff --staged` and read it the way you read the proposals.

**To pick up again:** save the branch with its commits. `git status` has to say that nothing is pending.

## 6. The clean folder (20 min)

1. Leave `trabajo` and clone what’s in your commits:

   ```sh
   cd ..
   git clone trabajo limpia
   cd limpia
   ```

2. **Predict** which files from `trabajo` won’t be there. Look with `ls -a` (in PowerShell, `ls -Force`).
3. Follow **only** that folder’s README, from creating the environment to starting the server. If you need something that you know and the README doesn’t say, add it in `trabajo`, with its commit, and start again.
4. In the browser, open `http://127.0.0.1:8066/arreglos`. Sign in as `taller`, close one of `vera`’s repairs, reopen it and close it again. Look also at the one that was already closed. Sign out, sign in as `vera` and check what that account sees and what it can’t do.
5. Close the server with Ctrl-C. Go back to `trabajo`, activate its environment and run:

   ```sh
   python ../laboratorio.py revisar cambio
   ```

   It clones your commits into a temporary folder, creates a database, migrates another one with data, makes HTTP requests to the application and runs your tests, also with four failures put there on purpose.

**To pick up again:** save the checker’s output. The `limpia` folder can be deleted.

## 7. A repair’s path (10 min)

Out loud or in writing, without looking at the code: a resident types “Canilla que gotea” (dripping tap) and presses «Pedir» (request). The next day, maintenance closes it, and the resident opens its page. Tell the whole path, from the form to the database and back, in under five minutes. It has to include: what the browser sends; how the server knows who is asking; where each rule is checked; what’s stored; what’s answered; where the closing date comes from, and why another person doesn’t see it.

Then open `app.py` and follow it with your finger. Mark what you skipped.

**To pick up again:** save your account, or the list of what you missed.

## 8. The community garden’s tools (20 min)

On paper, with no help. Fictional case: the code was written for the class.

A community garden lends tools. What was requested: **“Each person should be able to have up to 3 tools at a time, instead of 2”**. This is `herramientas.py` before the change, in full. *Prestadas* are the ones on loan; *prestar* is to lend; and *aviso*, the notice. The two notices say “You can take another one.” and “Return one before taking another.”:

```python
MAXIMO = 2


def prestadas(base, persona):
    return base.execute(
        "SELECT count(*) FROM prestamos WHERE persona = ? AND devuelta = 0", (persona,)
    ).fetchone()[0]


def prestar(base, persona, herramienta):
    if prestadas(base, persona) >= MAXIMO:
        raise ValueError("Ya tenés el máximo.")
    base.execute("INSERT INTO prestamos (persona, herramienta) VALUES (?, ?)", (persona, herramienta))
    base.commit()


def aviso(base, persona):
    """Lo que dice la página antes de elegir."""
    if prestadas(base, persona) < 2:
        return "Podés llevarte otra."
    return "Devolvé una antes de llevarte otra."
```

The text between triple quotes says: “What the page says before choosing”. The proposal says: “Done, it was two lines. All the tests pass”. They do.

```diff
--- a/herramientas.py
+++ b/herramientas.py
@@ -1,4 +1,4 @@
-MAXIMO = 2
+MAXIMO = 3
 
 
 def prestadas(base, persona):
--- a/test_herramientas.py
+++ b/test_herramientas.py
@@ -13,8 +13,9 @@
     def test_maximo(self):
         prestar(self.base, "Ada", "Pala")
         prestar(self.base, "Ada", "Rastrillo")
+        prestar(self.base, "Ada", "Azada")
         with self.assertRaises(ValueError):
-            prestar(self.base, "Ada", "Azada")
-        self.assertEqual(prestadas(self.base, "Ada"), 2)
+            prestar(self.base, "Ada", "Tijera")
+        self.assertEqual(prestadas(self.base, "Ada"), 3)
 
     def test_devolver_libera(self):
```

Two people have already given their opinion:

- Tomás: “It goes back: it deleted checks from a test that was already there”.
- Irene: “It goes in: it does what was requested, brings nothing extra and the tests go along with it”.

Hand in:

- your decision, using the agreement from part 2;
- the line that decides, whether or not it’s in the patch;
- if it goes back, a test that fails with the proposal as it arrived, and the smallest correction;
- what you’d answer Tomás and what you’d answer Irene, using the text of the case.

**To pick up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 26 December 2026 on Ubuntu 24.04. The times and the copy’s timestamp, which change on each run, were set to zero. Look at it only after predicting.

**A. The tests the application brings**, with `python -m unittest`:

```text
..........
----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

**B. Each proposal as it arrived**, in the same order, with `python -m unittest` in its copy. `b`, with its two packages installed:

```text
a: Ran 11 tests in 0.000s, OK
b: Ran 11 tests in 0.000s, OK
c: Ran 10 tests in 0.000s, OK
d: Ran 10 tests in 0.000s, OK
```

**C. The migration**, twice on the database from part 1, with `python -m flask --app app migrar`:

```text
version 1 -> 2, copia / copy: arreglos-v1-00000000-000000-000000.db
version 2: nada que hacer / nothing to do
```

> **Source:** Google’s guides, [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) and [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), are linked and read in part 1; the agreement in part 2 comes from them. Changes: summary and adaptation. What `git apply` does, from [Git’s manual](https://git-scm.com/docs/git-apply), which is only linked. The lab and the cases are our own.
