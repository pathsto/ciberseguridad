---
original: 3332a2af633c
---
# The same number, different content

**Help allowed: documentation** in parts 1 to 6: the class texts, OWASP’s guide and the pip documentation. They are for looking up how something is used, not for getting the decision ready-made. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 190 minutes in seven parts. The best place to stop is at the end of part 3: up to there it is the content of the packages, and then come the advisories.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection to download the files and for the two readings in part 1. The installations are done offline.

**The files.** Download the repository and copy the starting folder:

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/14-lo-que-instalas-tambien-es-tu-aplicacion/inicial taller14
cd taller14
```

`cp -R` copies a folder with everything inside it. Without `git`, download the ZIP from the repository page and copy that folder by hand.

| File | What it is |
| --- | --- |
| `presupuesto.py` | The application: it writes the quote for a repair. You do not change it |
| `requirements.txt` | The packages and their versions, **without hashes**: that is the flaw |
| `paquetes/` | The reviewed wheels. In the case, someone at the workshop downloaded them from each project’s page and compared them with the hashes published there |
| `espejo/` | The mirror: the copy everyone at the workshop installs from. One of its files is changed: it adds a line to the quote and nothing else |
| `datos/reparacion-6.json` | A sample repair |
| `pruebas/test_presupuesto.py` | The application’s tests. You will add one |

The case, the people and the packages are fictional. The five wheels were made for this class. The programs and their messages are in Spanish. On 26 December 2026, those names were not on PyPI, the public index. Someone could register them later: that is why every command carries `--no-index`, which tells pip not to search the internet. **Do not install them without that option.**

The inventory is already done:

| Package | Version | Who asks for it | What for |
| --- | --- | --- | --- |
| `taller-fechas` | 3.10.1 | `presupuesto.py` | Working out the delivery day |
| `taller-importes` | 1.4.0 | `presupuesto.py` | Showing the amounts |
| `taller-plantillas` | 2.3.0 | `presupuesto.py` | Putting the data into the text |
| `taller-textos` | 1.0.3 | `taller-plantillas` | Tidying the spaces and closing the text |

**You are going to create four virtual environments**, one per test. An environment is a folder with its own Python and its own packages. Instead of activating them, you will call each one’s Python by its path, so you can always see which one you are using. On Windows, create the environments with `py -m venv`, type `entorno-revisado\Scripts\python` where it says `entorno-revisado/bin/python`, and give the names of the wheels one by one where there is a `*`. We did not test the practice on Windows or on a Mac: if something comes out differently, write it down.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `Could not find a version`: pip did not find the wheel. Check which folder you are in and the name after `--find-links`.
- `No module named 'taller_...'`: you are using another environment’s Python, or the installation did not finish.
- `Invalid requirement` or an error naming `requirements.txt`: look at that line. If you split one in two, the backslash `\` has to be the last thing on the line.

**If you cannot run anything**, read the files, write your predictions and compare with the outputs in the solution. In your report write “read” instead of “run”.

If you have already taken class 13 of Software and web development, read part 1, do only its point 3 and start with part 2.

## 1. What gets installed (25 min)

1. Read two short sections, in English:
   - “Hash-checking Mode”, in the [pip documentation](https://pip.pypa.io/en/stable/topics/secure-installs/#hash-checking-mode).
   - “Prioritizing which issues to handle first”, in [OWASP’s guide to vulnerable dependencies](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html).
2. Answer in your own words:
   - Why does pip ask for the hash of every package as soon as one has it?
   - PyPI also gives a hash for each file. Why does the documentation say that one does not protect against a change made on purpose?
   - What does an advisory’s severity (CVSS) say, and what does it not say?
3. Install from the reviewed folder and run the application:

   ```sh
   python3 -m venv entorno-revisado
   entorno-revisado/bin/python -m pip install --no-index --find-links paquetes -r requirements.txt
   entorno-revisado/bin/python presupuesto.py datos/reparacion-6.json
   ```

   `-m venv` creates the environment. `--find-links` tells pip which folder to look in, and `-r` reads the names from a file.
4. Which package was installed without `presupuesto.py` naming it? Who asked for it?

If the pages do not open, answer with the readings and write down that you did not check it against them.

**To pick up again:** keep the application’s output.

## 2. The changed package (20 min)

1. **Prediction.** You are going to install with the same `requirements.txt`, but from `espejo`. Will pip complain? Will the application’s tests pass?
2. Do it in another environment:

   ```sh
   python3 -m venv entorno-espejo
   entorno-espejo/bin/python -m pip install --no-index --find-links espejo -r requirements.txt
   entorno-espejo/bin/python presupuesto.py datos/reparacion-6.json
   entorno-espejo/bin/python -m unittest discover -s pruebas
   ```

   `unittest discover -s pruebas` looks in that folder for the files starting with `test` and runs their tests.
3. Compare the application’s two outputs. What changed?
4. Find out which package is the changed one. `pip hash` computes the hash of each file:

   ```sh
   python3 -m pip hash paquetes/*.whl
   python3 -m pip hash espejo/*.whl
   ```

   If your Python does not come with `pip`, use `entorno-revisado/bin/python` instead.
5. Each wheel carries inside it `RECORD`, the list of hashes of its content. Why did pip not complain?

**To pick up again:** keep both outputs and the name of the package.

## 3. Pinning the content (40 min)

1. In `requirements.txt`, add the hash to three packages: `taller-fechas`, `taller-importes` and `taller-plantillas`. Leave `taller-textos` without one. It takes this form:

   ```text
   nombre==versión \
       --hash=sha256:...
   ```

   Which folder do you take the hashes from, and why?
2. **Prediction.** What will pip do if you install from `espejo` with those three lines? Try it in a new environment:

   ```sh
   python3 -m venv entorno-hash
   entorno-hash/bin/python -m pip install --no-index --find-links espejo --require-hashes -r requirements.txt
   entorno-hash/bin/python -m pip list
   ```

   `pip list` shows what ended up installed.
3. The message offers a line ready to copy. Compare that hash with the ones from step 4 of part 2. Which file does it belong to? What would happen if you copied it?
4. Add the right hash and repeat the installation from `espejo`. Keep the message: it is the proof that the fix works. What is `Expected` and what is `Got`?
5. Install in `entorno-hash` from `paquetes`, with `--require-hashes`, and run the application.
6. **Prediction.** Go back to `entorno-espejo`, where the changed package is already installed. What will happen if you install there from `paquetes`, with your new file?

   ```sh
   entorno-espejo/bin/python -m pip install --no-index --find-links paquetes --require-hashes -r requirements.txt
   entorno-espejo/bin/python presupuesto.py datos/reparacion-6.json
   ```

   Explain what you see. What would you do with a workshop computer that installed before the fix?

**If you get stuck:** `pip hash` shows the line with `--hash=` already written. Copy all of it.

**To pick up again:** keep `requirements.txt` and pip’s three messages.

## 4. Three advisories (30 min)

Three advisories arrived on the same day. They are fictional.

> **Advisory A.** Package: `taller-plantillas`. Severity: medium. Affected versions: from 2.0.0 to 2.3.0. Fixed in 2.3.1, which changes only that.
> `completar` reads again the values it has already put in. If one of those values contains the name of another field in braces, the content of that field may appear.

> **Advisory B.** Package: `taller-importes`. Severity: high. Affected versions: up to 1.4.0. There is no fixed version yet.
> `leer` drops the signs it does not know. `-500,00` is read as `500,00`. Anyone loading amounts from someone else’s file may record a refund as if it were a charge.

> **Advisory C.** Package: `taller-fechas`. Severity: critical. Affected versions: from 3.2.0 to 3.9.4. Fixed in 3.10.0.
> `sumar_habiles` accepts a text as a date and executes it as code. Whoever chooses the date can run whatever they like on the server.

1. **Before looking at the code**, write down which one you would start with.
2. Fill in the table. To know what is installed, use `entorno-hash/bin/python -m pip list`. To know who calls a function, search for it with the parenthesis in the application and in the installed packages:

   ```sh
   grep -n "leer(" presupuesto.py entorno-hash/lib/python3*/site-packages/taller_*.py
   ```

   `grep -n` shows the lines containing that text, with their number. On Windows, search for it with your editor in `entorno-hash\Lib\site-packages`.

   | Advisory | Is it my version? | Do I reach that function? From where? | Who writes the data? | Decision | What would make me look again |
   | --- | --- | --- | --- | --- | --- |

3. One of the three affects you and gets there with data someone else writes. Show it: copy `datos/reparacion-6.json` as `datos/reparacion-7.json`, and change a piece of data that in the case the customer writes, so that something they should not see appears in their quote. The field names are in `presupuesto.py`. **Prediction** first. Use only this copy, on your machine.
4. Why does the order given by severity not work here? Did what you had written in point 1 change?

**To pick up again:** keep the table and the output from point 3.

## 5. Update and test (35 min)

1. In `pruebas/test_presupuesto.py`, add a test for the advisory you are going to deal with. It has to look at **the text of the quote**, not at the version number. `{**REPARACION, "nota": "..."}` makes a copy of the repair with another note.
2. Run the tests with `entorno-hash`, which still has the old version. Yours has to fail. Save the output:

   ```sh
   entorno-hash/bin/python -m unittest discover -s pruebas 2> antes.txt
   ```

   `2>` sends the error output to the file, which is where `unittest` writes.
3. In `requirements.txt`, change **only the version number** of that package and leave the old hash. **Prediction:** what will pip say? Try it in a new environment:

   ```sh
   python3 -m venv entorno-nuevo
   entorno-nuevo/bin/python -m pip install --no-index --find-links paquetes --require-hashes -r requirements.txt
   ```

   Is it the same message as in part 3? Does it mean the same thing?
4. Change the hash too. Install in `entorno-nuevo` and run all the tests. Save the output in `despues.txt`.
5. Run the application with `datos/reparacion-7.json` and with `datos/reparacion-6.json`.
6. Run the checker from `taller14`:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/14-lo-que-instalas-tambien-es-tu-aplicacion/check.sh .
   ```

   On Windows: `py ..\ciberseguridad\tramos\seguridad-web\labs\14-lo-que-instalas-tambien-es-tu-aplicacion\comprobar.py .`

The checker works in a temporary folder and offline. It installs with your file, changes each package without changing its version to see whether pip rejects it, and runs your tests with the flaw from advisory A put back. Its messages are in Spanish: `bien` means fine, `FALLA` means failure, and it ends with `Todo bien` (all fine) or `Para revisar` (to review). A `Todo bien` does not say that your decisions are well justified.

**Optional, with a connection.** `pip-audit` looks up known advisories for a list of versions. These packages are made up, so it is no use here. If you want to try it on a project of yours, its [README](https://github.com/pypa/pip-audit) says how to install it. It queries a service over the internet, and it does not protect you from a malicious package: it says that there too.

**To pick up again:** keep `requirements.txt`, your tests, `antes.txt`, `despues.txt` and the checker’s output.

## 6. What the assistant suggested (15 min)

The spare-parts supplier sends its price list in a **CSV** file: a text with one line per part and a comma between the code and the price. The workshop wants to read it. An assistant suggested three packages. This is what you see when you look them up in the index, without installing anything. Everything is fictional.

| Package | What you see |
| --- | --- |
| `precios-csv-facil` | There is no package with that name |
| `taller-importe` | “Reads amounts from CSV files.” Published six days ago by an account with no other packages. No link to a repository. The description is the same as that of `taller-importes`, with that sentence added |
| `lectura-planillas` | Reads `.xlsx`, `.ods` and `.csv`. Four years of versions, the latest two months ago. Three people maintain it, in a public repository that answers advisories. It brings nine other packages |

1. For each one, answer the four questions: whether it exists, whether it is the one being looked for, who maintains it and whether it is needed. Where it cannot be known, write that.
2. Decide what the workshop does. Python comes with a module called `csv`: keep it in mind.
3. Write, in no more than six lines, the list you would use next time **before** accepting a package an assistant suggested. Next to each point, put where you would look.
4. Why is it not a good idea to install it first and look at it later?

**To pick up again:** keep your list.

## 7. No help: the plant nursery (25 min)

On paper. A fictional case. A plant nursery has its own application. Any customer can upload the plan of their garden and see it drawn. The staff print labels with the name of each plant. Its `requirements.txt` has these three lines, each with its hash:

```text
vivero-etiquetas==2.10.0
vivero-planos==1.4.2
vivero-textos==0.9.5
```

The application calls `imprimir`, from `vivero-etiquetas`, and `dibujar`, from `vivero-planos`. `imprimir` calls `recortar`, from `vivero-textos`. Three advisories arrive:

- **P.** `vivero-textos`, medium severity, up to 0.9.5. Fixed in 0.9.6. `recortar` can take minutes with certain long texts.
- **Q.** `vivero-planos`, high severity, from 1.0.0 to 1.4.2. No fixed version. With a specially prepared plan, `dibujar` can show other files on the server.
- **R.** `vivero-etiquetas`, critical severity, from 2.2.0 to 2.9.3. Fixed in 2.10.0. `imprimir` can execute part of the name as code.

Whoever maintains the application wrote:

> 1. I start with R, which is the only critical one.
> 2. P does not concern us: our code does not call `recortar`.
> 3. There is no fixed version for Q, so nothing can be done until there is one.
> 4. We can relax anyway: the three hashes match, so none of the three packages has a flaw.
> 5. We added the hashes yesterday. I repeated the installation on the server, it answered `Requirement already satisfied` for all three and finished without an error. That does not prove that what is installed is what the hashes say.

Hand in:

- one decision per advisory, in the order you would deal with them, with the reason;
- a verdict on each note: whether it holds or not, and with which fact from the case;
- what you would do today about Q;
- what you would change in `requirements.txt` because of P, and what test you would write;
- how you would check what note 5 left open;
- what you cannot know from what is here.

**To pick up again:** keep your answer before opening the solution.
