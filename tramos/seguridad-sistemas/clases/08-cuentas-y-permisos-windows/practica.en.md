---
original: 4a4ec2571326
---
# Decide by hand and then with a function

The practice adds up to 160 minutes in five parts. You can stop at the end of any of them: “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 4: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for getting the result. In part 5, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference.

**You don’t need Windows.** Choose a route and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, WSL, the Linux that is installed inside it, or a virtual machine with Linux will do.
- **On paper:** you make the same decisions, write the function by hand and follow it line by line with three cases. The saved output is at the end.

Everything is a fictional case. The listings are **samples**: we wrote them for the class in the form of `whoami` and `icacls`, trimmed, and they didn’t come from a machine. Group names are in English, as a Windows in that language shows them.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. Two readings and a table of accounts (35 min)

1. Read all of [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object): it’s one page. In the figure, note why Thread A doesn’t reach the entry that would let it through.
2. Read “Sign in process” in [How User Account Control works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works), up to “The UAC user experience”. Note which program starts with the standard token and why almost everything else does too.
3. Look at the tokens of three people in the workshop. The computer is called `FUELLE`:

   ```text
   whoami /all, Ramiro’s console
   FUELLE\ramiro            S-1-5-21-1111111111-2222222222-3333333333-1002
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group
   FUELLE\Taller            S-1-5-21-1111111111-2222222222-3333333333-1004   Mandatory group, Enabled by default, Enabled group
   FUELLE\Aprendices        S-1-5-21-1111111111-2222222222-3333333333-1005   Mandatory group, Enabled by default, Enabled group

   whoami /all, Celeste’s console
   FUELLE\celeste           S-1-5-21-1111111111-2222222222-3333333333-1003
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group

   whoami /all, Nélida’s standard console
   FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Administrators   S-1-5-32-544   Group used for deny only
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group
   FUELLE\Taller            S-1-5-21-1111111111-2222222222-3333333333-1004   Mandatory group, Enabled by default, Enabled group

   whoami /all, Nélida’s console opened as administrator
   FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
   Everyone                 S-1-1-0        Mandatory group, Enabled by default, Enabled group
   BUILTIN\Administrators   S-1-5-32-544   Mandatory group, Enabled by default, Enabled group, Group owner
   BUILTIN\Users            S-1-5-32-545   Mandatory group, Enabled by default, Enabled group
   FUELLE\Taller            S-1-5-21-1111111111-2222222222-3333333333-1004   Mandatory group, Enabled by default, Enabled group
   ```

   You don’t need anything from `Mandatory group`, `Enabled by default` and `Group owner` today. Look at whether it says `Enabled group` or `Group used for deny only`.
4. Make a table with each account and each group: name, end of the SID, whether that SID belongs to this machine or is the same on all of them, and in which tokens it appears. For Nélida’s, also note whether it serves for allowing and denying, or only for denying.

**To pick up later:** keep your table and the two reading notes.

## 2. Six requests by hand (30 min)

These are the lists of three files. The number on the left is the entry’s number:

```text
C:\Taller> icacls encargos.txt
1  encargos.txt FUELLE\Aprendices:(DENY)(WD,AD)
2               BUILTIN\Users:(R)
3               FUELLE\Taller:(M)

C:\Taller> icacls caja.txt
1  caja.txt FUELLE\celeste:(M)
2           BUILTIN\Administrators:(F)

C:\Taller> icacls planos.txt
1  planos.txt FUELLE\ramiro:(R)
2             FUELLE\Aprendices:(I)(DENY)(RD)
3             FUELLE\Taller:(I)(M)
```

| Request | Token | File | The program asks to |
| --- | --- | --- | --- |
| 1 | Ramiro | `encargos.txt` | read: `RD` |
| 2 | Ramiro | `encargos.txt` | change: `WD`, `AD` |
| 3 | Celeste | `encargos.txt` | read and change: `RD`, `WD`, `AD` |
| 4 | Nélida, standard console | `encargos.txt` | read and change: `RD`, `WD`, `AD` |
| 5 | Ramiro | `planos.txt` | read and change: `RD`, `WD`, `AD` |
| 6 | Nélida, as administrator | `caja.txt` | read: `RD` |

1. For each request, walk the list from entry 1. After each entry note: is that SID in the token?, what does it count for?, what is still missing?
2. Write the result and **the entry that settled it**: the one that denied, or the one that granted the last thing missing. If the list ran out, put `none`. At least one request ends that way.
3. Mark the one you were least sure about and what settled it for you.

Don’t run anything yet: you’ll compare in part 4.

**To pick up later:** keep all six walks in full, not just the result.

## 3. The same person, two tokens (20 min)

There’s one more file:

```text
C:\Taller> icacls agenda.txt
1  agenda.txt BUILTIN\Administrators:(DENY)(WD,AD)
2             FUELLE\Taller:(M)
```

1. Fill in by hand, with result and entry:

   | Nélida’s token | Read `caja.txt` | Change `agenda.txt` |
   | --- | --- | --- |
   | Standard | | |
   | As administrator | | |
   | Imaginary: standard, but without the `Administrators` SID | | |

2. The UAC page says the administrative SIDs are removed from the standard token; the listing says `Group used for deny only`. In which of the two files does it make no difference? In which one does the difference show?
3. Nélida wants to write something down in `agenda.txt` and suggests opening the editor as administrator. Does it help? Which entry would you change, if the intention was that every account in the `Taller` group could write there?
4. In Linux, the equivalent would be `sudo editor agenda.txt`. Write one difference between the two things, looking at who runs the program.

**To pick up later:** keep the table and your three answers.

## 4. The rule in Python (45 min)

1. Get the lab. If you have `git`, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings it. If not, on that same page, **Code** and **Download ZIP**, and unzip it: the first folder is called `ciberseguridad-main`. In a terminal:

   ```sh
   cd ciberseguridad/tramos/seguridad-sistemas/labs/08-cuentas-y-permisos-windows
   python3 --version
   bash preparar.sh
   ```

   `cd` changes folder. `python3 --version` has to show 3.9 or a higher number. `bash preparar.sh` creates `trabajo/`, with two files.
2. Open `trabajo/respuestas.txt` with a text editor and add your six answers, one per line: number, `allowed` or `denied`, and the entry or `none`. Don’t check them yet.
3. Open `caso.py` and look for `TOKENS` and `LISTAS` (the lists). They’re the same data, in three Python forms:
   - A token is a dictionary. The key is the SID and the value, `"habilitado"` (enabled) or `"solo-negar"` (deny only). `token.get(sid)` returns `None` if that SID isn’t there.
   - An entry is a dictionary with `"tipo"` (`"permite"`, allows, or `"niega"`, denies), `"sid"` and `"permisos"` (the permissions).
   - The permissions are a **set**, which is written between braces and has no order or duplicates: `{"WD", "AD"}`. `a & b` gives what is in both; `a - b`, what is in `a` and not in `b`. An empty set counts as false: `if not faltan` asks whether nothing is missing any more.

   Where did the account names go? Why doesn’t the program need them?
4. Complete `decidir` (decide) in `trabajo/acceso.py`. It returns `"permitido"` (allowed) or `"negado"` (denied), and the entry’s number, or `None` if no entry settled it. `enumerate(lista, start=1)` gives the number and the entry together: `for numero, entrada in enumerate(lista, start=1):`. Before writing, put on paper the three endings of the walk and the case of a file with no list, which arrives as `None`. One `return` for each.
5. **Predict** in which of the six requests your function and your hand will agree. Then run:

   ```sh
   bash check.sh
   ```

   First it reviews your answers by hand. Then it shows a table with yours and your function’s, and tests the function with 11 cases of one rule each and 3000 random ones. If something fails, it shows the case and what your function answered, not the answer: walk it on paper.
6. Check your table from part 3 with your function:

   ```sh
   bash check.sh tabla
   ```

7. If after 30 minutes it doesn’t work, open `resuelto.py`, note what you were missing, close it and write yours again.
8. Write one thing this test shows about your function and one it doesn’t show about a real Windows.

On paper: write the function, follow it with requests 3, 4 and 5, and compare with the **saved output**.

**To pick up later:** keep `trabajo/`, your predictions and the output of `check.sh`.

## 5. The film catalogue (30 min)

On paper and with **no help**, for both routes. Fictional case.

A studio digitises Super 8 films. On the machine `CARRETE`, with UAC in its classic mode, there is `catalogo.txt`. Dora runs the studio. Fabián is on a scholarship: Fabián’s account was deleted in March, and in June another one was created with the same name. The data is written for the class; the SIDs are shortened.

| | Fact |
| --- | --- |
| A | `icacls catalogo.txt` shows: 1) `CARRETE\Becas:(DENY)(WD,AD)`; 2) `S-1-5-21-…-1006:(M)`; 3) `BUILTIN\Administrators:(F)`; 4) `CARRETE\Estudio:(R)`. |
| B | Fabián’s `whoami /all`: `CARRETE\fabian`, ending in 1009; `Everyone`, `BUILTIN\Users`, `CARRETE\Estudio` and `CARRETE\Becas`, all with `Enabled group`. |
| C | Dora’s `whoami /all`, in the standard console: `CARRETE\dora`, ending in 1001; `Everyone`, `BUILTIN\Users` and `CARRETE\Estudio` with `Enabled group`; `BUILTIN\Administrators` with `Group used for deny only`. |
| D | The studio’s editor asks for `RD`, `WD` and `AD` when saving. It answers Dora “Access is denied”, unless it’s opened as administrator. |
| E | A note from March: “Fabián’s account, ending in 1006, was deleted”. |

Someone wrote this report:

1. “Fabián can change the catalogue: entry 2 is theirs.”
2. “Dora can’t save because the list denies the administrators.”
3. “Dora can read the catalogue without elevating, with a program that asks only to read.”
4. “So that Dora can save without elevating, let’s add `Everyone:(M)`: entry 1 already stops Becas.”

Hand in:

- a verdict on each point, with the fact and the entry that support or contradict it;
- the walks of three requests: Fabián reads; Dora saves without elevating; Dora saves as administrator;
- the smallest change that lets Dora save without elevating, and what you’d do with entry 2;
- two tests after the change: one that has to work and one that has to fail;
- what can’t be known from this data.

**To pick up later:** keep your verdict before opening the solution.

## If you have a Windows of your own

It’s optional and doesn’t add time to the class. Use a new folder of yours, never one from work or from the system. Open **Command Prompt** (`cmd`), without elevating:

```bat
cd %USERPROFILE%
mkdir prueba-permisos
cd prueba-permisos
echo hola> nota.txt
icacls nota.txt
icacls nota.txt /deny "%USERNAME%:(WD,AD)"
icacls nota.txt
type nota.txt
echo otra>> nota.txt
icacls nota.txt /remove:d "%USERNAME%"
echo otra>> nota.txt
```

Before each `type` and each `echo`, write whether it’s going to work. `type` shows the file and `>>` adds a line to it. `/deny` adds a denial and `/remove:d` takes it out. Don’t use `/deny` with the letter `W` on its own: there `icacls` adds a permission that is also requested when reading, and you wouldn’t be able to open the file. These commands come from the documentation; we didn’t run them on a Windows for this class. If one fails, write down the message and don’t repeat it as administrator.

## Saved output

This is output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3. It doesn’t come from a Windows: it’s the reference function applied to the case’s data. `a mano` is by hand; `ninguna`, none.

**Look at it after writing your answers.** `bash check.sh funcion`, with the function completed:

```text
pedido  a mano            tu función
1       permitido 2       permitido 2
2       negado 1          negado 1
3       negado ninguna    negado ninguna
4       permitido 3       permitido 3
5       permitido 3       permitido 3
6       permitido 2       permitido 2
Tu función: bien en los 11 casos de una regla y en 3000 al azar.
```

`bash check.sh tabla`:

```text
token             leer caja.txt     cambiar agenda.txt
nelida-comun      negado ninguna    negado 1
nelida-elevado    permitido 2       negado 1
nelida-sin-grupo  negado ninguna    permitido 2
```
