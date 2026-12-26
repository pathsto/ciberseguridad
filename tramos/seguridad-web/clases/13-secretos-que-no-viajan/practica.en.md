---
original: a5c12d856cef
---
# Four leaked keys

**Help allowed: documentation** in parts 1 to 6: the class texts, the linked guides and the documentation for Git, Python and Flask. Use them to look up how something is written, not to be handed the tests or the fix ready-made. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 185 minutes in seven parts. The best place to stop is at the end of part 4: by then no leaked key works any more.

**What you need.** A terminal, a text editor, Git 2.28 or later and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then set up a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/13-secretos-que-no-viajan/inicial taller13
cd taller13
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 preparar.py
```

`cp -R` copies a folder with everything inside it. `-m venv .venv` creates the environment, and `. .venv/bin/activate` activates it in that terminal. If you close it, go back to the folder and repeat only that line. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and type `python` where it says `python3`. We have not tried the practice on Windows or Mac: if something comes out differently, note it down.

The programs keep their names and messages in Spanish; this page explains them. `preparar.py` (“prepare”) creates what follows. The keys are invented and come out at random: yours are nobody else’s.

| File | What it is |
| --- | --- |
| `repo/` | The workshop’s repository, with six commits. You work here |
| `copia/` | A copy Tomás had already downloaded. Leave it alone |
| `servicio.py` | The simulated service: it issues keys, revokes them and says whether it accepts one. It does not use the network |
| `detector.py` | Your rule goes here |
| `medir.py` | Tries your rule on sample lines |
| `reescribir.py` | Builds `limpio/`, the same repository with its history rewritten |
| `plantilla/` | `repo/` comes from here. Do not use it or edit it |

Inside `repo/` you will change `taller/claves.py`, `taller/__init__.py`, `taller/servicios.py`, `taller/static/turnos.js` and `pruebas/test_secretos.py`. The rest works. The case, the accounts and the data are fictional: Ana is a customer and Tomás does repairs.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or you still have to install.
- `No module named 'apoyo'` or `'taller'`: the tests are run from `repo`.
- `not a git repository`: the Git commands are also run from `repo`.
- `Ya hay una carpeta repo/` (“there is already a repo/ folder”): to start from scratch, move `repo`, `copia` and `limpio` somewhere else and run `preparar.py` again.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- If a test says `ERROR` and not `FAIL`, it stopped before comparing: read the last line of that block.

**If you cannot install Flask,** parts 1 to 4 and part 6 work without it. In part 5 write the code and the tests anyway, compare with the outputs in the solution and note “read” for what you did not run.

## 1. Find all four (30 min)

Read two short texts:

- §8.1, “General detection approaches”, and §9.2, “Remediation”, in [OWASP’s secrets management guide](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- “About removing sensitive data from a repository” and “About sensitive data exposure”, in [GitHub’s guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).

If the pages do not open, carry on with the readings and note that you did not check them against the source.

Go into `repo` with `cd repo`. **Prediction:** which of the four keys will show up with each search, and which will not? Run all three:

```sh
git grep -n "tlr_"
git log --all --oneline --name-status -S"tlr_"
git grep -n --untracked --no-exclude-standard "tlr_"
```

If the `git log` result fills the whole screen, move forward with the space bar and leave with the `q` key.

1. There is a commit that deleted a file. With `git show` and the commit’s number, look at what it took out.
2. Sort the results: which are keys and which are not? How could you tell?
3. Go back to `taller13` with `cd ..` and run `python3 servicio.py probar` (“try”). It asks for a key and does not show it while you paste it. Try the ones you found, and also `tlr_CAMBIAR_ESTA_CLAVE`. Note down what each one is called. `Aceptada` means accepted and `Rechazada`, rejected.
4. `claves.env` also has a key. Is it in the wrong place?

**To pick up again:** keep the three outputs on paper or in a file outside `repo`, with the keys cut short: the last four characters are enough. A copy of the whole output would be a fifth leak.

## 2. Who could have seen them (15 min)

`python3 servicio.py listar` (“list”) says what each key allows: `avisos`, sending messages to customers; `respaldo`, downloading the full copy of the database; `turnos`, seeing the free times; `repuestos`, checking prices and ordering parts. Start the table, with one row per key:

| Key | Where it was | Who could have seen it | What whoever has it can do |
| --- | --- | --- | --- |

1. The repository is private and four people can read it. For which two keys is that fact not enough to know who could have seen them? Why, in each case?
2. Which one worries you most, and why? Look at what it allows, not only at where it was.
3. Look at `taller/servicios.py`. Which line wrote the key to the log? Where had it read it from?

**To pick up again:** keep the table.

## 3. A small detector (30 min)

1. Run `python3 medir.py lineas`. It shows ten invented lines. Before writing any code, mark on paper which ones hold a secret.
2. In `detector.py`, complete `sospechosa` (“suspicious”): it receives a line and returns `True` if it might hold a secret. Start with a single rule, the shape of the service’s keys: `tlr_` and 32 letters or digits.
3. **Prediction:** how many false alarms will it give and how many will it miss? Run `python3 medir.py`. `bien` is right, `de más` is a false alarm and `se escapa` is a miss.
4. Add a second rule to bring down the misses. Measure again and note both numbers. If the rule gives a false alarm, do not throw it out yet: decide whether it is worth it.
5. Now run `python3 medir.py nuevas`, with lines you have not seen. **Do not change the rule after looking at them.** Note both numbers.
6. Run `python3 detector.py repo`. Which of the four keys do not appear, and why?

**If you get stuck:** `re.search(modelo, renglon, re.IGNORECASE)` searches without distinguishing upper and lower case. `(clave|llave|token)` accepts any of the three words, and `\s*`, whatever spaces there are.

**To pick up again:** keep `detector.py` and the numbers from each run.

## 4. Make them stop working (15 min)

1. **Prediction:** if you delete a key from the code, what will `servicio.py probar` say about it?
2. Revoke all four, using each one’s name:

   ```sh
   python3 servicio.py revocar avisos
   ```

3. Try each old key again with `python3 servicio.py probar`. Where will you get the one that is no longer in today’s files?
4. What stopped working in the workshop? Answer by reading `taller/servicios.py`.
5. Issue a new key only for what the application uses. Which one does not need it?

   ```sh
   python3 servicio.py emitir avisos
   ```

   The new key is left in `repo/claves.env` and is not shown.
6. Look at `repo/claves.ejemplo.env`. Why can that one be in Git?

**To pick up again:** add two columns to the table, “Revocation” and “How I checked it”.

## 5. Stop them leaking in the same place (50 min)

**Do not touch the `taller/` folder yet.** Work from `repo`.

1. Read `pruebas/test_modelo.py`. `Taller()` sets up a temporary workshop with its own keys, different from yours. `self.ana` and `self.tomas` are **test clients**: they make requests to the application without opening a port.
2. In `pruebas/test_secretos.py` complete `respuestas` (“responses”), the round of requests, and write six tests:
   - that no response in the round carries a key, either in the text or in the headers. Add to the round the page for logging a repair (`/reparaciones/nueva`), `/static/turnos.js`, `/turnos`, a part (`/repuestos/pantalla`, with Tomás’s account) and the page that comes out when the service rejects a key. To cause it: `self.taller.servicio.revocar("repuestos")`;
   - that the log does not carry the key when a part is requested, and still says which one was requested;
   - that without one of the three keys the application does not start;
   - that with the example one it does not either;
   - that Tomás can send a message: `self.tomas.post("/reparaciones/1/avisar")` answers 303, which sends you back to the repair’s page;
   - that `/turnos` gives Ana the list of times: `["9:00", "11:30", "16:00"]`.
3. **Prediction:** which ones will fail before the fix? Run the tests and save the output:

   ```sh
   python3 -m unittest discover -s pruebas 2> ../antes.txt
   ```

   `discover -s pruebas` runs the tests in that folder, and `2>` sends the error output, which is where `unittest` writes, to the file.
4. Fix the application:

   | File | Rule |
   | --- | --- |
   | `taller/claves.py` and `taller/__init__.py` | If one of the three keys is missing, is empty or is the example one, `create_app` raises an error that **names** it and shows no values |
   | `taller/servicios.py`, messages | The key comes from `claves.env` |
   | `taller/servicios.py`, new route `/turnos` | Only for someone signed in. It asks the service for the times with the `TURNOS` key and returns them with `jsonify`, which builds a JSON response |
   | `taller/static/turnos.js` | No key. It asks `/turnos` for the times |
   | `taller/servicios.py`, log | It still says which part was requested, without the key |

5. Run the tests again and save the output in `../despues.txt`.

**If you get stuck:**

- `CLAVE.findall(texto)` gives a list of the keys that appear. Comparing its **length** with 0 has an advantage over `assertNotRegex`: if the test fails, it does not write the key on the screen.
- `f"{respuesta.headers}{respuesta.text}"` joins the headers and the body. Request a `/static/` file with `buffered=True`, so that it gets closed.
- `with self.assertLogs("taller", level="INFO") as hoja:` collects what is logged inside the block, and `hoja.output` is the list of lines.
- `with self.assertRaises(RuntimeError):` passes if that error is raised inside. `self.taller.arrancar({...})` builds the application with the keys you give it, and `self.taller.claves` is the complete dictionary.
- `current_app.extensions["claves"]` has the keys that were read at the start.
- `@rutas.get("/turnos")`, above a function, makes Flask run it when someone requests that address; what the function returns is the response. `repuesto`, in the same file, is a model: `pedir_rol("cliente")` stops the request if whoever is asking has not signed in with that role.
- `fetch` sends the session cookie when the address is on the same site and port: that is what it does by default, according to [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).

**Optional:** `python3 servir.py` opens the workshop at `http://127.0.0.1:8018`, on your machine only, and shows the passwords once. Sign in as `ana` and open «Cargar una reparación».

**To pick up again:** keep the files and both outputs.

## 6. Clean up and check (20 min)

1. In `registro/taller.log`, replace each key with `[clave quitada]` (“key removed”). Do not delete the lines: they say what was requested and when.
2. From `repo`, see with `git status` what changed. **Before storing it**, run `python3 ../detector.py .` and go over `git diff`. Then:

   ```sh
   git add taller pruebas
   git commit -m "Leer las claves de claves.env y no mostrarlas"
   ```

3. **Prediction:** will `git log --all --oneline -G"tlr_[A-Za-z0-9]{32}"` still find anything? Run it. `-G` accepts a regular expression.
4. Go back to `taller13` and run `python3 reescribir.py`. It builds `limpio/`, with the history rebuilt without any key. It is a program made for this practice: on a real repository you use `git filter-repo`, the tool GitHub’s guide explains. Compare using `-C`, which tells Git which folder to work in:

   ```sh
   git -C limpio log --all --oneline -G"tlr_[A-Za-z0-9]{32}"
   git -C copia log --all --oneline -G"tlr_[A-Za-z0-9]{32}"
   ```

5. How many commits keep their number in `limpio`? What would happen to Tomás if you replaced the repository with that one? Explain why neither route, deleting the file or rewriting the history, was enough without part 4.
6. Complete the table with the last column:

   | Key | Where it was | Who could have seen it | Revocation | Test |
   | --- | --- | --- | --- | --- |

7. Run the checker from `taller13`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/13-secretos-que-no-viajan/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\13-secretos-que-no-viajan\comprobar.py .`

The checker looks at the state of the service and the repository, tries your application in a copy and then adds seven flaws to it, one at a time: each one has to make some test of yours fail. It does not know in what order you did things, or whether your table is right.

**To pick up again:** keep the table and the checker’s output.

## 7. No help: the puppet theatre (25 min)

On paper. A fictional case. A puppet theatre sells tickets online. Its repository is private and four people can read it, each with their own copy. Today, during a review, this turns up:

- **A.** In `static/pago.js`: `const LLAVE = "cobro_publica_8Kd…"`. The payment service’s documentation says that `cobro_publica_` keys were made for the browser and only serve to open the payment form.
- **B.** In a commit from three months ago, a file since deleted with `cobro_privada_x2P…`. According to the same documentation, it can be used to refund payments. The service still accepts it.
- **C.** In `claves.env`, on the server, another `cobro_privada_` key, different from the one in B. Only the program’s account can read the file, and `.gitignore` has named it since the first commit.
- **D.** In another old commit, `socios.csv`, since deleted: name, phone number and address of 120 people.
- **E.** In a photo of the rehearsal, published on the page, you can read on the wall: `wifi oficina: marionetas2019` (“office wifi”).

Someone rewrote the history, replaced the shared repository with it and left this note: “Nothing from B or D is left in the repository. I ran the detector and it gave zero. As it is also private, there is nothing more to do. All that is left is to change the key in A, which is in plain sight”.

The detector looks for `cobro_publica_` or `cobro_privada_` followed by letters and digits, in the text files Git tracks today. When it was run, A was still in its place.

Hand in:

- for each one, from A to E: who could have seen it, whether it can be revoked and what to do;
- what you would do first and how you would check that it was done;
- a verdict on the note: which part is true and which conclusion does not follow;
- one fact in the note that cannot be true as it is told, and why;
- in which of the five rewriting the history is justified, and what is missing for it to be of use;
- what you cannot know from what is here.

**To pick up again:** save your answer before opening the solution.
