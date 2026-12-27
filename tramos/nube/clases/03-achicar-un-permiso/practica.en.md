---
original: 6396f9423587
---
# Two permissions, two tables

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it over two days, the best place to break is the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab's README and the linked pages. In part 7, **no help**. It's free, and you don't need a cloud account. The internet is used to download the lab and for part 2.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

Fictional case. The **Red de Bibliotecas Populares Calafate**, a network of community libraries, has its files in the cloud. Celia Brizuela coordinates it and Nahuel Ortiz looks after the systems. Two programs access the storage by themselves, each with its own identity: «copias» (backups), which saves the backups, and «asistente-consultas» (enquiries assistant), an agent that uses an AI model to answer questions from the public. Everything is in invented files, on your computer. No program connects to anyone.

## 1. Look at what's there (20 min)

You need Python 3.9 or later. The programs, their output and the file names are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/nube/labs/03-achicar-un-permiso/inicial` to a place of your own and call it `permisos`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `permisos`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `copias-anterior.json` and `asistente-anterior.json` | Today's two policies (*anterior* means previous). Not to be changed |
| `registro.json` | Thirty days of requests from «copias» |
| `copias-por-conteo.json` | A proposal built only from the log. You test it in part 5 |
| `tabla-copias.json` and `copias.json` | Your table, with two example rows, and your policy, empty |
| `tabla-asistente.json` and `asistente.json` | The same for the agent, empty |
| `evaluador.py`, `tabla.py` and `resumen.py` | The programs. Not to be changed |

`evaluador.py` decides whether a policy allows a request. It reads part of the AWS format: `Effect`, `Action`, `Resource` with `*` and `?`, and three conditions (`StringEquals`, `StringLike` and `StringNotEquals`). To anything else it answers «no lo puedo evaluar» (I can't evaluate this), which is neither yes nor no. It is for studying: it doesn't replace the provider's.

The storage has two buckets:

| Bucket | What's in it |
| --- | --- |
| `red-calafate-interno` | `copias/`, the backups of the database. `copias-documentos/`, the scanned identity documents of people who join. `prestamos/`, what each person borrowed |
| `red-calafate-catalogo` | `publicado/`, what is shown on the website. `publicado-pruebas/`, records that haven't been checked |

5. Open `copias-anterior.json` with a text editor. Say in your own words what it allows.
6. Open `tabla-copias.json`. Each row is a request: `pedido` is what it is; `accion`, the action; `recurso`, the resource; `espero`, what you expect, `permitido` (allowed) or `rechazado` (rejected); and `porque`, why. The row for the list, which you're going to write, also has `datos` (data).
7. Predict what each row gives with today's policy. Then run `tabla.py`, which takes a policy and a table:

   ```sh
   python3 tabla.py copias-anterior.json tabla-copias.json
   ```

   Each line starts with `bien` (fine) or `FALLA` (fail), and ends with the rule that decided. «No hay permiso» (there is no permission) means that no rule allows it. «Está prohibido» (it is forbidden), that a `Deny` rule reaches it. In the table, both count as `rechazado`.

**To pick up later:** the `permisos` folder and your reading of the policy.

## 2. Two short readings (15 min)

They are in English.

**[Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html).** Read “Apply least-privilege permissions”.

1. Which three things does a policy of this kind define? Look for the sentence with *actions*, *resources* and *conditions*.
2. Does it say it's wrong to start with broad permissions? What does it ask for afterwards?

**[Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html).** Read “Using wildcards in resource ARNs”.

3. What does the asterisk do when it meets a slash?
4. The list of the ones that **don't** match includes `1-test/object.jpg`. What is it missing?

**If one doesn't open**, go on with the readings of the class, which explain the same thing, and write down which one was missing.

**To pick up later:** your four answers.

## 3. The table, before the policy (30 min)

This is the task sheet for «copias». It describes its **whole** task:

> - **C1.** Every night it saves the backup of the database: a new file in `red-calafate-interno`, called `copias/base-YYYY-MM-DD.dump`, with that night's date.
> - **C2.** Right afterwards it asks for the list of what starts with `copias/`, to confirm it was saved. It always uses that prefix.
> - **C3.** If the database is damaged, the same program downloads the backup Nahuel chooses, from any date there is, and restores it. It uses the identity of «copias». The last time was in August.
> - **C4.** It doesn't delete. After 90 days, a rule of the storage itself deletes the old backups, without using the permission of «copias».
> - **C5.** It does nothing else in the storage. To read the database it uses another permission, which isn't in this practice.
>
> **Changes.** On 12 November 2026, version 1.4 deleted the previous night's backup by mistake. On the 13th, 1.5 was installed, which doesn't delete.

1. Look at what «copias» used in November. `resumen.py` counts the requests in the log:

   ```sh
   python3 resumen.py registro.json
   ```

2. Compare the summary with the task sheet. There are **two differences**, one in each direction. For each one write what you decide, **which line of the task sheet decides it** and what you would have decided by looking only at the count.
3. Complete `tabla-copias.json`. Copy a row, paste it and change its values. Rows are separated by commas, with no comma after the last one. You need:
   - one `permitido` row for each thing the task sheet asks it to do;
   - `rechazado` rows that cover this: another action on a backup; reading or saving in another folder and in another bucket; the neighbour that starts the same way; and the list asked for with no prefix or with another one.

   In `espero` put `permitido` or `rechazado`. In `porque` put the line of the task sheet. A request names **one** file: there are no wildcards here.

   The request for the list goes on the bucket and carries the prefix in `datos`. This row is already complete:

   ```json
   {
     "pedido": "listar las copias",
     "accion": "s3:ListBucket",
     "recurso": "arn:aws:s3:::red-calafate-interno",
     "datos": { "s3:prefix": "copias/" },
     "espero": "permitido",
     "porque": "C2"
   }
   ```

   To ask for the list **with no** prefix, remove the `datos` line.
4. There is something this table can't separate: saving a new backup and saving on top of one that already exists are the same action. Write it down as something that stays open.

**Don't write the policy yet.** If you write it first, the table will describe what you did and not what is needed.

**To pick up later:** the table and your two decisions.

## 4. The new policy (30 min)

1. Write `copias.json`. The rules go inside `Statement`, between the brackets, separated by commas. Requirements:
   - in each `Allow`, the actions go by name, with no wildcards;
   - the resources carry the right prefix;
   - the list is cut down with a condition.

   A rule can have several actions: `"Action": ["s3:…", "s3:…"]`. If a condition is for only one action, that action goes in its own rule. The rules don't carry `Principal`, the field that says whose permission it is: the policy is already attached to the identity.
2. Before running it, write which rule is going to decide each row of your table.
3. Run your table with your policy:

   ```sh
   python3 tabla.py copias.json tabla-copias.json
   ```

   If a row fails, first decide **which one is wrong, the row or the policy**, with the task sheet in front of you. Don't change the row just to make it come out fine.
4. **The checker.** It tests your policy with requests that aren't in your table, and your table with badly made policies. From your `permisos` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/nube/labs/03-achicar-un-permiso/check.sh . copias
   ```

   The dot is the folder you are in. Without `sh`, for example on Windows: `py PATH\tramos\nube\labs\03-achicar-un-permiso\comprobar.py . copias`. The lines that start with «se da cuenta de» (it notices) are about your table. If one fails, write down which row is missing and add it.

   If it doesn't work, the lab's README has “If something fails”. If you still can't do it, open the solution to this part, copy the policy and explain each line in your own words. What follows needs it working.

**To pick up later:** `copias.json`, your table and the output. **This is the best place to break.**

## 5. Break it on purpose (30 min)

1. Someone built `copias-por-conteo.json` only from what is in the log. Predict which rows of your table are going to fail. Then run:

   ```sh
   python3 tabla.py copias-por-conteo.json tabla-copias.json
   ```

   Would any of the failures be noticed that same night? And on the day the database is damaged?
2. Now open your policy. Work on a copy, `abierta.json` (open), and make **just one change** at a time:

   ```sh
   cp copias.json abierta.json
   ```

   `cp` copies the first file with the name of the second. On Windows it is `copy`. Before each change, write down which rows are going to fail. Then run `tabla.py`, and copy `copias.json` again for the next one:

   ```sh
   python3 tabla.py abierta.json tabla-copias.json
   ```

   | Change | Where |
   | --- | --- |
   | **a.** The action becomes `"s3:*"` | In the rule that allows saving and downloading |
   | **b.** The resource becomes `"arn:aws:s3:::*"` | In the same rule |
   | **c.** The resource ends in `copias*`, without the slash | In the same rule |
   | **d.** `Condition` is removed, with the comma left before it | In the rule for the list |

   If saving and downloading ended up in two rules, make the change in both.
3. Run your table with `copias-anterior.json`, the usual wildcard, as in part 1. How many rows fail? Which side are they all on?
4. Is there a row that is the only one to notice an opening? Write what would happen if someone deletes it because “it's similar to another one”.
5. Write what it shows that your table fails with each opening, and what it does **not** show.

**To pick up later:** the list of openings, with what you predicted and what you got.

## 6. The agent that answers enquiries (25 min)

Now with less help. The task sheet for «asistente-consultas»:

> - **A1.** To answer, it reads the files in `publicado/`, in `red-calafate-catalogo`. Today they are `libros.json` and `horarios.json`. When a library starts a workshop, another one will be added.
> - **A2.** The program gives it the name of each file. It doesn't ask for lists.
> - **A3.** It does nothing else in the storage: it doesn't write, doesn't delete and doesn't read any other folder. The loans say what each person reads, and they aren't for answering enquiries.

Its policy today is `asistente-anterior.json`. Whoever put it there said: “It's read-only, so it can't do any harm”.

1. Answer that sentence in two lines, with a specific file.
2. Write `tabla-asistente.json`, first, and `asistente.json`, afterwards. The table needs both sides. Think about which row notices each of the openings from part 5 that apply here.
3. Write down whether this policy has a condition, and why.
4. Run the table with the old policy and with the new one. Then, the full checker:

   ```sh
   sh PATH/tramos/nube/labs/03-achicar-un-permiso/check.sh .
   ```

   It has to end in «Todo bien.» (all fine). It doesn't review your explanations or your predictions. It doesn't test every possible request either: like your table, it speaks for the ones it has.

**To pick up later:** the four files and the output.

## 7. The radio station (25 min)

On paper and with **no help**. Fictional case.

A community radio station has the bucket `radio-audios`. The program «archivo-diario» (daily archive) can do anything there. Its task sheet describes the whole task:

> - **R1.** Every night it saves the day's show in `programas/`, with the date as its name.
> - **R2.** In the first week of January it downloads the shows of the year that ended, puts together a summary and saves it in `resumenes/`.
> - **R3.** It doesn't ask for lists, because it builds the names from the date. It doesn't delete.
> - **R4.** Until March it sent out a newsletter, and for that it read `socios/correos.csv`, the members' email addresses. The newsletter no longer goes out. The version running today still reads that file when it starts, and doesn't use what it reads. If it can't read it, it notes that down and carries on.

The October log has 62 requests: 31 times it saved in `programas/`, and 31 times it read `socios/correos.csv`.

Someone proposes: “Let's keep the two things it does every night. It hasn't touched the rest in a month, so it won't miss it”.

Decide and hand in, in no more than one page:

- what is right and what is wrong in the proposal, with the line of the task sheet that shows it;
- the table, with at least three allowed rows and four rejected ones;
- the policy, in JSON or with each rule written in words: action, resource and condition if needed;
- an opening someone could make in a hurry, and which row notices it;
- how you would check before January that the change doesn't break anything, and what remains unproven.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the two readings in part 2 are by Amazon Web Services, linked only. The policy format is the AWS one, explained in our own words. The lab, the logs and the cases are our own and invented.
