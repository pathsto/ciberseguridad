---
original: 2c25b5740747
---
# Searching for your own token

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to keep. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Only with your own tokens.** You make them yourself, on your computer, and they don’t open any account. Trying tokens against someone else’s system isn’t part of this practice and, without written permission, isn’t done.

**What you need.** Python 3.8 or newer and a plain text editor. There are no libraries to install. If you can’t use Python, do the calculations anyway, write your predictions and use the saved outputs at the end; write “read” and not “run”.

The lab keeps its Spanish names and messages: `segundos` (seconds), `milisegundos` (milliseconds), `semilla` (seed), `desde` and `hasta` (from and to), `intentos` (attempts), `Apareció` (it turned up), `No apareció` (it didn’t turn up), `Tardó` (it took), `bien` (fine), `MAL` (wrong). Its README is also in English and explains each message.

## 1. Counting by hand (35 min)

1. On a sheet of paper, complete the table at the end of the second reading and decide the three cases at the end of the third. You’ll compare them with the solution.
2. Work out how many values there are to try in each case, and which two numbers of bits it falls between. Use the fact that 10 bits are 1,024 and each extra bit doubles:
   - the time in seconds, knowing that the request was made between 9:00:00 and 9:09:59;
   - the time in seconds, knowing only the day;
   - a five-digit customer number, from 00000 to 99999.
3. Open [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html) and read [§3.4](https://www.rfc-editor.org/rfc/rfc4086.html#section-3.4) and [§6.1.1](https://www.rfc-editor.org/rfc/rfc4086.html#section-6.1.1). It’s from 2005 and its examples are old; the reasoning works just the same. The *adversary* is the attacker. Answer:
   - According to §3.4, why can a clock that shows microseconds contribute less than it promises?
   - §6.1.1 sets one condition on what the attacker can find out and another on the seed. What are they?
   - What happens to the 128 bits of the workshop’s token, in the words of §6.1.1?

If the page doesn’t open, go on to part 2 and note that this item was left undone.

**To pick up later:** keep the calculations and the three answers.

## 2. Running a program on your computer (25 min)

If you’ve already used the terminal and `import`, do the steps anyway: they’re short.

1. **Open a terminal**, the window where you type commands. On macOS it’s the Terminal application; on Windows, PowerShell; on Linux, Terminal. Type `python3 --version` and Enter. It has to answer `Python 3.` and a number from 8 up. On Windows it may be `py --version`; if so, use `py` wherever this says `python3`. If it isn’t found, or if Windows opens a store, download it from [python.org](https://www.python.org/downloads/). If macOS offers to install developer tools, cancel and download it from there too. After installing it, open a new terminal.
2. **Get the lab.** On [github.com/pathsto/ciberseguridad](https://github.com/pathsto/ciberseguridad), the “Code” button offers “Download ZIP”. Unzip it. If you use Git, `git clone --depth 1 https://github.com/pathsto/ciberseguridad` is enough.
3. **Go into the lab’s folder.** The `cd` command changes folder. Type `cd` and a space, drag the folder `tramos/criptografia/labs/02-tokens-que-no-se-adivinan` onto the terminal and press Enter. Check it with `ls`, which shows the files: `fabrica.py` has to be there.
4. **Read `fabrica.py`** in your editor. Don’t double-click it: open the editor first and find the file from there. It has two functions. `import random` asks for the module and `random.Random(semilla)` sets up a generator that starts from that seed. You don’t need to understand `format`: it writes the number with hexadecimal digits. Which function receives a piece of data and which doesn’t? What does that tell you?
5. **The prediction.** You’re going to call `con_semilla` three times, with 5, with 5 and with 6. Which ones will be equal? Will the one for 6 look like the one for 5?
6. Type `python3` and Enter, with nothing else. `>>>` appears: now each line you type is Python and runs when you press Enter.

   ```python
   from fabrica import con_semilla, con_secrets
   con_semilla(5)
   con_semilla(5)
   con_semilla(6)
   con_secrets()
   con_secrets()
   exit()
   ```

   `from fabrica import …` looks for the file `fabrica.py` in that folder and brings in the functions. `exit()` goes back to the terminal.

**If something fails:** `No such file or directory` means the terminal is in another folder: repeat step 3. `ModuleNotFoundError: No module named 'fabrica'` is the same thing seen from Python: leave with `exit()` and repeat step 3. And a trap for later: never call a file of yours `random.py` or `secrets.py`. `import` would find yours instead of Python’s.

**To pick up later:** keep the five tokens and your answer about the two functions.

## 3. The token made from the time (40 min)

1. Run `python3 preparar.py`. It creates `trabajo/busqueda.py`, the only file you’re going to change.
2. Open it and look at the `buscar` function. It’s almost done. `range(desde, hasta + 1)` gives every whole number from `desde` to `hasta`: the second value of `range` isn’t included, which is why 1 is added. `None` means “nothing”. The case where it finds the token is missing: **write an `if`** that compares the token of that seed with the one being searched for and, if they’re equal, returns the seed and the attempts. To return two things, separate them with a comma, as in the function’s last line. It has to be inside the `for`.
3. Save it and run `python3 comprobar.py`. The four `buscar` lines have to say `bien`. The three `bits` lines will say `MAL`: they belong to part 5. If a `buscar` line says `MAL`, read what it expected, fix it and repeat.
4. Read `generar.py`. With `python3 generar.py segundos` it makes a token from the time at that instant. The word after the file name is called an **argument**. The program also shows an approximate time, rounded down to the half hour. `time.time()` gives the time as a number of seconds counted from 1970: that’s why it has ten digits.
5. Run `python3 generar.py segundos` and copy both lines.
6. **The prediction.** You’re going to search from an hour before the approximate time to an hour after. Subtract and add 3,600: those are `desde` and `hasta`. How many attempts do you have to allow at most? Since you know the time was rounded down to the half hour, between which attempt and which must it turn up? How long do you think it will take?
7. Search for it, with your values:

   ```sh
   python3 buscar.py segundos TOKEN DESDE HASTA
   ```

   Did the attempt fall where you said?
8. **With better information.** Choose `desde` and `hasta` to try only the possible seconds of that half hour. How many are there? Predict the exact attempt on which it will turn up, from the seed you already found, and check it.

**To pick up later:** keep your function, the token, both searches and your predictions.

## 4. What doesn’t turn up (30 min)

1. Run `python3 generar.py secrets`. Look at this token next to the one from part 3. Without knowing where each came from, could you say which is the good one?
2. **The prediction.** What will the same search answer, from an hour before to an hour after? How many attempts will it make? Check it with `python3 buscar.py segundos …`.
3. Run `python3 generar.py milisegundos`. It also uses `random` and the time, now in thousandths of a second. Repeat the search **by seconds**, from an hour before to an hour after. First, write down what you expect.
4. Compare the results of items 2 and 3. Does either tell you which of the two tokens can be guessed?
5. Now search for the token from item 3 with `python3 buscar.py milisegundos …`, giving `desde` and `hasta` in seconds and only for the possible half hour. The program tries the 1,000 thousandths of each second. How many candidates are there? Start from how long part 3 took and estimate how long this may take. Check it. If it goes over five minutes, stop it with Ctrl-C and use the saved output.
6. Write in two columns what it proves and what it doesn’t prove that the `secrets` token didn’t turn up. Use the result of item 3 as an argument. Where would you look to find out whether a token is well made?

**To pick up later:** keep both tokens, the three searches and the two columns.

## 5. Four formats (25 min)

1. In `trabajo/busqueda.py`, complete `bits(simbolos, largo)`. A code of `largo` (length) characters chosen from `simbolos` (symbols) has `simbolos ** largo` values: `**` is the power. `math.log2(x)` answers what power you have to raise 2 to in order to reach `x`: those are the bits. Run `python3 comprobar.py`: all seven lines have to say `bien`.
2. These are the four formats the workshop is considering. In all of them, the token is used only once and expires after 15 minutes:

   | | How it’s made | Example |
   | --- | --- | --- |
   | A | Six digits, each one from `secrets` | `402917` |
   | B | `secrets.token_urlsafe(16)`: 16 random bytes, written with 22 characters | `Z4DgYfQV-4E_TJ7IykZYfg` |
   | C | SHA-256 of the time of the request in seconds: 64 hexadecimal digits | `8894…` and 60 more |
   | D | Eight characters, each one chosen with `secrets` from 26 lowercase letters and 10 digits | `t4mz09qe` |

3. **By hand first:** order them from easiest to hardest to guess, for someone who knows how they’re made and knows the time to within an hour either way.
4. Work out the bits of each one. A byte is 8 bits. For which one can’t you use `bits(simbolos, largo)` with the characters you see? Why? To use your function, open `python3` and type `from trabajo.busqueda import bits`.
5. With the rule from the third reading, decide for each format whether it’s fit for **a link that carries only the token** and whether it’s fit as **a code typed together with the account**, with a cap of 100 failures. That’s eight decisions, each with its reason.

**To pick up later:** keep the table with the bits and the eight decisions.

## 6. The ticket proposal (20 min)

On paper, with no help and no Python. Fictional case.

The workshop wants a token that’s easier to read out over the phone. The proposal is a link like this:

```text
https://cuenta.taller.test/recuperar?t=BDN-20261223-04817-QXZM
```

- `BDN` is fixed. `20261223` is the date of the request. `04817` is the repair number: it’s printed on the ticket each customer takes home.
- `QXZM` are four capital letters, out of 26 possible ones, chosen with `secrets`.
- The link expires after 24 hours and works only once.
- The page accepts up to 100 failures for each repair number and then cancels the link. Requesting another link doesn’t reset that count.

The person who reviewed it wrote: “The token has 23 characters. I tried 10,000 random links, changing all the characters, and none got in. It uses `secrets`, expires and works once. Approved”.

Hand in your verdict for the workshop, with the calculations that support it, and the smallest change that would get it approved.

**To pick up later:** keep your verdict before opening the solution.

---

When you finish, paste your calculations, your function, the searches, the eight decisions and the verdict. Then you can open the reference solution.

## Saved outputs

These are real outputs from this lab, run on December 23, 2026 on macOS with Python 3.14.3. The times change from one computer to another. Don’t open them before writing your prediction.

**Part 2.** The first three come out the same on your machine if it uses the same generator; the last two don’t:

```text
con_semilla(5)  5bc8fbbcbde5c0994164d8399f767c45
con_semilla(5)  5bc8fbbcbde5c0994164d8399f767c45
con_semilla(6)  14a03569d26b949692e5dfe8cb1855fe
con_secrets()   369b402392ae7c3a517bfac65d5667c9
con_secrets()   f0d4235a8a85a9fad951414ad824d26e
```

**Part 3:**

```text
$ python3 generar.py segundos
token:           3870a237ed18fd659bd4fb83552f474b
hora aproximada: 1798047000
$ python3 buscar.py segundos 3870a237ed18fd659bd4fb83552f474b 1798043400 1798050600
Apareció con la semilla 1798047348 en el intento 3949
Tardó 0.04 segundos
$ python3 buscar.py segundos 3870a237ed18fd659bd4fb83552f474b 1798047000 1798048799
Apareció con la semilla 1798047348 en el intento 349
Tardó 0.0 segundos
```

**Part 4:**

```text
$ python3 generar.py secrets
token:           280e24f15a182cf0413e3de09887dbc0
hora aproximada: 1798047000
$ python3 buscar.py segundos 280e24f15a182cf0413e3de09887dbc0 1798043400 1798050600
No apareció. Intentos: 7201
Tardó 0.06 segundos
$ python3 generar.py milisegundos
token:           387f737d9c16da068af416509fdbf20d
hora aproximada: 1798047000
$ python3 buscar.py segundos 387f737d9c16da068af416509fdbf20d 1798043400 1798050600
No apareció. Intentos: 7201
Tardó 0.05 segundos
$ python3 buscar.py milisegundos 387f737d9c16da068af416509fdbf20d 1798047000 1798048799
Apareció con la semilla 1798047349300 en el intento 349301
Tardó 2.73 segundos
```

> **Source:** the reading is from §§3.4 and 6.1.1 of [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html). The functions, from Python’s documentation: [random](https://docs.python.org/3/library/random.html), [secrets](https://docs.python.org/3/library/secrets.html) and [time](https://docs.python.org/3/library/time.html). All of them are only linked. The lab and the cases are our own.
