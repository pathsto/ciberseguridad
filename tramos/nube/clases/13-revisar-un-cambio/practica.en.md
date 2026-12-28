---
original: 0149bb091afb
---
# Five plans, four rules and a notebook

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it over two days, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for getting the answer. In part 7, **no help**: only your notes. It is free, and you don't need OpenTofu or a cloud account. The internet is used to download the lab and for part 2.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**All the organizations are fictional**, and so is the provider “nube”. The plans have the shape OpenTofu documents, trimmed, and we wrote them by hand: they didn't come out of OpenTofu. No program connects to anything.

**The case.** The **Red de Bibliotecas Populares Calafate**, a network of community libraries, has had its cloud written in files since February. Celia Brizuela coordinates, and doesn't get into the cloud. Nahuel Ortiz looks after the systems. Today is 6 May 2027. On 3 May five plans were made, and none has been applied yet.

## 1. Look at what there is (10 min)

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** look at “If something fails” in the lab's README.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/nube/labs/13-revisar-un-cambio/inicial` to a place of your own and call it `cambios`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path of `cambios`. If the path has spaces, it goes in quotes.
4. Look at the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is | Part |
| --- | --- | --- |
| `planes/` | The five plans | 3 and 4 |
| `resumenes.json` | What whoever made each plan said about it. **Don't open it yet** | 3 |
| `excepciones.json` | The buckets that are public on purpose, with their reason | 3 and 4 |
| `respuestas.json` | For your answers | 3 and 6 |
| `reglas.py` | The rules, half done. You complete them | 4 |
| `revisar.py` | Runs your rules on a plan | 4 |
| `mis_pruebas.json` and `correr_pruebas.py` | Your test cases, and what runs them | 5 |
| `estado.json` and `real.json` | What the state recorded, and what the provider showed today | 6 |
| `comparar.py` | Compares them | 6 |

`leer.py` is used by the others. `reglas.en.py` is the same as `reglas.py`, with the comments in English: to use it, save it as `reglas.py`.

**The four types with a rule:** `nube_deposito` (bucket), `nube_base` (database), `nube_regla_entrada` (inbound rule) and `nube_politica` (policy). A policy has an `identidad` (identity), the `acciones` (actions) it is allowed and `sobre` (on) which paths. `leer` opens a file, `guardar` writes it, `borrar` deletes it and `listar` shows the names of the files, without their content. Whatever no policy allows is rejected. In a rule, `puerto_desde` and `puerto_hasta` are the first and last port, and `origen` is the source.

**To pick up again:** the `cambios` folder.

## 2. Three short readings (20 min)

They are from the OpenTofu documentation, in English. Copy the short sentence you rely on.

**[Command: plan](https://opentofu.org/docs/cli/commands/plan/).** Read the beginning, up to “Usage”.

1. Does the `plan` command, alone, make the changes?
2. Why does it recommend looking at the final plan again before applying?

**[JSON Output Format](https://opentofu.org/docs/internals/json-format/).** Read only “Change Representation”.

3. Why is a replacement written with two actions, and not with a word of its own?
4. What does `after_unknown` hold?

**[Sensitive Data in State](https://opentofu.org/docs/language/state/sensitive-data/).** It is short.

5. If the state is kept on your computer, what format is it in? How does it ask you to treat it?

**If one doesn't open**, go on with the class readings, which explain the same thing, and write down which one was missing.

**To pick up again:** your five answers.

## 3. Five plans, before their summary (40 min)

This is what was requested. The requests are accepted:

| Plan | The request |
| --- | --- |
| `1-carteles` | Celia: a place for the film season posters, to be seen from the website, without an account |
| `2-etiqueta` | Celia: that the backups bucket has the label `area`, with the value `prestamos`. An agent did it. “asistente”, which appears in that plan, is the program that answers the public's questions on the website |
| `3-nombre` | Celia: that the loans database is called `prestamos-calafate`, to recognize it on the bill |
| `4-fotos` | Celia: that “publicador” can remove the old photos from the catalogue. And Nahuel: close port 8080, which was opened for a test |
| `5-sucursal` | Celia: that the server can be administered from the new branch. The branch is going to reach the internet with an address that is reserved in the same change |

The decisions are the four in reading 2, **D1 to D4**. There is one more:

> **D5.** 28 April 2027, Celia: the loans database keeps 30 days of backups.

1. Open the five plans, one at a time. For each one, write on paper the address of what is created, what is changed and what is deleted. The `no-op` ones don't go in. **A replacement goes in twice**, in what is created and in what is deleted.
2. In each `update`, compare `before` with `after` field by field and write down what changed.
3. Decide with what the plan shows: `pasa` (it passes), `frena` (it stops) or `no se puede saber` (it can't be known). If it doesn't pass, which rule says so: `almacenamiento` (storage, D1), `puerto` (port, D2), `comodin` (wildcard, D3) or `borrado` (deletion, D4).
4. Copy everything into `respuestas.json`, in the `planes` part: `crea` is what is created, `cambia` what is changed and `borra` what is deleted. The addresses go in full, in quotes, like `"nube_base.prestamos"`. If there are none, the list stays empty. In a plan that passes, `regla` stays empty.
5. **Only now**, open `resumenes.json`. For each plan, write whether the summary is true, and what it leaves out.
6. **The checker.** From your `cambios` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/nube/labs/13-revisar-un-cambio/check.sh . planes
   ```

   The dot is the folder you are in. Without `sh`, for example on Windows: `py PATH\tramos\nube\labs\13-revisar-un-cambio\comprobar.py . planes`.
7. Answer on paper:
   - For each plan that doesn't pass, what has to change so that the request **and** the decision are both met?
   - With plan 2 applied, which new buckets would “asistente” reach?
   - The files for plan 5 say this. Is it enough for a person to decide on D2?

     ```text
     origen = "${nube_direccion.sucursal.ip}/32"
     ```

**To pick up again:** `respuestas.json` and your notes. **It is the best place to stop.**

## 4. The rules (35 min)

`reglas.py` has one function per decision. Each one receives **one change** and answers `PASA`, `FRENA` or `NO_SE_SABE`, which are names already defined.

1. Read `almacenamiento`, which is done, and say out loud what each `if` does.
2. Complete `puerto`, `comodin` and `borrado`, in the marked places. Replace the `return None`. Three hints:

   | You write | What it answers |
   | --- | --- |
   | `desde <= 22 <= hasta` | Whether 22 is between the two, edges included |
   | `"*" in texto` | Whether the text has a `*` anywhere |
   | `"delete" in lista` | Whether `delete` is in the list |

   A single port is written with `puerto_desde` and `puerto_hasta` equal. To look at each element of a list, `for uno in lista:`.
3. Complete `decidir`, which puts together the answers for the whole plan.
4. Write down what you expect from the five, and run:

   ```sh
   python3 revisar.py planes
   ```

   If it differs from your table, decide **which one is wrong**.
5. Run the checker with `reglas` instead of `planes`. It tests your functions with changes you haven't seen.

   If you can't get it, look at “If something fails” in the README. If you still can't, open the solution for this part, copy the function and explain each line in your own words.
6. One line of the output says «ninguna regla mira este tipo» (no rule looks at this type). What would you do about that?

**To pick up again:** `reglas.py` and the output.

## 5. Two similar plans per rule (25 min)

`mis_pruebas.json` is a list of short cases. Each one is an invented change, with what you expect:

| Field | What goes in it |
| --- | --- |
| `regla` | `almacenamiento`, `puerto`, `comodin` or `borrado` |
| `espero` | `frena`, `pasa` or `no se puede saber todavía`, in those words |
| `type` | The type of the resource, such as `nube_politica` |
| `actions` | The list of actions |
| `after` | The values that remain. In a deletion, `null` |
| `after_unknown` | Only if something isn't known. For example, `{ "origen": true }` |

The two for `almacenamiento` are already there: they differ in a single value.

1. Add two for each rule that is missing, one that stops and another that passes. **Make them as alike as possible.** Both have to be about something that rule looks at. The field names are the ones in the plans.
2. Add one for `puerto` that can't be known.
3. Run your cases:

   ```sh
   python3 correr_pruebas.py
   ```

4. **Break a rule on purpose.** Make `puerto` always answer `FRENA`, by putting `return FRENA` as the first line of the function. Predict which cases are going to fail, run it again and put it back as it was.
5. Run the checker with `pruebas`. It compares what you expect with the decisions.
6. In one sentence: what wouldn't you have seen if you only tested what has to stop?

**To pick up again:** `mis_pruebas.json` and what failed with the broken rule.

## 6. The notebook and what there is (25 min)

The state is kept in `calafate-estado`, a separate bucket, which isn't in these files. Besides what the policies say, Nahuel gets in there, because Nahuel administers the account.

1. Compare `estado.json` with `real.json`, by hand. The resources match by their `id`. **There is one difference.** `clave_inicial` (the initial password) being missing from `real.json` doesn't count: the provider doesn't show it.
2. Check it:

   ```sh
   python3 comparar.py estado.json real.json
   ```

3. The provider's log says:

   > 5 May, 21:30. `nahuel`, from the console: changes `copias_dias` from 7 to 30 in the database `base-41`.

   `copias_dias` is the days of backups. The files still say 7. Answer on paper:
   - Is it undone or written down? What tells you?
   - If nobody does anything, what is the next plan going to propose? Does any of your rules stop it?
   - The five plans are from 3 May. What do you do with the ones you were thinking of applying?
4. Look in `estado.json` for the database's initial password, which is invented.
   - Which identities can read it? Look at the policies in the state: the identity, the action and the bucket.
   - Is it in another of the files you were given?
   - If plan 2 had been applied, who else would read it?
   - What two things would you do with that password and with that file?
5. Complete the `estado` part of `respuestas.json`: `recurso` is the resource, `campo` the field, `leen_la_clave` a list of the identities that read the password, and `otro_archivo` the name of the other file.
6. Run the checker with `estado`. Then run it without a second word: it has to end in «Todo bien.» (all fine).

**To pick up again:** `respuestas.json` and your notes.

## 7. The planetarium (20 min)

On paper and **without help**. Fictional case.

A planetarium has its cloud in files, with the same decisions D1 to D4 and no exceptions. This is what is known:

> - **P1.** A plan from today brings three changes. `nube_base.funciones`, `actions: ["create", "delete"]`, `replace_paths: [["zona"]]`. `nube_deposito.afiches`, `["update"]`: only a label changes, it is still private, and its `after_unknown` is empty. `nube_regla_entrada.cupula`, `["update"]`: port 3389, the source goes from `0.0.0.0/0` to `198.51.100.20/32`.
> - **P2.** The request says: “Move the shows database to the new zone, without losing the bookings”.
> - **P3.** In the files and in yesterday's state, `cupula` has the source `198.51.100.20/32`. The log says the account `turno` changed it yesterday at 23:10 from the console. There is no request.
> - **P4.** The state of `funciones` has the database's initial password, which is still in use. Last week someone sent that file by email to three people.

Whoever made the plan writes: “The new database is created before the old one is deleted, so the bookings aren't lost. And there is nothing odd: the only network rule in the plan narrows the access”.

Hand in, in less than a page: which part of each sentence holds up and which doesn't, with the fact that shows it; the decision on the plan and which rule gives it; what you do today and in what order, with the reason; and what can't be known with these four facts.

**To pick up again:** save your answer before opening the solution.

> **Sources:** the three readings in part 2 are from [the OpenTofu documentation](https://opentofu.org/docs/), by The OpenTofu Authors, only linked. The lab, the plans and the cases are our own and invented.
