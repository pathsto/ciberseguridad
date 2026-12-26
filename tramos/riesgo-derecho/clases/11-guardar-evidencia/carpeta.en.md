---
original: 472654936c6d
---
# The folder and the custody sheet

This practice adds up to 105 minutes in four parts. You can stop at the end of any of them: “To pick up later” says what to save.

**Help allowed: documentation** in parts 1 and 2: the linked texts, the lab’s README, the help of the commands and a dictionary. In parts 3 and 4, **no help**: only your notes, the readings and what the instructions show. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

The whole case is fictional, and so are the files. Do not use files from your work or from anyone else. None of this is legal advice.

**If something fails, do not go on to the next step.** Write down the command and the message, and look at “If something fails” in the README. **If you cannot use a terminal**, do part 2 by reading the outputs at the end and write “read”, not “run”. The rest is done on paper.

## The case

**Fictional case.** 22 people work at a language school. An agent, `agente-consultas`, answers emails and leaves refunds proposed. Someone from Administration approves them on the platform, the system for enrolments and payments.

On Wednesday 9 December 2026 a student, Abril, asked for a refund for a class that was not given. They were owed 48. They were paid 480.

The director, Elvira, asked Darío, from Support, in writing, to collect what is needed to explain it. On Friday 11 there are five files. Their content is in Spanish; this is what they say:

| File | What it is |
| --- | --- |
| `agente.log` | What the agent recorded about refund D-207, in UTC: email received, spreadsheet read (`total_curso`, the price of the whole course, 480.00), refund proposed, email sent and, at 18:06:12, a notice to Administration: “Review amount: one class is 48.00” |
| `correo-1.eml` | Abril’s request: “Monday’s class was not given. Can you refund me what that class is worth?” |
| `correo-2.eml` | The agent’s reply: “I have proposed refund D-207. Someone from Administration has to approve it” |
| `captura.png` | A screenshot of the D-207 screen, already approved |
| `cuotas.csv` | The spreadsheet the agent read, with the price of each course |

## 1. Read the two sources (30 min)

Both are in English.

**[RFC 3227](https://www.rfc-editor.org/rfc/rfc3227).** Read the whole of section 2, and section 4. It is from 2002: the equipment examples are old and the principles hold.

1. Which two things does it ask you to write down about the time?
2. In §2.3, who should not get to see the information that is collected along the way?
3. In §4.1, which of the four items on the list are about hands and not about the file?
4. What does §4.2 advise about access?

**[NIST’s SP 800-86 guide](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf).** Read §3.1.2, on pages 3-3 to 3-5 by the printed number (27 to 29 of the file). *Message digest* is another name for a hash.

5. Which three steps does it propose for acquiring the data?
6. What do you work on: the original or the copy?
7. The last paragraph names a concern that is the one in reading 3. Which?

**If a page does not open**, go on to part 2: the readings are enough. Note which questions were left unanswered.

**To pick up later:** save your answers.

## 2. The copy, the hash and one letter (30 min)

Get the lab: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that page, **Code** and **Download ZIP**; the folder is then called `ciberseguridad-main`. Open a **terminal**, the window where commands are typed. On Windows, open PowerShell. Go into the folder and do not move from there:

```text
cd ciberseguridad/tramos/riesgo-derecho/labs/11-guardar-evidencia
```

The `entregado/` (“delivered”) folder has the five files. Do not change them.

**a. Make the copies.** `mkdir` creates a folder and `cp` copies; in PowerShell, `Copy-Item` copies. You end up with two: `original`, which is not touched, and `copia` (“copy”), to work on. Two empty sheets for part 3 are copied too.

On Linux and macOS:

```sh
mkdir trabajo
cp -Rp entregado trabajo/original
cp -Rp trabajo/original trabajo/copia
cp plantillas/*.csv trabajo/
```

On Windows:

```powershell
mkdir trabajo
Copy-Item entregado trabajo/original -Recurse
Copy-Item trabajo/original trabajo/copia -Recurse
Copy-Item plantillas/*.csv trabajo
```

`-R` and `-Recurse` include everything inside. `-p` keeps the date of each file. If `trabajo` already exists, rename it and start again.

**b. Compute the hashes of the original.** The `>` saves the output to a file, and `cat` shows it.

On Linux:

```sh
(cd trabajo/original && sha256sum *) > trabajo/hashes.txt
cat trabajo/hashes.txt
```

On macOS:

```sh
(cd trabajo/original && shasum -a 256 *) > trabajo/hashes.txt
cat trabajo/hashes.txt
```

On Windows:

```powershell
Get-FileHash trabajo/original/* -Algorithm SHA256 | Format-List Hash, Path
```

It writes the hashes in upper case. It is the same thing: `A` and `a` are the same digit.

**c. Compare the copy.** Write down what you expect. `-c` reads the list, computes each hash again and says whether it matches.

On Linux:

```sh
(cd trabajo/copia && sha256sum -c ../hashes.txt)
```

On macOS:

```sh
(cd trabajo/copia && shasum -a 256 -c ../hashes.txt)
```

On Windows they are compared one at a time: `-eq` answers `True` if they are equal. Repeat it with the other four names.

```powershell
(Get-FileHash trabajo/original/correo-1.eml).Hash -eq (Get-FileHash trabajo/copia/correo-1.eml).Hash
```

**d. Change one letter.** This command reads the original and writes the copy with “Bola” instead of “Hola” (“hello”). Before comparing, **predict**: what will it say about each of the five files?, how many of the hash’s 64 characters will stay in their place?

On Linux and macOS:

```sh
sed 's/Hola/Bola/' trabajo/original/correo-1.eml > trabajo/copia/correo-1.eml
```

On Windows:

```powershell
(Get-Content trabajo/original/correo-1.eml -Raw).Replace('Hola', 'Bola') | Set-Content trabajo/copia/correo-1.eml -NoNewline
```

Repeat the comparison from point c. Then look at the two hashes of `correo-1.eml`, the one in `original` and the one in `copia`. On Linux, `sha256sum trabajo/*/correo-1.eml`; on macOS, `shasum -a 256 trabajo/*/correo-1.eml`; on Windows, `Get-FileHash trabajo/*/correo-1.eml | Format-List Hash, Path`.

**e. Restore.** Copy again from the original and repeat the comparison. All five have to match.

On Linux and macOS:

```sh
cp -p trabajo/original/correo-1.eml trabajo/copia/correo-1.eml
```

On Windows:

```powershell
Copy-Item trabajo/original/correo-1.eml trabajo/copia/correo-1.eml
```

**f. Another name.** Predict whether the hash changes when the name does. Copy `trabajo/copia/correo-1.eml` as `trabajo/otro-nombre.eml` (“another name”) and compute that file’s hash.

If you have Python 3.9 or later, `bash check.sh carpetas` computes everything again; on Windows, `py comprobar.py carpetas`.

**To pick up later:** save the `trabajo/` folder, your predictions and what came out.

## 3. The custody sheet (30 min)

This is what each person said. Everything happened at the school’s building, where the time is UTC−3, unless it says otherwise.

> On Friday 11 December 2026, Darío exported `agente.log` from the agent’s panel. The panel works in UTC and showed 13:05. Ivana exported the two emails from the `consultas` mailbox, which belongs to the school, at 10:12. Nora took the screenshot on the platform, from their computer, at 10:20. Darío downloaded `cuotas.csv` from the shared folder, and the server recorded the download at 13:31 UTC.
>
> Ivana passed the two emails to Darío at 10:40. Nora passed the screenshot to Darío at 10:45. The files were left in a folder all three can open. At 10:50, Darío made the copy, computed the five hashes and saved the list in that same folder.
>
> At 11:30 Darío gave Elvira a USB stick with the five originals and the printed list of hashes, to keep under lock and key.
>
> On Monday 14, at 9:15, Elvira gave Bruno another USB stick, with a copy of the five files, so that they could write the explanation. Bruno gave it back on Tuesday 15 at 17:40.

Fill in the two sheets in `trabajo/` with a text editor or a spreadsheet program. They can also be done on paper.

- **`archivos.csv`** (files), one row per file: `archivo` (file), the full `sha256`, `quien_lo_junto` (who collected it), `de_donde` (from where), `fecha` (date), `hora` (time) and `huso` (time zone).
- **`pases.csv`** (handovers), one row each time something changes hands: `que_pasa_de_manos` (what changes hands), `fecha`, `hora`, `huso`, `de` (from), `a` (to) and `para_que` (what for).

Dates go as `2026-12-11`, times as `10:05` and the time zone as `UTC-3` or `UTC`. You can leave a time as the account gives it or convert it to another time zone, as long as the time zone is right. In a CSV file each value is separated by a comma: if a text has a comma, put it in quotation marks. A spreadsheet program may change dates by itself when saving: open the file afterwards and look.

Before checking, write down how many handovers you counted. Then run `bash check.sh`; on Windows, `py comprobar.py`. Without Python, compute each hash again and follow the chain with your finger: each thing someone hands over, they must have collected, copied or received before.

**To pick up later:** save the two sheets.

## 4. Two hard questions (15 min)

Answer with the times and names of the case. Four or five lines for each.

1. The event was on Wednesday 9 and the hashes are from Friday 11. If they match today, what has been shown and what has not? Name one concrete thing that would help to cover what is missing.
2. Darío administers the agent’s panel and the folder that has the files and the list of hashes. What use is the list there? What changes with the one Elvira has, and from what time?

**To pick up later:** save both answers. You will use them in the submission.

## Outputs to read

They come from running these commands on macOS 26.4 on 26 December 2026. Linux shows the same lines, except for the warning at the end, whose wording changes.

**Point b:**

```text
50fb839c72f4d8f1ba71aed28377620684f1ded23e595bc47b8a3b581e0e3db9  agente.log
160cb82085803ddb59968208d3ee7e27f3d6a7016c467b4968dfc22313a6f2c4  captura.png
d59f00c606d7d79a9e7abdc628afc70398466d8d29d797b871487813b16d2a05  correo-1.eml
a5e34554ed7d757e04c40993b1687393e357c0d331c668e4b543abd708e57660  correo-2.eml
f9281077978fe1c65867e6fbb6aa1db872a37f888438634e28e5ca55f93a86e1  cuotas.csv
```

The ones for points c, d, e and f are in the solution, because you have to predict them first.

> **Source:** the commands, from the pages for [sha256sum](https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html), by GNU Coreutils; [shasum](https://perldoc.perl.org/shasum), by Perl; and [Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash), by Microsoft. Only linked. The case, the files and the program are our own.
