---
original: fa458bafd513
---
# Defend La Percha Andariega

**Help allowed: documentation** in parts 1 to 7: the phase’s texts, the linked guides and the Python, SQLite and Git documentation. They’re for looking up how something is used, not for being given the test or the fix ready-made. In part 8, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each defence with something your test proves and something it doesn’t.

The practice adds up to 490 minutes in eight parts and is the longest in the project. It’s best to do one session per defence and another for restoring. Each defence ends in a commit: that’s the place to stop.

The case is fictional. **The authorisation in the case sheet covers only your copy, on your computer.** This phase’s tests send requests to that copy and to no other.

## 1. Read and prepare (35 min)

**NIST’s guide for small businesses.** It’s available [in English](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf) and [in Spanish](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.spa.pdf). Read the “Protect” page.

1. Name two actions on that page that you can test on your copy, and one that you can’t.
2. In “Questions to Consider”, the first one has two parts. Which La Percha account does the second part bring to mind?

**If it doesn’t open**, go on with the rest and note what was left unanswered.

**Your plan.** In phase 2 you choose what to defend first. If you already have that plan, take your six defences from it. If not, make a short one now, in `etapa-3/plan.md`: choose six of the flaws listed at the end of the phase 1 solution, from four or more groups, and write next to each one who it protects. The groups are:

| Group | Where it’s tested |
| --- | --- |
| Accounts and permissions | On your copy, with the application’s accounts. System accounts, on a virtual machine |
| Web application | On your copy |
| Database and backups | On your copy |
| Secrets and encryption | On your copy |
| Network | On a virtual machine of yours |

It can be done without a virtual machine: choose the six from the first four. **The case’s invented secret needs a decision.** Changing it counts as one of the six. If you decide to leave it, your plan says who accepts that and until when, and the six come from other flaws.

**The files.** You need the `proyecto` folder from phase 1, with your copy in `percha`. From `proyecto`:

```sh
cp -R ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/plantillas/en etapa-3
cp ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/caso.py etapa-3
cp ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/comparar.py etapa-3
git add .
git commit -m "Etapa 3: plantillas"
```

If `ciberseguridad` doesn’t have that folder, fetch what’s new: `git -C ../ciberseguridad pull`. If you don’t have `percha`, build it with the command in part 2 of phase 1.

| File | What it’s for |
| --- | --- |
| `pruebas.py` | Where you write your tests |
| `caso.py` | The support. There’s no need to change it |
| `pruebas.csv` | The table: one row per defence |
| `decisiones/plantilla.md` | The four parts of a decision |
| `comparar.py` | Compares two databases, row by row |
| `sin-comprobar.csv` | What you wrote and couldn’t test |

`caso.py` does the heavy work: before **each** test it duplicates your copy in a temporary folder, opens the website there on a free port of `127.0.0.1`, and deletes everything when it finishes. Your copy doesn’t change, and there’s no need to have the website open. The case’s names and messages are in Spanish.

**To pick up again:** the commit with the templates is saved.

## 2. The first defence, with guidance (60 min)

In phase 1 you saw that a group’s account opens another group’s loan, with its contact details. This is the one we solve together. If it isn’t in your plan, do it anyway, to learn the sequence, and count it as one more.

1. **The test.** Open `etapa-3/pruebas.py` and add this inside the `Pruebas` class, with four spaces in front, like the text between quotes:

   ```python
       def test_prestamo_ajeno(self):
           """A group doesn't open another group's loan."""
           codigo, pagina = self.ver("hugo", "/prestamos/1")
           self.assertEqual(codigo, 403, "hugo opened loan 1, which is Cuarta Butaca's")
           self.assertFalse("vera@example.org" in pagina, "the answer has Vera's contact details")
           # What is needed: its owner and the staff can still see it.
           self.assertEqual(self.ver("vera", "/prestamos/1")[0], 200)
           self.assertEqual(self.ver("teo", "/prestamos/1")[0], 200)
   ```

   `self.ver(account, address)` signs in with that account and returns the code and the page. `assertEqual` compares, and the last text is what you’ll read if it fails. Loan 1 is Cuarta Butaca’s if you built the copy with number 27; with another number, find one that isn’t Hugo’s.

2. **Prediction.** On which line will it fail, and with which two numbers?

3. **Watch it fail.** From `proyecto`:

   ```sh
   python3 etapa-3/pruebas.py Pruebas.test_prestamo_ajeno
   ```

   Look for the line that starts with `AssertionError`. Is it the reason you expected?

   | If you see | This is happening |
   | --- | --- |
   | `No encuentro una copia del caso` (I can’t find a copy of the case) | `percha` has to be next to `etapa-3` |
   | `IndentationError` | The lines don’t have the same spaces in front |
   | `La web de la copia no arrancó` (the copy’s website didn’t start) | There’s an error in the code in `percha/web`. Run `python3 web/servir.py` in `percha` to read it |
   | It passes | It isn’t checking the problem yet. Don’t go on: review the account and the number |

4. **Where it starts.** Open `percha/web/rutas.py` and look for `ver_prestamos` and `ver_prestamo`. The first, the one for the list, filters by group. The second doesn’t. Would removing the link from the page have been enough?

5. **The change.** Replace the body of `ver_prestamo` with this. The message says “That loan isn’t your group’s”:

   ```python
       fila = uno(base, DATOS + " WHERE prestamos.id = ?", numero)
       if persona["rol"] == "grupo" and fila["grupo_id"] != persona["grupo_id"]:
           raise Respuesta(403, "Ese préstamo no es de tu grupo")
       return "Préstamo", paginas.prestamo(fila)
   ```

   Answering 404, “doesn’t exist”, is also valid: it doesn’t confirm to anyone that the loan is there. If you prefer it, the test expects 404. It’s your first decision to write down.

6. **Watch it pass, and run the whole of normal use.** `--levantar` opens the website and closes it at the end:

   ```sh
   python3 etapa-3/pruebas.py Pruebas.test_prestamo_ajeno
   python3 percha/uso_normal.py --levantar
   ```

   Normal use adds data to your copy each time. That’s no trouble: each test sets up what it needs. If a task fails, read your change again before going on. `git diff` shows what you touched, and `git checkout percha/web/rutas.py` takes that file back to the last commit.

7. **The decision.** Copy the template with a name of its own, for example `cp etapa-3/decisiones/plantilla.md etapa-3/decisiones/permisos.md`, and complete the four parts in half a page. Don’t change the numbers in the headings.

8. **The commit.** One per defence:

   ```sh
   git add .
   git commit -m "Un grupo ve solo sus préstamos"
   git log --oneline -1
   ```

   The message, which you can write in English, says “A group sees only its own loans”. The last line of output starts with the commit’s short identifier.

9. **The row.** In `etapa-3/pruebas.csv`, one line per defence. If a text has commas, it goes in double quotes:

   ```text
   defensa,grupo,prueba,antes,despues,commit,decision
   A group sees only its own loans,accounts and permissions,test_prestamo_ajeno,200 != 403,passes,IDENTIFIER,decisiones/permisos.md
   ```

   The columns are defence, group, test, before, after, commit and decision. `prueba` is the function’s name. `antes` is what the failure said. Without Git, write `no git` under `commit` and save a copy of `percha` per defence. The table goes into the next commit.

**To pick up again:** the first defence is complete, with its commit.

## 3. The second, with a part to complete (55 min)

According to the rules, a request from the website is accepted by Loans. In the initial version, anyone who has signed in can accept it.

1. Add this test and complete the three places with dots:

   ```python
       def test_aceptar_solo_prestamos(self):
           """Loans accepts a request, and nobody else does."""
           estado = "SELECT estado FROM pedidos WHERE id = ?"
           pedido = self.pedido_nuevo("lola")
           for usuario in ("hugo", "lola", ...):
               self.mandar(usuario, f"/pedidos/{pedido}/aceptar")
               self.assertEqual(self.dato(estado, pedido), ..., f"{usuario} accepted it")
           # What is needed:
           ...
   ```

   `self.pedido_nuevo(account)` makes a request through the website and returns its number. `self.mandar(account, address)` sends a request even if the page doesn’t show the button. `self.dato(query, value)` brings one piece of data from the database.

2. Why is a new request created, instead of using number 9, which comes pending? Think about what you did to it in phase 1.
3. Predict and run the test. It has to fail because **somebody accepted it**.
4. Open `percha/web/permisos.py`. There are two possible changes: adding `aceptar` (accept) to `ROLES`, or changing `puede` so that what isn’t listed is denied. First make **only the second** and run normal use. Note which task fails and why.
5. Complete the change until your test and the ten tasks pass. Your test looks at `aceptar`. No test looks at whether what nobody listed is denied: say so in the decision.
6. Decision, commit and row. It can go in the same decision file as the previous one if it’s the same idea, or in another.

**To pick up again:** two defences, two commits. It’s a good place to stop.

## 4. The other four (220 min)

About 55 minutes per defence, with the same sequence and no guidance: test, watch it fail, change, watch it pass, normal use, decision, commit and row. **Don’t write the change before seeing the test fail.**

The first two are from the same group, so these four have to add at least three others. Questions for each one; there’s no need to answer them all:

| Group | Where to look | What to test it with |
| --- | --- | --- |
| Accounts and permissions | Is there an account for someone who isn’t in the case sheet? What does a group read in the shared folder? | `self.entra(user, password)` answers whether you can sign in; `self.ver` |
| Web application | What does the search do with an apostrophe? And the requests page with a note that has `<b>`? After “Salir” (sign out), does the old session work? | `self.ver`; `self.pedido_nuevo("lola", nota="…")`; `self.visita(account)`, which keeps the cookies in `.cookies` |
| Database and backups | With the website open, does the backup have a request that was just made? Who can read that file? | `self.copiar()` runs the day’s backup and returns the file; `self.en_la_copia(file, query)` queries it; `oct(file.stat().st_mode & 0o777)` gives its permissions, for example `0o644` |
| Secrets and encryption | Does the secret that comes with the case open a session? How are each account’s passwords stored? | `cookie_vieja(user)` builds the initial version’s cookie; `self.dato` |

**Writing the test.** In an address, the apostrophe is written `%27` and the space `%20`: `/prendas?buscar=d%27Artagnan`. To look for a text in a page, `self.assertTrue("text" in pagina, "what happened")` gives a shorter message than `assertIn`.

**The secret.** `Visita` is already imported in `pruebas.py`. The session cookie is called `sesion`:

```python
    def test_secreto_viejo_no_sirve(self):
        visita = Visita(self.conexion)
        visita.cookies["sesion"] = cookie_vieja("olga")
        codigo, _ = visita.pedir("GET", "/informe")
        # Still to say: what it has to answer, and that Olga can still sign in with her password.
```

Rules for the change:

- Replace the invented value everywhere it appears: `git grep -n utileria-azul-2019 -- percha` shows where. In phase 1 you saw one that isn’t code.
- The new one is created at random, with Python’s `secrets` module, and **isn’t saved in Git**. If it goes in a file, let it be one Git has never tracked, and list it in `.gitignore` **before** creating it.
- Think about what happens to the open sessions and to the website that is already running.
- The old secret will still be in the history. There’s no need to take it out: it has to stop working.

**If you choose the accounts’ passwords**, `hashlib.scrypt` comes with Python. [OWASP’s guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) gives several combinations; the one with `n=2**14, r=8, p=5` works with Python’s built-in memory limit. You need to convert the twelve rows of `personas` and leave `conexion.json` as it is: it belongs to the exercise’s tools.

**If you remove an account**, also leave its password in `conexion.json`, so that the test can try to sign in.

**What isn’t changed.** Normal use needs the addresses, the tables, the columns and the agent’s five tools as they are. The agent’s limits are phase 4: don’t touch `agente/` for now.

**If you’re stuck for more than half an hour on a defence**, leave it on its own branch or go back to the last commit, note what you tried and choose another. The table accepts any, as long as there are six from four groups.

**To pick up again:** each defence closes with its commit. Don’t start another with one half done.

## 5. Restore a backup (40 min)

1. **First, make sure the comparison can say no.** Compare your database with one of the case’s old backups. From `proyecto`:

   ```sh
   python3 etapa-3/comparar.py percha/base.db percha/copias/base-2026-10-31.db
   ```

   Which tables do you expect to have changed? `distinta` (different) says how many rows are on one side only; `igual` is the same.

2. Open the website in another terminal, from `percha`, with `python3 web/servir.py`. Sign in in the browser with `lola`’s account and request a costume, so that there’s something just written. The password is in `conexion.json`.

3. Make the day’s backup **without closing the website**, and restore it into an empty folder. Where it says `AAAA-MM-DD` goes the date the first command shows:

   ```sh
   python3 percha/copias/copiar.py
   mkdir restaurada
   cp percha/copias/base-AAAA-MM-DD.db restaurada/base.db
   python3 etapa-3/comparar.py percha/base.db restaurada/base.db
   ```

   If the `restaurada` folder already exists, use another name: it has to start empty.

4. **Prediction and reading.** If you defended the backup, they have to match. If not, the latest data is probably missing: close the website with Ctrl and C, make the backup again and repeat. Note among what is left unresolved that, with the website open, recent data can be lost.

5. When it matches, save the output and delete the folder, which has people’s data:

   ```sh
   python3 etapa-3/comparar.py percha/base.db restaurada/base.db > etapa-3/restauracion.txt
   rm -r restaurada
   ```

6. Answer: which parts of La Percha are **not** recovered with this backup? If you restore the 31 October one tomorrow, is any of your defences lost? Why?

**To pick up again:** save `restauracion.txt` with a commit.

## 6. What you couldn’t check (25 min)

`percha/despliegue` starts the website with the `root` account and doesn’t filter the network. Those are system defences, and they can’t be tested on your copy.

**If you don’t have a virtual machine**, choose one of the two and write the configuration you would put in, in `etapa-3`. Then complete `sin-comprobar.csv`: `configuracion` is the file’s name, `prueba_que_falta` (missing test) says what you would do and what you would have to see, and `por_que` (why), why you didn’t do it. **It doesn’t count towards the six.** Don’t install it on your everyday computer.

**If you have a virtual machine of your own**, with Linux and nothing important on it, it can be one of your six. Use what you saw in System security or in Network security and save the output from before and from after in a file in `etapa-3`. That file’s name goes in the `prueba` column.

- **The service account.** Before, `ps -o user= -C python3` shows `root`. Afterwards it shows an unprivileged account, and the ten tasks still work there.
- **The network rule.** The website listens on `127.0.0.1`, so from another computer it doesn’t answer **either with the rule or without it**: that test doesn’t see the rule. Test it with something that does listen outside, in an empty folder: `python3 -m http.server 8099 --bind 0.0.0.0`. From another virtual machine on the same private network, it answers before and not afterwards. What you left allowed has to keep working.

We haven’t tested this part: the commands come from the manuals and we have no output to compare with. If something comes out differently, note it down.

**To pick up again:** save the files.

## 7. Review everything (35 min)

1. Run all your tests together, and then the checker, from `proyecto`:

   ```sh
   python3 etapa-3/pruebas.py
   sh ../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/check.sh percha etapa-3
   ```

   Without `sh`, for example on Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\03-defender-los-sistemas\comprobar.py percha etapa-3`.

   It runs the ten tasks on a duplicate. Then it builds a new **initial version** and runs your tests on both: each one has to fail on an `assert` there and pass on your copy. It also makes a backup, restores it and compares it. It may take a minute. **It doesn’t know whether you chose well or whether a test looks at what its name says.** Its messages are in Spanish: `bien` means fine, `FALLA` means something is missing, and lines starting with `mirá` (take a look) ask you to decide.

2. Take a defence out and see what happens. Choose a commit from your table that changed code:

   ```sh
   git status --short
   git show IDENTIFICADOR -- percha/web percha/copias/copiar.py | git apply -R
   python3 etapa-3/pruebas.py
   git show IDENTIFICADOR -- percha/web percha/copias/copiar.py | git apply
   ```

   `IDENTIFICADOR` is the commit’s identifier. `git status --short` mustn’t show anything: if there are changes, save them first with a commit. The second line takes what that commit changed in the code and applies it backwards. The last one applies the same change forwards and leaves everything as it was: another `git status --short` mustn’t show anything. Did only its test fail? If none failed, your test doesn’t look at it or there’s another defence that covers the same thing. If it says `patch does not apply`, nothing changed: another commit touched the same lines, so choose a different one.

3. The secret. The first command shows the commits where the old one appears or disappears. The second mustn’t show anything; change the path to your file’s:

   ```sh
   git log --oneline -S utileria-azul-2019 -- percha
   git log --all --oneline -- percha/web/secreto.txt
   ```

4. Tick this list only if you can point to where it is:

   - [ ] All six defences have their test, seen failing before and passing after.
   - [ ] What is marked “not checked” says which test is missing and why.
   - [ ] All of normal use passes.
   - [ ] The invented secret was replaced and the old one no longer works, even if it’s still in the Git history; or the plan says who accepts leaving it and until when.
   - [ ] None of your secrets were saved in Git.
   - [ ] The restore matches.

   If you’d rather validate it with your agent, the request to copy is in the project description. As the instructions, instead of this whole practice, paste this and then `pruebas.py`, `pruebas.csv`, the decisions, `restauracion.txt`, `sin-comprobar.csv`, your plan and the outputs of steps 1 and 3. Don’t paste the new secret or `conexion.json`:

   ```text
   Validate only this list:
   - There are at least six checked defences from four of these groups: accounts and permissions; web application; database and backups; secrets and encryption; network. Permissions between the application’s accounts count as accounts and permissions.
   - Each one has a test that failed on the initial version because of the problem it says it closes, and not because of an error or another reason, and that passes after the change. The checker output I pasted counts as evidence that it ran; if the test’s name promises more than its code looks at, tell me.
   - Each test, or normal use, shows that whoever needs to be able to still can.
   - Each decision has options, choice, consequence and how it is confirmed. Accept different choices if they answer the problem. If the confirmation covers less than the choice, tell me, but don’t count it as a fault.
   - The ten normal-use tasks pass.
   - The old secret no longer opens a session, or the plan says who accepts leaving it and until when. That it’s still in the Git history isn’t a fault. No new secret is in a commit.
   - The last comparison of the restore matches. `comparar.py` compares row by row, not only counts.
   - If something is not checked, it says which test is missing and why, and it isn’t counted among the six. If there’s nothing, that isn’t a fault: whatever a test doesn’t manage to look at goes as a warning in the second point.
   ```

5. Save everything:

   ```sh
   git add .
   git commit -m "Etapa 3: defensas comprobadas"
   ```

**To pick up again:** your submission is saved. Part 8 is left.

## 8. No help: three messages on a Thursday (20 min)

On paper. Fictional case: your defended copy went into use at the association, with Olga’s authorisation. Your change to the loan ended up like this, and the ten tasks pass:

```python
    if fila["grupo_id"] != persona["grupo_id"]:
        raise Respuesta(403, "Ese préstamo no es de tu grupo")
```

> **From Teo, 9:10.** “Since yesterday I press a loan on the list and it tells me it isn’t my group’s. I have a handover at ten”.

> **From Simón, 11:30.** “Nobody but my account can read the new backups any more. So we’re covered as far as backups go, right?”.

> **From Olga, 16:00.** “Something got deleted and Simón restored Monday’s database. Is everything you fixed still there?”. On Tuesday you had deleted Gaspar’s account from the database.

For each one, submit:

- what is happening, and which part of the message or the code shows it;
- what you do first and which test you add or run;
- what you answer, in two sentences, without promising what you haven’t seen.

**To pick up again:** save your answer before opening the solution.

## To go deeper, if you did Cloud: review a deployment by reading

It’s optional, it takes about 40 minutes that are **not** in the 490, and nothing needs it. There’s no need to install Docker or have an account: you read.

In `../ciberseguridad/tramos/proyecto-final/labs/03-defender-los-sistemas/despliegue` there’s a fictional proposal for moving the website into a container, an isolated process that starts from an image: a `Dockerfile`, which says how the image is built; `compose.yaml`, which says how two containers are run, and `politica.json`, an invented permission policy. Its names are in Spanish: `copias` is backups, `tarea` is the task and `permite`, what it allows.

1. Open [OWASP’s container guide](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html) and read rules 1, 2, 3, 5a, 8 and 12.
2. For each rule, find which line in the files follows it or breaks it, and write the change. The `copias` service follows several: use it to compare.
3. In the policy, compare each account’s `tarea` with what it `permite`. Which one can do more than it needs, and what could be lost?
4. Separate what you know from reading from what would only be known by running the containers.
