---
original: 2c0ef31c398c
---
# From one line to seven packages

The practice adds up to 200 minutes in six parts. The end of part 4 is a good place to stop: the list is pinned and the installation, repeated. The “To pick it up again” note says what to save in each one.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being handed the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

The case is fictional: a housing cooperative has a small Flask application with the **repairs** that need doing, `arreglos` in the code. It already works and comes with its tests. You won’t start any server: a program makes the requests to it directly.

You need Python 3.10 or later, Git 2.28 or later and internet to download the packages. The commands say `python3` until you activate an environment; on Windows, type `py`. If you can’t download them, use the **saved output** at the end: write your lists and your predictions anyway before looking at it, and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Write down the command and the message, and look at “If something fails” in the README. The environments and the package folders can be deleted and created again; your files are in Git from the first commit.

The practice **starts with earlier versions on purpose**, so that you can update them. Don’t use them as a model for anything else.

## 1. Read and prepare (30 min)

1. Read [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/), in the pip documentation. Write down what pip trusts when the versions are pinned and there are no hashes.
2. Read “Hash-checking Mode” and “Additional restrictions” in [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/). Copy the sentence that says what happens if a single package has a hash.
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository. Go into `tramos/desarrollo-web/labs/13-dependencias`, set up your copy and go into it:

   ```sh
   python3 laboratorio.py preparar en
   cd trabajo
   ```

   **From here on, everything runs in `trabajo`**, which is its own Git repository, with one commit made and an invented identity.
4. Look at two files. `requirements.txt` is the list the cooperative uses to install: it has a single line. `en-uso.txt` is what’s really installed on its computer, according to `pip freeze`, which writes each package with its version.
5. **Predict:** if you install today with `requirements.txt`, how many packages will appear, not counting pip? Will they have the versions in `en-uso.txt`?

**To pick it up again:** save your notes.

## 2. Count and ask why (30 min)

1. Create the first environment and activate it. On Linux and macOS:

   ```sh
   python3 -m venv venv-1
   source venv-1/bin/activate
   ```

   On Windows:

   ```sh
   py -m venv venv-1
   venv-1\Scripts\activate
   ```

   In that terminal, `python` becomes the environment’s. To leave, type `deactivate`.
2. Install with the one-line list and look at what ended up there:

   ```sh
   python -m pip install -r requirements.txt
   python -m pip list
   ```

3. Compare with `en-uso.txt`, version by version. Write down the ones that don’t match and **who chose** yours. Both installations asked for `Flask==3.1.2`.
4. Fill in `paquetes.txt`, with one line per package and not counting pip:
   - **requested by**: it comes from `Required-by`. If there are several, they all go in. For the one you asked for, put “me”.
   - **what for**: in your own words. Read “Dependencies” in [Installation](https://flask.palletsprojects.com/en/stable/installation/), from Flask.

   ```sh
   python -m pip show MarkupSafe
   python -m pip show Flask
   ```

5. One package has more than one name in `Required-by`. If Flask stopped requesting it, would it still appear?

**To pick it up again:** save `paquetes.txt`. Leave the environment with `deactivate`.

## 3. Pin, save and repeat (40 min)

The cooperative wants to be able to repeat **what it already uses**, not whatever there is today.

1. Replace the contents of `requirements.txt` with the seven lines of `en-uso.txt`. With the `venv-1` environment activated, download those packages to a folder, without installing them:

   ```sh
   python -m pip download --only-binary :all: -r requirements.txt -d paquetes
   ```

   `-d` is the folder. `--only-binary :all:` asks only for *wheels*, ready-made packages that are installed by copying files. Without that option, if one is missing, pip may download the source code and run the package’s programs to build it.
2. Look at the names of the files. Which one says what system and what Python version it’s for?
3. Ask pip for the hash of **one**. In your folder the name is this same one:

   ```sh
   python -m pip hash paquetes/click-8.5.1-py3-none-any.whl
   ```

   Open `https://pypi.org/pypi/click/8.5.1/json` in the browser and search for the first characters of that hash. Is it there? What does that tell you, and what doesn’t it?
4. The other six are done the same way. `huellas.py` automates it: it calculates the hash of each file in the folder and writes it in `requirements.txt`. Read it before using it; the header says what it doesn’t know.

   ```sh
   python huellas.py paquetes
   ```

5. Look at what’s going into the commit and save it. `git diff --staged` shows what’s staged:

   ```sh
   git add requirements.txt paquetes.txt
   git diff --staged
   git commit -m "Pin the seven versions with their hashes"
   ```

   The environments and `paquetes` don’t appear: they’re in `.gitignore`. Why isn’t it a good idea to save them in Git?
6. Leave the environment, and create and activate another, **empty** one, `venv-2`, as in part 2. Disconnect the network, if you can. **Predict** what will happen and install only from the folder:

   ```sh
   python -m pip install --no-index --find-links paquetes -r requirements.txt
   python -m pip freeze
   ```

   `--no-index` forbids pip to consult the index; `--find-links` says where to look.
7. Compare `pip freeze` with `en-uso.txt`. Then run the tests and `mirar.py`, which makes seven requests and shows the code of each response. Save that output: it’s the **before**. 413 means the submission is too large; 422, that the application read it and it breaks a rule.

   ```sh
   python -m unittest
   python mirar.py
   ```

**To pick it up again:** save the outputs of `pip freeze` and `mirar.py`.

## 4. One hash fewer (20 min)

1. Copy `requirements.txt` under the name `sin-uno.txt`. In the copy, remove the hash from **MarkupSafe** and nothing else: the line becomes `MarkupSafe==3.0.4`, without the backslash `\`.
2. **Predict:** does pip download all seven, download six and warn you, or download none? Check it:

   ```sh
   python -m pip download --no-index --find-links paquetes -d aparte -r sin-uno.txt
   ```

   Look for the line that starts with `ERROR` and see whether anything ended up in `aparte`.
3. The message offers a hash to add. Which file is it from? If someone had changed that file, which hash would it offer?
4. **Predict** again: what if you *install* with `sin-uno.txt` in this environment, `venv-2`, which already has all seven? Check it and explain the difference:

   ```sh
   python -m pip install --no-index --find-links paquetes -r sin-uno.txt
   ```

5. Write two sentences: what the hash assures and what it doesn’t.

**To pick it up again:** this is the place to stop. Save your sentences. Next time, go into `trabajo` and activate `venv-2`.

## 5. Update for a reason (55 min)

The cooperative is going to move Flask from 3.1.2 to **3.1.3** and Werkzeug from 3.1.8 to **3.1.9**. The other five aren’t touched.

1. Read “Version 3.1.3” in [Flask’s notes](https://flask.palletsprojects.com/en/stable/changes/) and “Version 3.1.9” in [Werkzeug’s](https://werkzeug.palletsprojects.com/en/stable/changes/). With `app.py` open, decide whether each of these lines **affects this application**: yes, no, or only in a certain case. Write down the line of code or the request that shows it.

   | | What it’s about |
   | --- | --- |
   | a | Flask: when the session (`session`) is marked as accessed |
   | b | Werkzeug: `safe_join` on Windows |
   | c | Werkzeug: `ProfilerMiddleware` |
   | d | Werkzeug: the `int` converter in addresses |
   | e | Werkzeug: `Authorization` with *basic auth* |
   | f | Werkzeug: the limit on `application/x-www-form-urlencoded` forms |

   For b: the application has a stylesheet in `static/`, and Flask serves it with a function that uses `safe_join`. For f: it’s the format a `<form>` sends its data in unless it’s asked for another. `max_form_memory_size` is 500 000 bytes in Flask, and `max_content_length` has no value unless someone gives it one.
2. **Predict** which of the requests in `mirar.py` will change and which test in `test_arreglos.py` will fail, if any does.
3. Create the branch:

   ```sh
   git switch -c actualizar-flask
   ```

4. Copy `en-uso.txt` under the name `nuevas.txt` and change the two versions there. Download the packages to **another** folder:

   ```sh
   python -m pip download --only-binary :all: -r nuevas.txt -d paquetes-nuevos
   ```

5. Replace the contents of `requirements.txt` with those of `nuevas.txt` and add the hashes:

   ```sh
   python huellas.py paquetes-nuevos
   git diff
   ```

   Two packages have to change, with their version and their hash. If another one changed, find out why before going on.
6. Leave the environment, create and activate `venv-3`, and install from the new folder:

   ```sh
   python -m pip install --no-index --find-links paquetes-nuevos -r requirements.txt
   ```

7. **Without touching `app.py`**, run the tests and `mirar.py`. Compare with the before and with your prediction.

   ```sh
   python -m unittest
   python mirar.py
   ```

8. One test fails. The cooperative promises to reject a form of more than 500 kB with 413, **without reading it**. Who was keeping that promise until now? Decide what to do and write why. Look for `MAX_CONTENT_LENGTH` in [Flask’s configuration](https://flask.palletsprojects.com/en/stable/config/). The promise hasn’t changed: the test stays as it is.
9. Run both things again. One request in `mirar.py` still gives 500, before and after. Is it Werkzeug’s or the application’s? If you want to fix it, do it after step 10, in another commit.
10. Save the update in **a single commit**: `requirements.txt` and whatever it forced you to change in `app.py`. The first `-m` is the title. The second is the reason: write it yourself, with what it improves, what it took away and how you solved it.

    ```sh
    git add requirements.txt app.py
    git diff --staged
    git commit -m "Move Flask to 3.1.3 and Werkzeug to 3.1.9" -m "…"
    git switch main
    git merge actualizar-flask
    ```

11. **Before checking**, write down which part you’re least sure of. With `venv-3` activated:

    ```sh
    python ../laboratorio.py revisar
    ```

    It reads your commits, asks pip whether it accepts your two lists and runs the tests with the commit’s code. It changes nothing.

**To pick it up again:** save the two outputs of `mirar.py`.

## 6. The theater group’s scripts (25 min)

On paper, no help. The case is fictional; the lines from the notes are real.

A theater group keeps its scripts in a Flask application. The page has an ordinary `<form>`, with a text field where the whole script is pasted. The longest one they have takes up 800 kB when it’s sent. The application sets no limit and doesn’t use `OrderedMultiDict`. The computer has Linux and Python 3.12.

Ramiro wants to move from Flask 3.0.3 and Werkzeug 3.0.6 to **Flask 3.1.0 and Werkzeug 3.1.0**. Ramiro copied four lines from the notes, summarized:

- **A.** “Python 3.8 is no longer supported.”
- **B.** “`Request.max_form_memory_size` defaults to 500 kB instead of unlimited. Form fields that aren’t files and are over that size cause a `RequestEntityTooLarge` error.”
- **C.** “`OrderedMultiDict` is deprecated.”
- **D.** From Flask: “The `MAX_FORM_MEMORY_SIZE` and `MAX_FORM_PARTS` options are added.”

The new list has the seven packages with `==` and one hash each, calculated on that computer. Ramiro wrote:

1. “I ran `pip install -r requirements.txt` in the usual environment, which already had those seven versions. It didn’t complain: that proves what’s installed matches the hashes.”
2. “On the Windows laptop, with the same Python version, this list will stop at MarkupSafe.”
3. “The hashes match PyPI’s, so these versions have no flaws.”
4. “On another computer with the same system and the same Python, in an empty environment, this list installs these seven versions or ends with an error.”
5. “Line B is a security improvement: it protects us and doesn’t force us to touch anything.”

Hand in:

- each statement, true or false, with the reason; if it’s false, what you’d look at to show it;
- which of lines A to D affect the application, and the request that shows it;
- the test you’d write **before** updating and what it would give with each version;
- the change you’d make, and what goes into the commit.

**To pick it up again:** save your assessment before opening the solution.

## Saved output

It’s real output from this lab, run by its `probar.sh` in CI on December 26, 2026: Ubuntu 24.04, Python 3.12.3 and pip 24.0. `[…]` marks what was cut. On another system, the MarkupSafe file has another name and another hash. Look at it only after predicting.

**A. The one-line list**, `pip list` in `venv-1`. If a new version comes out after that date, yours will be different:

```text
Package      Version
------------ -------
blinker      1.9.0
click        8.5.1
Flask        3.1.2
itsdangerous 2.2.0
Jinja2       3.1.6
MarkupSafe   3.0.4
pip          24.0
Werkzeug     3.1.9
```

**B. Who requests whom**, with `pip show`:

```text
Name: MarkupSafe
Version: 3.0.4
[…]
Requires:
Required-by: Flask, Jinja2, Werkzeug
```

```text
Name: Flask
Version: 3.1.2
[…]
Requires: blinker, click, itsdangerous, jinja2, markupsafe, werkzeug
Required-by:
```

**C. The `paquetes` folder:**

```text
blinker-1.9.0-py3-none-any.whl
click-8.5.1-py3-none-any.whl
flask-3.1.2-py3-none-any.whl
itsdangerous-2.2.0-py3-none-any.whl
jinja2-3.1.6-py3-none-any.whl
markupsafe-3.0.4-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl
werkzeug-3.1.8-py3-none-any.whl
```

**D. One hash**, and `requirements.txt` after `huellas.py`:

```text
paquetes/click-8.5.1-py3-none-any.whl:
--hash=sha256:8bb5376d2006950386f8c6427613334a2acadc5f559cb80e638d00b4df957e37
```

```text
blinker==1.9.0 \
    --hash=sha256:ba0efaa9080b619ff2f3459d1d500c57bddea4a6b424b60a91141db6fd2f08bc
click==8.5.1 \
    --hash=sha256:8bb5376d2006950386f8c6427613334a2acadc5f559cb80e638d00b4df957e37
Flask==3.1.2 \
    --hash=sha256:ca1d8112ec8a6158cc29ea4858963350011b5c846a414cdb7a954aa9e967d03c
itsdangerous==2.2.0 \
    --hash=sha256:c6242fc49e35958c8b15141343aa660db5fc54d4f13a1db01a3f5891b98700ef
Jinja2==3.1.6 \
    --hash=sha256:85ece4451f492d0c13c5dd7c13a64681a86afae63a5f347908daf103ce6d2f67
MarkupSafe==3.0.4 \
    --hash=sha256:8e124f974786f831d6043728e38296969d3579db8896fe004682f5758e613581
Werkzeug==3.1.8 \
    --hash=sha256:63a77fb8892bf28ebc3178683445222aa500e48ebad5ec77b0ad80f8726b1f50
```

**E. The installation without an index in `venv-2`**. Afterwards, `pip freeze` showed the seven lines of `en-uso.txt`:

```text
Looking in links: paquetes
Processing ./paquetes/blinker-1.9.0-py3-none-any.whl (from -r requirements.txt (line 1))
[…]
Successfully installed Flask-3.1.2 Jinja2-3.1.6 MarkupSafe-3.0.4 Werkzeug-3.1.8 blinker-1.9.0 click-8.5.1 itsdangerous-2.2.0
```

**F. `mirar.py`, before.** All six tests passed:

```text
Flask 3.1.2, Werkzeug 3.1.8
1  POST /arreglos                               303
2  GET  /arreglos                               200
3  GET  /arreglos/1                             200
4  GET  /arreglos/99                            404
5  GET  /arreglos/999…  (30 cifras / digits)    500
6  GET  /arreglos/999…  (5000 cifras / digits)  500
7  POST /arreglos  (600 kB)                     413
```

**G. One hash fewer**, with `pip download`. The `aparte` folder was left empty:

```text
Looking in links: paquetes
Processing ./paquetes/blinker-1.9.0-py3-none-any.whl (from -r sin-uno.txt (line 1))
[…]
ERROR: Hashes are required in --require-hashes mode, but they are missing from some requirements. Here is a list of those requirements along with the hashes their downloaded archives actually had. […]
    MarkupSafe==3.0.4 --hash=sha256:8e124f974786f831d6043728e38296969d3579db8896fe004682f5758e613581
```

And with `pip install` in `venv-2`, which already had all seven. It ended without an error:

```text
Looking in links: paquetes
Requirement already satisfied: blinker==1.9.0 in […]
[…]
Requirement already satisfied: MarkupSafe==3.0.4 in […]
Requirement already satisfied: Werkzeug==3.1.8 in […]
```

**H. The tests in `venv-3`, without touching `app.py`:**

```text
FAIL: test_formulario_enorme (test_arreglos.PruebasDeArreglos.test_formulario_enorme)
[…]
AssertionError: 422 != 413
[…]
FAILED (failures=1)
```

**I. `mirar.py` in `venv-3`, without touching `app.py`:**

```text
Flask 3.1.3, Werkzeug 3.1.9
1  POST /arreglos                               303
2  GET  /arreglos                               200
3  GET  /arreglos/1                             200
4  GET  /arreglos/99                            404
5  GET  /arreglos/999…  (30 cifras / digits)    500
6  GET  /arreglos/999…  (5000 cifras / digits)  404
7  POST /arreglos  (600 kB)                     422
```

> **Source:** [Repeatable Installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/) and [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by the Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt), are read in part 1. The lines in parts 5 and 6 are from the change notes for [Flask](https://flask.palletsprojects.com/en/stable/changes/) and [Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), by Pallets, BSD-3-Clause; changes: summary. The lab and the cases are our own.
