---
original: 97b7d0816762
---
# Ten requests and three checks

The essential part of the practice is parts 2, 3 and 4, and adds up to 120 minutes. Parts 1 and 5 are **optional** and add 55. You can do the rest of the class in full without them. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best break is after part 2.

**Help allowed: documentation** in parts 1 and 3: the class texts, a dictionary, the linked pages and your system's help. In parts 2, 4 and 5, **no help**: only your notes, the readings and what the instructions show. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

All the cases are fictional, and so is the data you're going to protect: don't use real documents, accounts or passwords.

## 1. Optional: reading NIST (35 min)

**This part is optional.** If you skip it, you don't read in the standard itself what each tool promises. What you need to go on is already in the three readings: go to part 2.

NIST is the United States' standards institute. Its guide [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf) (PDF) explains what each tool is for. It's from 2020: use it for the properties, not to choose a specific algorithm.

Read **§4.1** and **§4.2**, on pages 32 to 37 by the number printed at the bottom (40 to 45 of the file). You can skip:

- in §4.1, the lists of algorithms and modes (AES, TDEA, ECB, CBC and the other acronyms);
- §§4.2.2.1 and 4.2.2.2 entirely;
- §4.2.3 from figure 4 on.

Words that help: *plaintext* is the data before encrypting; *ciphertext*, the encrypted data; *assurance*, the grounds for trusting something; *entity*, a person, a program or an organization; *adversary*, the attacker.

Answer in your own words and note which section each answer comes from:

1. In §4.1, what can an outsider know without being able to decrypt because of it? What can't they have?
2. §4.2 tells *data integrity*, *identity authentication* and *source authentication* apart. Which question does each one answer?
3. In §4.2.1, in which situation does it accept using a hash alone? What can an adversary do in the others?
4. In §4.2.2, A, B and C have the same key. What can each of them check, and what can't they? In the second paragraph, which starts “If entity A sends”, there's a sentence that, read literally, doesn't fit the example. Find it and write what it should say.
5. In §4.2.3, who can sign and who can check?

**If the PDF doesn't open**, answer 1, 3 and 5 with the readings and, from 2, *data integrity* and *source authentication*. Note that you didn't check them against it. For 4, only its first part.

**To pick up again:** save the five answers.

## 2. Ten requests (50 min)

The seaweed cooperative passes you these requests. Each one has what they said and what you found out. Delia manages the office and the cooperative's computers, and knows how to keep a key.

1. **The tide report.** “It has to travel pasted into a message that only accepts text, and it's an image file.” The report is public. If it arrives wrong, they ask for it again.
2. **The nightly backup.** “Nobody should read the backup.” It has the members' documents and accounts. A company that rents out disks keeps it. Only Delia makes it and opens it.
3. **The table people download.** “We should notice if the tide table changed.” The members download it with a very bad signal and sometimes it arrives cut short. Nobody gains anything by changing it. The office board, where only Delia writes, has room for a line of 64 letters and numbers.
4. **The weights.** “We should notice if a weight changed.” The scale saves the day's weights in a shared folder, and at the end of the month Delia pays from that. Many people can write to that folder. The scale can't save anything anywhere else, and Delia only opens the files at the end of the month: there's nowhere to leave a safe reference beforehand. The weights aren't secret: they're read out loud. The scale and Delia's computer can have the same key.
5. **The batch certificate.** “Any buyer should be able to check that the certificate is ours.” There are dozens of buyers and they don't know each other. None of them should be able to make a certificate.
6. **The documents for the accountant.** “They already go in Base64 and you can't understand a thing. Do we leave them like that?” They're members' documents, and more people from the accountant's firm get into that mailbox. The accountant and Delia can agree on a key in person.
7. **The house method.** “Rufino's nephew invented a way to hide the members' accounts. Nobody knows it, so it's secure.” The accounts are on a computer several people use. Only Delia should be able to read them.
8. **The shifts.** “Encrypt the shifts.” Two screens at the shed door show them, in plain view of everyone. The worry is that someone connected to the wifi sends false shifts to the screens. The office and the two screens can have the same key, and none of those three devices is distrusted.
9. **The plant's orders.** “We should know whether an order was written by the plant or by us.” The two parties already share a key, and nobody outside could have touched anything. Last month each said the other had written an order, and a mediator had to decide.
10. **The true weight.** “The weight written down should be the true one.” They suspect someone rests a foot on the scale.

Make a table with one row per request and these columns: **what has to happen**, **against whom**, **who may hold a key**, **tool** and **what's left uncovered**. Under “tool” goes one of these six: encoding, hash, MAC, authenticated encryption, signature or **none of the five**.

- Fill in the first three columns for all ten **before** choosing any tool.
- If two are enough, choose the one that needs the fewest keys and, if they tie, the one that doesn't add something nobody asked for. If you prefer the other, write down what it adds.
- Look for two pairs of requests that are worded almost the same and don't take the same tool. Which detail separates them?
- For request 7, also write **the answer you'd send**, in four or five lines and without offending anyone.

**To pick up again:** save the table and the answer. Don't open the solution yet.

## 3. Running a program of yours (30 min)

Until now you've run Python in the browser. Today you'll run it on your computer, from the **terminal**: a window where you type a command, press Enter and read the reply.

1. **Open it.** On Windows, search for “PowerShell” in the Start menu. On macOS, search for “Terminal”. On Linux, “Terminal” or “Console”.
2. **See whether you have Python.** On macOS and Linux:

   ```sh
   python3 --version
   ```

   On Windows:

   ```sh
   py --version
   ```

   3.8 or any later version works. **From here on, where it says `python3`, on Windows type `py`.** If it says it can't find the command, install it from [python.org/downloads](https://www.python.org/downloads/), close the terminal and open it again. If you can't install anything, read the programs anyway, write your predictions and compare with the **saved outputs** at the end. Note “read”, not “run”.
3. **Make a folder and go in.** One command at a time:

   ```sh
   mkdir cripto01
   cd cripto01
   pwd
   ```

   `mkdir` creates the folder, `cd` goes in and `pwd` says which folder you're in. Write that path down: all of today's files go there.
4. **Write your first file.** With a text editor, create `prueba.py` in that folder. Notepad on Windows, TextEdit on macOS or whichever text editor your Linux has will do. To see the folder in a window, type `explorer .` on Windows, `open .` on macOS or `xdg-open .` on Linux in the terminal. The dot means “this folder”. Save the file there, with a single line. It prints “anda”, Spanish for “it works”:

   ```python
   print("anda")
   ```

   In the terminal, `ls` shows what's in the folder. It has to say `prueba.py`, not `prueba.py.txt` or `prueba.rtf`.
5. **Predict and run:**

   ```sh
   python3 prueba.py
   ```

   Python reads the file from top to bottom, does what it says and finishes. If you change the file, save it and run it again.
6. **Use `import`.** Python comes with many functions stored in **modules**, which are files with code already written. `import base64` asks for one. Then `base64.b64encode(...)` uses that module's `b64encode` function: the module goes before the dot, and the function after it. Create `codificar.py` with this program. You don't need to type it: you can copy it.

   ```python
   import base64

   parte = "Bajamar 06:40. Sale la lancha 2."
   codificado = base64.b64encode(parte.encode())
   print("codificado:", codificado.decode())

   recuperado = base64.b64decode(codificado)
   print("recuperado:", recuperado.decode())
   ```

   The class programs are in Spanish: `parte` is report, `codificado` is encoded and `recuperado` is recovered. The text means “Low tide 06:40. Boat 2 goes out.”

   There's one more new thing. These functions don't work with text but with **bytes**, the numbers the computer stores text with. `.encode()` goes from text to bytes, and `.decode()` from bytes to text.
7. Before running it, look for a key anywhere in the program. Then run `python3 codificar.py`.

**If something fails:**

- *No such file or directory* or *can't open file*: the terminal is in another folder or the file has another name. Look with `pwd` and `ls`.
- The file ends in `.txt` or `.rtf`: save it again as plain text, with the full name in quotes, `"prueba.py"`. In TextEdit, on macOS, first choose “Format → Make Plain Text”.
- *SyntaxError*: the message says which line. Usually a quote or a parenthesis is missing, there or on the line before. If it names the character `“`, your editor changed the quotes: type straight ones, `"`.
- *TypeError* with *NoneType*, in `marca.py`: `marca` still has to be completed.
- *ModuleNotFoundError*: the name after `import` is misspelled.
- *AttributeError* in a program you copied correctly: check whether you named one of your files `base64.py`, `hashlib.py` or `hmac.py`. Python looks in the program's folder first and finds yours instead of the module. Rename it.

**To pick up again:** save the `cripto01` folder and its path. When you open the terminal again, go back with `cd` and that path in quotes.

## 4. Three answers put to the test (40 min)

You're going to check requests 6, 4 and 8. For each one, **predict each line in writing** before running.

**Request 6: Base64.** This text came from the accountant's mail. The data is made up:

```text
U29jaWEgMTQsIGRvY3VtZW50byAwMC4wMDAuMDE0
```

Without looking at `codificar.py` except to remember the names, write `leer.py`, a three-line program that shows what it says. `b64decode` also accepts text in quotes. What did you need to read it? Does your answer to request 6 change?

**Request 4: a hash next to it.** Someone proposes keeping the hash of each weight in the same folder. Create `huella.py` (`huella` is fingerprint; `guardado`, saved; `cambiado`, changed; `referencia vieja` and `nueva`, old and new reference):

```python
import hashlib


def huella(texto):
    return hashlib.sha256(texto.encode()).hexdigest()


guardado = "Socia 14: 35 kg"
referencia = huella(guardado)
print("hash guardado:", referencia)

cambiado = "Socia 14: 85 kg"
print("con la referencia vieja:", huella(cambiado) == referencia)

# Quien cambió el peso también puede escribir en el archivo de la referencia.
referencia = None  # completá: el hash que pondría esa persona
print("con la referencia nueva:", huella(cambiado) == referencia)
```

The comments say that whoever changed the weight can also write to the reference file, and ask you to complete the line with the hash that person would put. `hexdigest()` gives the result as text, with digits from 0 to 9 and letters from `a` to `f`. Replace `None` with what whoever changed the weight would put, predict the last two lines and run it. In which case does Delia pay too much without finding out?

**Request 8: a MAC.** Create `marca.py` (`marca` is mark; `clave`, key; `otra_clave`, another key; `acepta`, accepts; `bueno`, good; `falso`, false). The texts say who goes up on Tuesday:

```python
import hashlib
import hmac
import secrets

clave = secrets.token_bytes(32)
otra_clave = secrets.token_bytes(32)


def marca(texto, con_clave):
    return None  # completá: el HMAC de texto, con SHA-256 y con_clave


def acepta(texto, marca_recibida):
    return hmac.compare_digest(marca(texto, clave), marca_recibida)


bueno = "Martes: sube Rufino"
falso = "Martes: sube Delia"

print("bueno, con su marca:", acepta(bueno, marca(bueno, clave)))
print("falso, con la marca del bueno:", acepta(falso, marca(bueno, clave)))
print("falso, con un hash:", acepta(falso, hashlib.sha256(falso.encode()).hexdigest()))
print("falso, con otra clave:", acepta(falso, marca(falso, otra_clave)))
# Agregá la quinta línea: el turno falso lo manda una pantalla, que tiene la clave.
```

The comments ask for the HMAC of `texto`, with SHA-256 and `con_clave`, and for a fifth line: the false shift is sent by a screen, which has the key.

- `secrets.token_bytes(32)` makes up a random 32-byte key. It changes every time you run the program.
- **HMAC** is a well-known way of making a MAC from a hash. In Python you ask for it like this: `hmac.new(key, message, hashlib.sha256).hexdigest()`. The key and the message go in bytes.
- `hmac.compare_digest(a, b)` compares and gives `True` or `False`, like `==`. It's used so as not to give clues through how long the comparison takes.

1. Complete `marca`. The key is already in bytes; the text isn't.
2. Add the fifth line: the false shift with a mark made by a screen, which has `clave`.
3. Predict `True` or `False` for the five lines and run it.
4. Which line shows what a MAC does **not** solve? Which of the ten requests fails precisely because of that?

**Check your programs.** Open [`revisar.py`](https://github.com/pathsto/ciberseguridad/blob/main/tramos/criptografia/labs/01-elegir-por-lo-que-hay-que-proteger/revisar.py), download it with the “Download raw file” button and save it in `cripto01`. Before running someone else's program, look at it: this one imports your two files, the way you import `hashlib`, and tests them with random texts. It writes in Spanish: `bien` is right and `falta` is missing. Write down what you expect it to say and run:

```sh
python3 revisar.py
```

It doesn't look at your table, your predictions or the fifth line of `marca.py`: you compare those yourself with the solution.

**What you didn't check.** Python's standard library has no authenticated encryption or signatures, and you don't write those by hand. Your answers to requests 2, 5, 6, 7 and 9 are justified, but not tested. Note it that way.

Close with two sentences: something your outputs prove and something they don't. For example, does a wrong key not having worked prove that no other one works?

**To pick up again:** save the programs, your predictions and the outputs.

## 5. Optional: the payment notice (20 min)

**This part is optional.** If you skip it, you miss one more case to practice on, and no other part uses it: go to the cooperative's guide.

No help: only your table. Fictional case.

A traveling book fair sends notices to its 60 booksellers with a program each one installs. All the notices go with authenticated encryption. The 60 copies of the program carry the same key inside. On Monday a notice appeared in all of them saying “The account for paying for your stand has changed.” The office didn't send it. The program showed it as genuine, with no error.

Whoever maintains the program proposes: “They broke our encryption. We have to move to a stronger one, and nobody should know which one we use.”

Write a verdict of no more than fifteen lines:

- what the evidence says about the encryption and what it doesn't;
- what may have happened;
- what each half of the proposal fixes and doesn't fix;
- which tool you'd put in, who would have each key and what to do with the one already handed out;
- what's left uncovered and what you can't know.

**To pick up again:** save the verdict before opening the solution.

## Saved outputs

For anyone who can't run Python. They're real outputs of the completed programs, with Python 3.14.3 on macOS. Look at them after writing your predictions.

`codificar.py`:

```text
codificado: QmFqYW1hciAwNjo0MC4gU2FsZSBsYSBsYW5jaGEgMi4=
recuperado: Bajamar 06:40. Sale la lancha 2.
```

`leer.py` (the text means “Member 14, document 00.000.014”):

```text
Socia 14, documento 00.000.014
```

`huella.py`:

```text
hash guardado: c6cba780fe4bf7d859fbac021d3933a59830f22df88f30cf0d759bed405bd31b
con la referencia vieja: False
con la referencia nueva: True
```

`marca.py`:

```text
bueno, con su marca: True
falso, con la marca del bueno: False
falso, con un hash: False
falso, con otra clave: False
falso, desde una pantalla: True
```

> **Source:** the reading in part 1, which is optional, is from [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST. What a module is and where Python looks for it, from the [Python tutorial, §§6 and 6.1.2](https://docs.python.org/3/tutorial/modules.html). The functions, from the documentation of [base64](https://docs.python.org/3/library/base64.html), [hashlib](https://docs.python.org/3/library/hashlib.html) and [hmac](https://docs.python.org/3/library/hmac.html). Python's documentation is only linked. The requests, the programs and the cases are our own.
