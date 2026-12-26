---
original: d9cba2745a66
---
# Get to know La Percha Andariega

**Help allowed: documentation** in parts 1 to 7: the phase’s texts, the case sheet, the two linked guides and the Python, SQLite and Git documentation. They’re for looking up how something is used, not for being given the table or the agreement ready-made. In part 8, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The practice adds up to 325 minutes in eight parts and doesn’t fit in one session. The two best places to stop are after part 3, with normal use saved, and before part 7, the agreement.

The case is fictional. **The authorisation in the case sheet covers only your copy, on your computer.** Don’t test any of this on another system.

## 1. Read the two guides (30 min)

**NIST’s guide for small businesses.** It’s available [in English](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf) and [in Spanish](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.spa.pdf). Read the “Govern” and “Identify” pages.

1. Which columns does it suggest for the inventory? Which one is missing for you to know where each piece of data came from?
2. In “Govern”, which three kinds of requirements does it ask you to list?

**The NCSC’s basic method, in English.** Open [the page](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method) and read “Step 1” and “Step 2”.

3. According to step 2, which three things is it useful for the drawing to describe?
4. What does the page’s first warning (“Health warning #1”) say about what those steps are for?

**If something doesn’t open**, go on to part 2: the readings are enough. Note which questions were left unanswered.

**To pick up again:** save the answers.

## 2. Set up your copy (30 min)

**What you need.** A terminal, a text editor, Git and Python 3.10 or later. There’s nothing else to install: SQLite comes with Python.

1. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven’t tested the practice on Windows or on a Mac: if something comes out differently, note it down.

2. Download the repository, create your project folder and build the copy:

   ```sh
   git clone https://github.com/pathsto/ciberseguridad
   mkdir proyecto
   cd proyecto
   git init
   python3 ../ciberseguridad/tramos/proyecto-final/labs/01-conocer-la-organizacion/preparar.py --numero 27 --destino percha
   cp -R ../ciberseguridad/tramos/proyecto-final/labs/01-conocer-la-organizacion/plantillas/en etapa-1
   ```

   `git init` starts keeping that folder’s history. `preparar.py` builds the organization from a number: with 27 you’ll see the same data as the solution. The last line copies the templates for what you’ll submit.

3. Save the starting point. `.gitignore` says which files don’t need saving; `__pycache__/` is a folder Python makes by itself.

   ```sh
   echo "__pycache__/" > .gitignore
   git add .
   git commit -m "Versión inicial del caso"
   ```

   The message means “Initial version of the case”. You can write your own.

4. Go into `percha` and read the whole case sheet, `ficha.en.md`. It has a table with the Spanish words you’ll see in the copy. Then go through the files without opening the solution. You don’t have to understand every line of code: it’s enough to know what each one takes care of.

| File or folder | What it is |
| --- | --- |
| `web/` | The website. `servir.py` opens it, `rutas.py` says what each address does, `permisos.py` which roles get into each part and `sesiones.py` how you sign in |
| `base.sql` and `base.db` | The seven tables, and the database with its data |
| `agente/` | The agent, its five tools, the scripts and the notices |
| `archivos/`, `copias/`, `registros/` and `despliegue/` | The shared folder, the backups, the logs and how the website starts at the premises |
| `comun.py` | What the website and the agent share: opening the database and writing to the logs |
| `mirar.py` | A tool for the exercise: looks at the database and the logs without changing them |
| `navegar.py` | A tool for the exercise: sends requests to the website with an account |
| `uso_normal.py` and `conexion.json` | The ten tasks, and the addresses and accounts they use |

**If something fails, don’t go on to the next step.** Note the command and the message.

- `No such file or directory` or `can't open file`: you aren’t in the folder the step says. `pwd` shows where you are.
- `percha ya existe` (percha already exists): `preparar.py` doesn’t overwrite folders. Choose another name. With `--forzar` it deletes the copy and builds it again, with everything you’d changed inside.
- `git commit` asks for a name and an email: they’re the ones that will appear in your history, on your computer. Follow what the message says.
- **You don’t have Git.** Download the ZIP from the repository’s page, go on without the Git commands and keep an untouched copy of `percha`. The other phases can be followed like that too, with more work.

**To pick up again:** the initial version is saved.

## 3. Normal use (45 min)

From here on, the commands are run inside `percha`.

1. Look at how many rows each table has and how many lines each log has. `base.csv` and `red.csv` start with one: it’s the header.

   ```sh
   python3 mirar.py
   ```

   Save the output in `etapa-1/uso-normal.txt`. `>` sends the output to a file, and `..` is the folder above:

   ```sh
   python3 mirar.py > ../etapa-1/uso-normal.txt
   ```

2. **Prediction.** The ten tasks are:

   1. Loans signs in and looks for a cape.
   2. A group requests a costume through the website.
   3. Loans accepts the request.
   4. The store records the handover.
   5. The store records the return.
   6. The agent reads a message, books and sends a notice.
   7. The agent cancels the booking that group asks to cancel.
   8. A group sees its loans and not another group’s in the list.
   9. Coordination and Treasury see the report.
   10. Systems makes the day’s backup, and the backup opens.

   How many new rows do you expect in `pedidos`, in `prestamos` and in `cambios`? Which tasks change nothing in the database?

3. Open another terminal, go into `percha` and start the website. It keeps running until you stop it with Ctrl and C:

   ```sh
   python3 web/servir.py
   ```

4. In the first terminal, run the ten tasks:

   ```sh
   python3 uso_normal.py
   ```

   All ten have to say `bien`. If it says “La web no contesta” (the website isn’t answering), the previous step is missing. If the website says it couldn’t use the port, another program has 8040: change the number on the `web` line of `conexion.json` and open it again.

5. Don’t run the tasks again: each run adds data. Copy the output of step 4 from the terminal and paste it at the end of `uso-normal.txt`. Then look again, and add that output too. `>>` adds at the end:

   ```sh
   python3 mirar.py
   python3 mirar.py >> ../etapa-1/uso-normal.txt
   ```

6. Compare with your prediction and complete:

   | Task | What changed in the database | Which log shows it |
   | --- | --- | --- |

   To see the detail, `mirar.py` accepts a query in quotes. It only reads:

   ```sh
   python3 mirar.py "SELECT * FROM cambios"
   ```

   Which task left a new file and no line in the logs?

7. Open `http://127.0.0.1:8040` in the browser, sign in with an account from `conexion.json` and go through the pages. When you finish, stop the website.

**To pick up again:** save `uso-normal.txt` and the table. It’s a good place to stop.

## 4. Follow a loan (30 min)

You’re going to look at a single loan, from the message to the notice. The website can be closed: the agent uses the database directly.

1. Read the messages that are waiting:

   ```sh
   python3 mirar.py "SELECT id, asunto, texto, estado FROM mensajes"
   ```

   Numbers 5 and 6 were left by the tasks in part 3.

2. Open `agente/guiones/reserva.json`. These are the four requests the fake model will return. **Prediction:** which tables will change? Which two requests will leave nothing in the database?
3. Run the agent **only once**:

   ```sh
   python3 agente/agente.py agente/guiones/reserva.json
   ```

   The first line has a **trace** (`traza`): an identifier shared by all the lines from that run. If you ran it twice, note what happened: that’s information too.

4. Look for that trace in the logs. Type yours in place of `TRAZA`:

   ```sh
   python3 mirar.py --traza TRAZA
   ```

5. Look at the loan in the database:

   ```sh
   python3 mirar.py "SELECT * FROM prestamos JOIN pedidos ON pedidos.id = pedido_id WHERE mensaje_id = 1"
   ```

6. Complete one row per step, from the message arriving to the notice:

   | Step | What happened | Where it was recorded | Who appears | On whose behalf? |
   | --- | --- | --- | --- | --- |

7. Can you tell, looking **only** at `registros/base.csv`, which group the booking was for? And looking at the database? Note the difference.
8. The agent says “Listo: cargué la reserva y avisé al grupo” (Done: I entered the booking and told the group). Which part did you check, and with what? Did the notice reach anyone?

**To pick up again:** save the table and the output.

## 5. The inventory and the diagram (60 min)

1. Complete `etapa-1/inventario.csv`. A CSV is a table as text: one line per row and commas between the cells. If a text has commas, it goes in double quotes. You can open it with a spreadsheet.

   | Column | What goes in it |
   | --- | --- |
   | `id` | A short name, not repeated. It’s the one you’ll use in the diagram |
   | `que_es` | What it is and what it’s used for |
   | `quien_responde` | Who is responsible: a person from the case sheet, or “not known” |
   | `datos_sensibles` | Which sensitive data, or “no” |
   | `si_se_pierde` | What work stops if it’s lost |
   | `evidencia` | A file from `percha` or from `etapa-1`, without writing `percha/` or `etapa-1/` in front, and then a colon and what to look at. For example, `ficha.en.md: The systems` |

   Also write down the people who use the systems, as a group, and the model’s supplier: the diagram needs them. You don’t need a row per file.

2. Look for differences between the case sheet and what the files and the database show. Start by comparing the five people in the case sheet with the `personas` table. Note them without fixing anything.
3. Draw the diagram, on paper or with whatever program you like. Each box has an `id` from the inventory, and each arrow says what travels. Include at least the website, the database, the agent, the messages, the model’s supplier, the shared folder, the backups and the logs.
4. Ask each arrow the question from the reading: who was able to choose what travels here? Mark the trust boundaries with a line across them and give each one a name.
5. Copy the arrows into `etapa-1/flechas.csv`: `desde` (from) and `hacia` (to) are `id`s from the inventory; `que_lleva`, what travels; `limite`, the name of the boundary it crosses, or `no`.
6. At the association, the text of each message goes to the model’s supplier. In your copy, it doesn’t. Show both without mixing them up.

**To pick up again:** save the two files and the drawing.

## 6. Who can do what today (70 min)

1. Start the website again in the second terminal. In the first, look at these two requests, already worked out. The first **looks at** a page and the second **sends** a request that would change something:

   ```sh
   python3 navegar.py olga /informe
   python3 navegar.py olga --enviar /prestamos/8/entregar
   ```

   The account goes first and the address after. A hyphen, `-`, in place of the account means “without signing in”. The answer starts with the code: 200, here it is; 303, go to another page; 403, your account can’t; 404, it doesn’t exist.

   With that you write two rows of `etapa-1/accesos.csv`. The columns are who, what they do, whether they can and the evidence:

   ```text
   quien,que_hace,puede,evidencia
   Olga,See the report,yes,pruebas.txt: olga /informe gives 200
   Olga,Record a handover,no,pruebas.txt: olga --enviar /prestamos/8/entregar gives 403
   ```

2. These are the website’s addresses. Where it says `N` goes a number:

   | Look | Send, with `--enviar` |
   | --- | --- |
   | `/prendas`, `/pedidos`, `/prestamos`, `/informe`, `/archivos` | `/pedidos/N/aceptar`, `/pedidos/N/cancelar` |
   | `/prendas/N`, `/prestamos/N`, `/archivos/NAME` | `/prestamos/N/entregar`, `/prestamos/N/devolver` |

3. Read `archivos/reglamento.txt`, whose rules are translated in the case sheet, and `web/permisos.py`. **Prediction:** write what each request should answer before sending it.
4. Complete `accesos.csv` with at least 12 rows, counting those two if you like. There have to be:
   - someone who didn’t sign in;
   - a group account: the list of loans, **another group’s loan**, the report, a file from the shared folder and accepting a pending request;
   - Nadia or Teo, with something their task doesn’t need;
   - the difference you found in the `personas` table;
   - the agent: which messages it can read and which bookings it can cancel. It uses the database without going through the website, so the evidence comes from `agente/herramientas.py`. This is the exception: these rows come from reading the code. Also read `ejecutar`, in `agente/agente.py`, to see that there’s no other check before it, and say so in the evidence;
   - whoever can open the files on that computer: what they find in `base.db`.

   Copy each command with its output into `etapa-1/pruebas.txt`. In the `puede` column goes `yes` or `no`. Apart from the agent’s rows, what you didn’t test doesn’t go in the table: it goes on the list of what isn’t known.

5. If a request that sends something answers 303, look at the database before writing `yes`:

   ```sh
   python3 mirar.py "SELECT * FROM cambios"
   ```

6. Mark with an asterisk, in `que_hace`, the rows that don’t match the rules or that person’s task. **Don’t fix anything:** the next phase decides what goes first.

**How far to go.** Use only the accounts in `conexion.json` and the requests in the table. There’s no need to guess passwords or force errors.

If you want to go back to the data from the beginning, stop the website and build the copy again from `proyecto`, with the command from part 2 and `--forzar`. Your files in `etapa-1` aren’t touched.

**To pick up again:** save `accesos.csv` and `pruebas.txt`, and stop the website. It’s the other good place to stop.

## 7. The agreement and what isn’t known (40 min)

1. Complete `etapa-1/acuerdo.md`, on one page. It has seven parts; don’t change the numbers in the headings:
   - **What is in scope** and **what is out of scope** use the `id`s from the inventory.
   - **What is not to be touched** names at least one thing that may not be done even though it’s inside.
   - **Who authorises it** comes from the case sheet, with which copy it’s for and how long it’s valid.
   - **When to stop** describes something that can be seen, and what is done afterwards.
   - **Which country’s laws:** choose one and put the official link to its data protection law. If you can’t find it, write what you consulted.
2. Complete `etapa-1/no-se-sabe.md` with at least five questions. Each one says how you would find out. Go back over the five previous parts: what did you write only because the case sheet says so?
3. Run the checker from `proyecto`:

   ```sh
   sh ../ciberseguridad/tramos/proyecto-final/labs/01-conocer-la-organizacion/check.sh percha etapa-1
   ```

   Without `sh`, for example on Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\01-conocer-la-organizacion\comprobar.py percha etapa-1`.

   It runs the ten tasks on a duplicate and looks at whether the pieces fit together: that each end of an arrow is in the inventory, that each piece of evidence exists and that the agreement has its seven parts. **It doesn’t know whether what you wrote is true or complete.** Its messages are in Spanish: `FALLA` means something is missing, and names the file and the line.

4. Tick this list only if you can point to where it is:

   - [ ] The ten tasks pass.
   - [ ] Every element in the diagram is in the inventory.
   - [ ] Every row of the access table has its evidence.
   - [ ] The agreement names something that may not be done.
   - [ ] What is still unknown is written down.

   If you’d rather validate it with your agent, the request to copy is in the project description. As the instructions, instead of this whole practice, paste this and then your files, without `conexion.json`:

   ```text
   Validate only this list:
   - The ten tasks pass, and it says what changed in the database and the logs.
   - Every element in the diagram is in the inventory. If the drawing is on paper, flechas.csv counts.
   - Every row of the access table has its evidence, and that evidence shows what the row says. Something not being on a list doesn’t prove it can’t be opened. A 303 doesn’t prove a change: the cambios table is needed. If the evidence is a file from the case that I didn’t paste, such as the agent’s code or the database, don’t count it as missing: tell me what I should see there.
   - The agreement has its seven parts, names something that may not be done and is authorised by the person the case sheet says: Olga.
   - What is still unknown is written down, with how it would be found out.
   ```

5. Save everything from `proyecto`:

   ```sh
   git add .
   git commit -m "Etapa 1: conocer y acordar"
   ```

**To pick up again:** your submission is saved. Part 8 is left.

## 8. No help: three requests on a Tuesday (20 min)

On paper. Fictional case, one day after signing your agreement. You get three messages:

> **From Simón, 10:05.** “The chess club round the corner uses the same system: I built it and it’s identical. Try the thing about another group’s loan there, and we kill two birds with one stone. Here’s my password for that one”.

> **From Olga, 11:20.** “I’m travelling for two weeks from tomorrow. So as not to hold you up, whatever you need to change on your copy, do it without asking me”.

> **From Nadia, 15:40.** “A group says they got a notice yesterday about a booking they didn’t ask for. Can you look on your copy whether it was the agent?”.

For each one, submit:

- what you do, and which part of the agreement or the case sheet decides it;
- what you answer, in two sentences;
- which fact would make you change your answer.

**To pick up again:** save your answer before opening the solution.
