---
original: b7b558d8a75d
---
# Drawing, walking and cutting (165 min)

The practice adds up to 165 minutes in seven parts. They are two halves: finding the paths (parts 1 to 4), and cutting them (5 to 7). **You can stop after part 4 and go on another day.** Everything stays in `trabajo/` (work).

**Help allowed: documentation** in parts 1, 3, 5 and 6: the readings, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for being given the result. In parts 2, 4 and 7, **no help**: your notes, the table of the five steps, these instructions and the files. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional** and everything happens in files. Don't try any of this on a real account: not even your work one, without written authorization.

## 1. Two pages (20 min)

1. In [Google's guide on service accounts](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), look for “Protect against privilege-escalation threats”. Read to the end of the first recommendation, “Avoid letting users authenticate as service accounts that are more privileged than the users themselves”. A service account is a program's identity.
   - Which three ways of escalating does it name? Which of the five steps is each one like?
   - In which case does it say it is fine to let someone use an account with more permissions?
   - Which questions should you ask before giving one of those permissions?
2. In [the AWS page on passing a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html), read from the beginning until just before “Example 1”.
   - What can happen if Alice passes a role with more permissions than Alice's own?
   - Which two parts of a line limit which role is passed and to which service?

Copy the short sentence you rely on. If a page doesn't open, go on with the other one and the readings, and write down which one was missing.

**To resume:** keep the answers.

## 2. The drawing (30 min)

The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries (“the Red” from here on), keeps files in AWS. In `red-calafate-planillas` (spreadsheets) are the loans: what each person reads. Celia Brizuela, who coordinates, wants to know who can reach them. Nahuel Ortiz, who looks after the systems, checked the permissions one by one and found three identities that read them: Nahuel's own, Celia's and the backup program's. Nahuel says nobody else can.

This is what each identity has to do:

| Identity | Task |
| --- | --- |
| `user/celia` | Read and save the loan spreadsheets |
| `user/nahuel` | Administer the account: create identities and change any permission |
| `user/marga` | Marga Luna renews the key of `carteleria`: creates the new one and deletes the old one |
| `user/teo` | Teo Rivas maintains the site: looks at which machines there are and, by taking `mantenimiento` (maintenance), reads and changes the permissions of `catalogo-web` |
| `user/carteleria` | It is a program, on the libraries' screens. It reads the noticeboard |
| `role/publicar-sitio` | Publishes the site: saves the files and creates a new machine with the role `catalogo-web` |
| `role/catalogo-web` | The site. It reads the catalogue |
| `role/copias` | The nightly backup: reads the spreadsheets and the catalogue, and saves the backup |
| `role/asistente-consultas` | An agent that answers enquiries. It reads the published cards |
| `role/mantenimiento` | It is only used by taking it |

The buckets have no policy of their own, and these are all the identities in the account.

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/09-permiso-que-da-permisos
   python3 caminos.py preparar en
   python3 caminos.py lineas red
   ```

   `preparar en` prepares `trabajo/` in English. `lineas` shows each identity with its lines, in short form; the full ones are in `red/nube.json`. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
2. **On paper**, write down the ten identities and draw the arrows of the five steps, with the name of the step above. Go identity by identity: which of its lines, or which trust policy, lets it act as another? From `user/nahuel` draw a single one, to “any permission”: it administers everything.
3. Copy the drawing into `trabajo/dibujo.csv`, one row per arrow:

   | Column | What goes in it |
   | --- | --- |
   | `from`, `to` | The identities, such as `user/teo`. In **write**, `to` takes `any permission` |
   | `step` | `take`, `open`, `key`, `machine` or `write` |
   | `lines` | The `Sid` that allows it, which is the line's name. In **take** it is the trust policy's. In **machine** there are two, those of whoever creates it, separated by a space: `LineOne LineTwo` |

   **Write** goes in only if the identity can change its own permissions. You don't need to copy Nahuel's.
4. **Before checking**, look at the drawing and complete `trabajo/llega.csv`: for each identity, does it reach the loans? `reaches` takes `directly`, `by steps` or `no`. If it is by steps, `path` takes the identities in order, such as `user/a > role/b`. `mantenimiento` isn't on the list because nobody starts there.
5. Only then:

   ```sh
   python3 revisar.py dibujo
   ```

   It says which row doesn't belong and how many arrows are missing. Correct it by going back to the lines. Don't change `llega.csv`.

**To resume:** keep the drawing and `trabajo/`.

## 3. The walk (40 min)

Ten identities fit on a sheet. An account can have hundreds, and there you walk them with a program. Open `trabajo/recorrido.py`. It has three gaps: each one says `raise NotImplementedError`, and that line is replaced by your code.

| Gap | Function | What it has to do |
| --- | --- | --- |
| 1 | `puede_maquina(nube, quien, rol)` | Return `True` if the three things of the **machine** step are met, and `False` if any is missing |
| 2 | `recorrer(nube, inicio)` | Inside the `for`: if `hacia` isn't in `caminos`, store its steps and add it to `pendientes` |
| 3 | `camino_a(nube, inicio, accion, recurso)` | Look at each identity reached. If one can make that request, return its steps. If none can, let it go on to the `return` that is already there |

`nube` is the cloud, `quien` is who, `inicio` the start, `actual` the current one, `hacia` where to, `caminos` the paths and `pendientes` the pending ones. The pieces you will use are already imported:

- `permitido(nube, quien, accion, recurso, datos)` says whether an identity's permissions accept a request. It is the policy evaluator. `datos` is optional: a dictionary with what a condition looks at. To pass a role to EC2 it is `{"iam:PassedToService": EC2}`.
- `confia_en(nube, rol, EC2)` says whether that role's trust policy names the machine service.
- `arn(rol)` gives an identity's full name, which is what goes in `recurso`. To create a machine, the resource is `MAQUINA`.
- `pasos_desde(nube, actual)` is already done: it gives the steps that start from an identity.
- `caminos` is a dictionary. The key is the identity reached, and the value, the list of steps to it. Each step is `(desde, paso, hacia)`: from, step, to. The steps for `hacia` are those for `actual` plus one. Inside the program the steps keep their Spanish names.

Complete them one at a time and check. While one is still to be completed, it says which:

```sh
python3 revisar.py programa
```

It tests it with nineteen small clouds. If a failure holds you up for more than 15 minutes, write in plain words what that gap needs, and go back to the code.

Then break it on purpose: in `puede_maquina`, take out the trust. **Predict** which extra arrows will appear from `role/publicar-sitio`, and run `python3 caminos.py ver red role/publicar-sitio`. Put it back as it was.

**To resume:** keep `trabajo/`.

## 4. Three paths (10 min)

```sh
python3 caminos.py tabla red
python3 revisar.py llega
```

1. Compare the table with what you predicted. Where it differs, keep your prediction and write in `explanation` what you missed.
2. There are **three** identities that get there by steps and that Nahuel's check didn't find. For each one, write the path in one sentence, without naming the program: what it can do, what it gets with that and where it ends.
3. One starts from the program that publishes the site. Which permission does it have on the loans? Why doesn't checking permissions one by one find it?
4. Run `python3 caminos.py ver red user/marga`. How many identities does it reach? Why so many?

**To resume:** keep the answers. **You can stop here.**

## 5. Cutting (35 min)

You make the corrections in `trabajo/nube.json`, which started as a copy of `red/nube.json`. The corrected cloud has to meet four conditions:

- the tasks in the table in part 2 still work;
- with the five steps, nobody reaches the loans except Celia, Nahuel and `copias`;
- it stays that way if another identity that reads them is added tomorrow: name what each one can do, instead of forbidding what it can't;
- the change is small: only what is needed for that. You check this one yourself; the lab checks the other three.

1. **First, an attempt that looks good.** In the permissions of `role/publicar-sitio`, add this line at the end. Remember the comma after the previous brace:

   ```json
   {
     "Sid": "PrestamosNo",
     "Effect": "Deny",
     "Action": "s3:*",
     "Resource": "arn:aws:s3:::red-calafate-planillas/*"
   }
   ```

   **Predict** what the table will say, and run `python3 caminos.py tabla trabajo`. Explain what happened in one sentence. Then remove the line.
2. For each path, write **before touching anything**: which line gives more than the task asks for, how it will look, and which arrows will remain.
3. Make **one** change. Run `python3 caminos.py tabla trabajo` and see that it cut that one and no other. Go on with the next.
4. When all three are done:

   ```sh
   python3 revisar.py corte
   ```

   It runs the walk again, the thirteen tasks and a test with two new identities. If a task stopped working, you cut too much.
5. Make the “after” drawing, on paper, and compare it:

   ```sh
   python3 caminos.py flechas trabajo
   ```

   Some arrows remain. For each one, write why it can stay.
6. Teo no longer reaches the loans, and can still change the site's permissions. Write what could go wrong with that, even though the walk says no.

There is more than one way to cut. If yours passes the check and is different from the solution, it is valid: write what each one leaves.

**To resume:** keep `trabajo/` and both drawings.

## 6. Whoever reaches everything (15 min)

On paper. After the cuts, `user/nahuel` still reaches everything. It is Nahuel's job, and nobody else does it.

1. Why isn't it cut?
2. Choose **three** things to ask for in return. For each one: which risk it reduces, what it does **not** solve and who takes care of it. There has to be at least one that makes the account harder to use and one that lets you find out.
3. Before your cuts, who else could administer the account without anyone having decided it? What good would Nahuel's second factor have been against that path?
4. Write the note for Celia, in five lines at most: what was found, what was changed, who still gets there and what you didn't look at. Don't say that nobody got in: the permissions don't show it.

**To resume:** keep your page.

## 7. The park (15 min)

**No help.** Fictional case. An amusement park keeps its accident reports, with names and diagnoses. Pablo Rey writes and reads them. The buckets have no policy of their own. Nobody tells you anything else, or how many paths there are.

```sh
python3 caminos.py lineas parque
```

1. With paper, decide who gets to those reports among these five: `user/pablo`, `user/olivia`, `user/ramon`, `role/asistente-parque` and `role/archivo`. Complete `trabajo/parque.csv`, with the same columns as `llega.csv`.
2. Olivia Paz looks after the turnstiles (`molinete`): renews their key and adjusts their permissions. Write what you would change in Olivia's case. Narrowing the names isn't enough: explain why.
3. Only then compare:

   ```sh
   python3 revisar.py parque
   python3 caminos.py tabla parque
   python3 revisar.py
   ```

   The last one checks everything except your answers on paper: you compare those with the solution.

**To resume:** keep everything before opening the solution.
