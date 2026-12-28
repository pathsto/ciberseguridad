---
original: 2178989aa393
---

A library that travels by boat uses screens to announce what time it stops at each dock. You choose a tool for each request, find out which false notices the program lets through, fix it and measure how much its key is worth.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 4 uses class 2, which is to go deeper: you can skip it. Do the other three. The rules and the MAC are in the case.
-->

- **Help allowed: documentation.** The readings of the classes and Python’s documentation on [hmac](https://docs.python.org/3/library/hmac.html), [hashlib](https://docs.python.org/3/library/hashlib.html) and [secrets](https://docs.python.org/3/library/secrets.html) are fine. The assistant is optional and only comes in once you have finished.
- **Where it is done.** On your computer, with Python 3.9 or later. Nothing else is installed. If you cannot run it, follow the program on paper and write “read” instead of “run”.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. A community library travels around the docks of some islands on a boat. There is a screen at each dock. The office sends it notices by radio: “It stops at 11”, “No trip today”. The notices go through a repeater that belongs to someone else, who can copy them, change them, keep them and send others.

Each notice is a JSON text, in bytes, and has a **tag** next to it. The office and the screens have the same key.

## The files

- [`muelle.py`](muelle.py): the program of the screens. `marcar` calculates the tag and `decidir` answers what to do with a notice.
- [`casos.py`](casos.py): to try it out. It comes with one case written.
- [`clave_vieja.py`](clave_vieja.py): how the key was made, and a notice that went through the repeater.

Download all three into the same new folder, from here or from “Working files”, further up. Open the terminal there and run `python3 casos.py`. On Windows, `py casos.py`. It has to say `coincide`, which means it matches.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `aviso`, `cuerpo` | notice, its bytes |
| `marca`, `marcar` | tag, the function that calculates it |
| `clave`, `OTRA` | key, someone else’s key |
| `muelle`, `numero`, `hasta`, `texto` | dock, number, until, text |
| `estado["ultimo"]`, `ahora` | the number of the last notice shown, the time now |
| `"muestra"` | it is shown |
| `"marca"`, `"muelle"`, `"vencido"`, `"viejo"` | rejected: tag, dock, expired, old |

## What to do

**1. Five requests.** For each one write whom it protects against, who has the key (or where the reference is kept, if there is no key), the tool and what is left uncovered. The tool is one of these: encoding, hash, MAC, authenticated encryption, signature or none of the five. If two are enough, choose the one that asks for less.

- **A. The notices.** “No one should change them or make up others on the way.” Everyone reads them. The office and the screens can have the same key, and those machines are trusted.
- **B. The loans.** “No one should know who read what, and it should show if someone touches the list.” It is kept on a rented drive. Only the office writes it and reads it.
- **C. The river map.** “It should show if the file is not the one we published.” The crew downloads it before setting out, from a folder many people write to. It is not secret. The office can dictate 64 letters and digits over the phone, to a person it knows.
- **D. The receipts.** “Anyone should be able to check that a donation receipt is ours, and no one else should be able to make one.” They are shown in schools, banks and offices we do not know.
- **E. The river level.** “The number the captain writes down should be the true one.” The captain reads it by eye on a gauge and writes it down.

**2. What it lets through.** These are the rules of the screen. If a notice breaks more than one, the answer is that of the lowest number.

1. The tag is the HMAC-SHA-256, in hexadecimal, of **all the bytes of the notice, exactly as they arrived**. If it does not match, `"marca"`.
2. If the notice is for another dock, `"muelle"`.
3. It is valid until the time in `hasta`, that minute included. After that, `"vencido"`. Times are numbers: `202705141030` is 14 May 2027 at 10:30.
4. The number has to be **greater** than that of the last notice shown. If it is equal or lower, `"viejo"`.
5. If it passes all four, `"muestra"`, and its number is recorded in `estado["ultimo"]`. **A rejected notice does not change that record.**

`muelle.py` does not follow them all: it has more than one fault. Add to `casos.py` whatever cases are needed. Write the expected result from the rules, before running. This is the form: name, bytes, tag, last number, time now, expected result and last number afterwards.

```python
caso(nombre, cuerpo, marca, ultimo, ahora, esperado, ultimo_despues)
```

- `aviso(numero=42)` gives the bytes of a notice equal to the good one, with that value changed.
- `marcar(cuerpo, CLAVE)` gives the tag the office would add. `OTRA` is the key of someone from outside.
- For a notice changed on the way, use one body and the tag of another.

Your cases have to uncover each fault of the program even if the others are already fixed. And if a program breaks any of the five rules, one of them has to print `NO COINCIDE`, which means it does not match.

**3. The fixed program.** Fix `marcar` and `decidir`. Keep their names and what they receive. Use the library’s functions: do not write a calculation of your own for the tag.

**4. How much the key is worth.** The real key was made with `clave_de`, from `clave_vieja.py`, at some minute of May 2027. Whoever runs the repeater knows it.

- How many different keys have to be tried, at most? Show the calculation. Does it change anything that the key has 256 bits?
- Find it, with the notice and the tag that come in the file. Use the `marcar` **you received**, because that is the one it was tagged with. Write down the minute and the first 8 characters of the key, with `clave.hex()[:8]`.
- Write the line that makes a new key properly. If you repeat the search with it and it does not turn up, what does that show and what does it not?
- Say what has to be done with the key in use, and whether the notices received up to today can be taken as good.

It is an invented key, from this challenge. The search is done on your machine: nothing is tried against a system.

## What you submit

A single text: the table for part 1, your `caso(…)` lines, the fixed `marcar` and `decidir` functions, and part 4 with the program you used to search.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the answers, a program that follows the rules, cases for trying out yours and faulty versions for trying out your cases.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A tool:** look for the fact in the request that decides it and the one that rules out the others.
   - **Your cases:** put one fault at a time into a program that follows the rules and see whether one of them notices it.
   - **Your program:** run the cases, or follow them on paper if you cannot run Python.
   - **The key:** do the calculation again, and search for it again with the `marcar` you received.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one specific case of each.<!-- con-niveles  In the essential version 1, 2 and 3 count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message.<!-- con-niveles  In the essential version, paste the first three.-->
- **For each objective it answers** “achieved” or “not yet”, with a specific case.<!-- con-niveles  In the essential version, 4 goes as “not applicable”.--> If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something it did not run, or call something achieved when it is not. Do not believe it without looking:

- **If it says your program fails,** ask it for the notice, the tag, the last number and the time. Write it as a `caso` and run it.
- **If it says a fault gets past you,** make that change in your fixed program and run your cases.
- **If it disputes a tool,** ask it which fact in the request rules it out.
- **If it says “achieved”,** check one case yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You are torn between two tools.** Ask yourself who has to be able to check and whether that person could forge one. Go back to [reading 2 of class 1](../../clases/01-elegir-por-lo-que-hay-que-proteger/lectura-2.en.md).
- **All your cases match the program you received.** Take the rules one at a time: what notice would someone at the repeater send to break exactly that one? Go back to [reading 3 of class 4](../../clases/04-mac/lectura-3.en.md).
- **It says `NO COINCIDE` and the reason is the one you expected.** Look at the number at the end: it is the one that was recorded.
- **`TypeError` appears.** The body goes in bytes, and `aviso(…)` already gives them. A text written by hand is missing `.encode()`.
- **The search does not find the key.** Look at the format of the time, with zeros: `"2027-05-03 09:15"`. And check that `marcar` is the one you received. Go back to [reading 1 of class 2](../../clases/02-aleatoriedad/lectura-1.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are stuck on.

> **Source:** the case, the programs and the notices are our own. That what is authenticated has to cover everything that is used, adapted from [Webhook Security](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
