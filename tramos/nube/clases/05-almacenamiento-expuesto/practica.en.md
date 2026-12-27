---
original: 6b8bc149d7ab
---
# Eight buckets and a link (165 min)

The practice adds up to 165 minutes in six parts. They are two halves: the buckets (parts 1 to 4) and the signed URL (5 and 6). **You can stop after part 4 and go on another day.** Everything stays in `trabajo/` (work).

**Help allowed: documentation** in parts 1, 3, 4 and 5: the readings, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for being given the result. In parts 2 and 6, **no help**: your notes, these instructions and the files. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional.** The buckets are files on your computer: nothing connects to a provider. Don't look for those names, or for anybody's open buckets, on the internet.

## 1. Three pages (25 min)

1. On [the AWS page about blocking public access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), read “The meaning of "public"”, up to the end of “Bucket policies”.
   - Which two groups make an access list public?
   - For AWS, a policy with `"*"` stops being public if it is limited to a fixed value of one of the items in a list. Is the organization of whoever is asking, `aws:PrincipalOrgID`, there? And the file's tag, `s3:ExistingObjectTag`?
2. On [Google's page about public access prevention](https://docs.cloud.google.com/storage/docs/public-access-prevention), read “Behavior when enforced” and “Behavior if disabled”.
   - When the block is turned on, what happens to the open permissions that were already written?
   - And when it is turned off?
   - Further down, in “Considerations”, look for the sentence that starts with “Signed URLs”. Does the block stop them?
3. On [Google's page about signed URLs](https://docs.cloud.google.com/storage/docs/access-control/signed-urls), read “Overview” and the first paragraph of “When should you use a signed URL?”.
   - Who can use it? Until when?

Copy the short sentence you rely on. If a page doesn't open, go on with the others and the readings, and write down which one was missing.

**To resume:** keep the answers.

## 2. Eight buckets, with no account (30 min)

The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries (“the Red” from here on), keeps files in the cloud. Celia Brizuela coordinates and Nahuel Ortiz looks after the systems. In this class the Red has **two accounts** with the provider, in the same organization, `o-ejemplo2027`:

- **interna** (internal), with the general block **on**;
- **pagina** (page), with the general block **off**, because the catalogue page is there. Over time, other things were kept in it.

If you did class 2, they used only one there: it is the one called interna here.

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/05-almacenamiento-expuesto
   python3 evaluar.py preparar en
   ```

   `preparar` (prepare) creates `trabajo/`, with the programs and the tables to complete. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
2. Open the eight files in the `red/` folder with a text editor. Each one is a bucket and talks about **one** file kept there:

   | Part | What it says |
   | --- | --- |
   | `cuenta` (account) | Which of the two accounts it is in |
   | `archivo` (file) | The file being asked for |
   | `etiquetas` (tags) | The tags of that file. `{}` is none |
   | `politica` (policy) | The bucket policy |
   | `lista` (list) | The file's access list. `Grants` are the permissions. The first one is always the one for the account itself |

   The names are in Spanish, and so are the `Sid` labels:

   | Name | Meaning |
   | --- | --- |
   | `pagina`, `fotos`, `actas`, `talleres` | page, photos, minutes, workshops |
   | `socios`, `boletin`, `planillas`, `copias` | members, newsletter, spreadsheets, backups |
   | `inscripciones`, `altas`, `prestamos`, `turnos` | sign-ups, new members, loans, shifts |
   | `estado`: `publicado`, `borrador` | status: published, draft |
   | `LaPagina`, `SalvoBorradores` | the page, except drafts |
   | `Coordinacion`, `AfueraNo`, `ParaLaRed` | coordination, not outside, for the Red |
   | `CeliaAdministra`, `NadieBorra`, `PruebaDeLectura`, `GuardarCopias` | Celia manages, nobody deletes, reading test, store backups |

3. **Play the part of someone outside**, who isn't from the Red. For each bucket, decide:

   - **`predicted`**: who that file reaches today. One of these four: **anyone** (with or without an account), **anyone with an account** (with the provider), **nobody outside** or **I can't evaluate this**.
   - **`rule`**: the one that decided, just one. The `Sid` of a line, **list**, **block** or, if nothing opens it, **none**.
   - **`without_block`**: who it would reach if the general block were off. You can write **same**.

   Write it in `trabajo/ocho.csv` (eight). Leave `explanation` empty. If a text has commas, it goes in double quotes.

   “I can't evaluate this” is for a policy with something the class didn't teach you to read. We read `Effect`, `Principal`, `Action`, `Resource` with `*`, and the conditions `StringEquals`, `StringLike` (equal, with wildcards) and `StringNotEquals`.
4. **Mark the two you are least sure about.** Decide by what is written, not by what you think the Red would want.

**To resume:** keep the table. Don't correct it yet.

## 3. Completing the function (30 min)

Open `trabajo/publico.py` (public). It answers the same question as you, and three parts are missing. Each one says `raise NotImplementedError`: replace that line with your code.

| Gap | Function | What it returns |
| --- | --- | --- |
| 1 | `nombra_a_cualquiera(sentencia)`, names anyone | `True` if that line's `Principal` includes the asterisk. It can be `"*"`, `{"AWS": "*"}` or `{"AWS": ["…", "*"]}` |
| 2 | `grupo_de_la_lista(deposito)`, group in the list | `CUALQUIERA` (anyone), `CON_CUENTA` (with an account) or `None`. If both groups are there, the more open one |
| 3 | The end of `decidir(deposito, bloqueo)`, decide | Two things: who it reaches and which rule decided it |

Already done, in `piezas.py` (pieces):

- `como_lista(valor)`, as a list: it always returns a list, even if you give it a single value;
- `permisos_de_lista(deposito)`, permissions in the list: it goes through the access list and gives, for each permission, the group and what it allows. `for grupo, permiso in permisos_de_lista(deposito)` takes them two at a time;
- the names of the groups, `GRUPO_TODOS` (everyone) and `GRUPO_CON_CUENTA` (with an account).

In gap 2, only `READ` and `FULL_CONTROL` let them read the file. `READ_ACP`, for example, lets them read the access list and not the file.

In gap 3, `prohibe` (forbids) and `abre` (opens) already hold the `Sid` of a line, or `None`. **Before writing it**, put the order of the questions on paper. A hint: if nothing opens it, the block isn't covering anything.

With all three complete, check:

```sh
python3 revisar.py publico
```

It tests it with 21 small cases. Each `FAIL` says what was expected. Correct them one at a time. If one holds you up for more than 15 minutes, go back to the first reading, “In what order to decide”.

**To resume:** keep `trabajo/`.

## 4. Predicted, obtained and the fix (30 min)

1. **Predict** how many of your eight rows will match, and run:

   ```sh
   python3 evaluar.py tabla ocho
   ```

   Where it differs, don't change what you had predicted: go back to the file, look for the rule and write in `explanation` what you hadn't looked at.
2. Now compare with what the Red **wants**:

   | Bucket | What it is for | Who has to read it |
   | --- | --- | --- |
   | `red-calafate-pagina` | The catalogue page | Anyone, if the file has the tag `estado` set to `publicado` |
   | `red-calafate-fotos` | Photos of the fair | Anyone, and only the ones that have `estado` set to `publicado` |
   | `red-calafate-actas` | Meeting minutes | Only `role/coordinacion` |
   | `red-calafate-talleres` | Who signed up, with phone numbers | Only `role/coordinacion` |
   | `red-calafate-socios` | New members | Only `role/coordinacion` |
   | `red-calafate-boletin` | Drafts of the newsletter | The people in the organization |
   | `red-calafate-planillas` | Loans and shifts | Only Celia |
   | `red-calafate-copias` | The nightly backup | Only the program `role/copias` |

   Which ones have a rule too many? Count also what is covered by the block today, and what reaches people in the Red who aren't in the table.
3. Fix them in `trabajo/depositos/` (buckets), which are your copies. Don't touch `red/`. Conditions:
   - change **rules**, in `politica` or in `lista`; not the account, the file or the tags;
   - it has to stay closed **even if someone turns the general block off**;
   - whoever is named in the policy today has to go on being able to read;
   - “only” means that no other person or program in the Red reads it either. Your function looks only at someone outside; `revisar.py arreglo` tests this too.
4. **Before testing**, write what will happen with a new photo that has no tag. Then:

   ```sh
   python3 evaluar.py mirar trabajo red-calafate-fotos --etiqueta estado=publicado
   python3 evaluar.py mirar trabajo red-calafate-fotos --sin-etiqueta
   python3 evaluar.py mirar trabajo red-calafate-planillas --sin-bloqueo
   python3 revisar.py arreglo
   ```

   `mirar` (look) runs your function on one bucket. `--etiqueta` sets a tag, `--sin-etiqueta` is with no tag and `--sin-bloqueo`, without the block. `revisar.py arreglo` (check the fix) tests both sides: what has to be closed and what has to go on working.
5. Write down what you changed in each one and why there. If you thought of turning on the block of the `pagina` account, write what would stop working.

**To resume:** keep `trabajo/`. **You can stop here.**

## 5. A signed URL (30 min)

A workshop teacher from another city needs to see the March shifts. She has no account with the provider. The file is in `red-calafate-planillas`, in the internal account. Nahuel makes her a signed URL that expires at 10:15.

1. **Predict first.** For each case, write in `trabajo/enlaces.csv` (links) whether it **gets in** or is **rejected** and, if it is rejected, the `rule`: **signature**, **expired** or **key**.

   | Case | What happens |
   | --- | --- |
   | 1 | The teacher opens it at 10:05 |
   | 2 | She forwards it to a friend, who opens it at 10:12 |
   | 3 | Someone changes `turnos/2027-03.csv` to `turnos/2027-02.csv` in the link, and opens it at 10:05 |
   | 4 | Someone changes the expiry date in the link to the next day's, and opens it at 10:30 |
   | 5 | The teacher opens the original link at 10:30 |
   | 6 | Nahuel retires the key `enlaces-marzo`, which he signed it with. The teacher opens it at 10:05 |
   | 7 | After that, someone opens at 10:05 another link to the same file, signed with the key `enlaces-abril`, which is still in force |

2. Complete the two gaps in `trabajo/enlaces.py`. They use `hmac`, a module that comes with Python:

   - **Gap 4, `firmar` (sign).** `hmac.new(key, message, "sha256").hexdigest()` returns the signature as text. It wants `key` and `message` in bytes: a string is converted with `.encode()`. The message is `texto_a_firmar(pedido)`, the text to sign.
   - **Gap 5, `revisar_enlace` (check a link).** The three questions from the third reading. To compare two signatures use `hmac.compare_digest(one, other)` and not `==`: the [Python documentation](https://docs.python.org/3/library/hmac.html) recommends it, because `==` can give clues by how long it takes.

   ```sh
   python3 revisar.py enlaces
   python3 evaluar.py tabla enlaces
   ```

   Explain each difference in `enlaces.csv`.
3. Make a real one and open it. You tell it the time:

   ```sh
   python3 evaluar.py armar tallerista red-calafate-planillas/turnos/2027-03.csv 2027-03-15T10:15:00Z
   python3 evaluar.py abrir tallerista 2027-03-15T10:05:00Z
   ```

   `armar` is make and `abrir`, open; `tallerista`, workshop teacher, is the name you give the link. It is kept in `trabajo/enlaces/tallerista.txt`. Which part says who it is for?
4. Copy that file with the name `alterado.txt` (altered), in the same folder, and change a single thing in it. Write what you expect and run `python3 evaluar.py abrir alterado 2027-03-15T10:05:00Z`.
5. Retire the key (`retirar`) and open the first one again, at the same time:

   ```sh
   python3 evaluar.py retirar enlaces-marzo
   python3 evaluar.py abrir tallerista 2027-03-15T10:05:00Z
   ```

   Write who else's access you cut if another twenty links had been signed with that key.
6. `abrir` shows that the general block is on, and the link gets in all the same. Your program doesn't even look at the block, so **this doesn't prove** what a provider does. Which of the sentences you copied in part 1 supports it?

**To resume:** keep `trabajo/`.

## 6. The theatre, and two proposals (20 min)

With **no help**. The table goes in `trabajo/teatro.csv`; the rest, on paper. Fictional cases.

**The theatre.** An independent theatre has a single account, with the general block **on**. Next week it wants to turn it off so that anyone can see its posters. Its four buckets are in the `teatro/` folder.

The names: `afiches`, posters; `elenco`, cast; `entradas`, tickets; `prensa`, press; `contrato-sala`, venue contract; `compradores`, buyers; `tipo`, type; `reservado`, reserved. The `Sid` labels: `AfichesParaTodos`, posters for everyone; `Produccion`, production; `VerEntradas`, see tickets; `ReservadoNo`, not what is reserved; `DesdeElDiario`, from the newspaper.

1. Complete `trabajo/teatro.csv`, with the same columns as before.
2. If they turn the block off, what has to be fixed first, and in which rule? Will the posters be visible? What still has to be found out?

**Two proposals.** Go back to `red-calafate-talleres` as it was at the beginning, open through its access list. Someone proposes two fixes: “let's encrypt the disk where it is kept” and “let's close the ports on the library's router”. For each one, write in two sentences what it protects from and why it isn't enough here.

Only then compare:

```sh
python3 evaluar.py tabla teatro
python3 revisar.py
```

The second command checks everything except your answers on paper and your explanations: you compare those with the solution.

**To resume:** save everything before opening the solution.
