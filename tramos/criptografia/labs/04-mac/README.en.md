---
original: 6ba6d0190378
---
# Notices for a bakery’s bakehouse

Fictional case. Two shops send notices to the bakehouse, the place where the baking is done. It’s for calculating a MAC, predicting which notices pass, seeing who could have made them and completing the program that rejects repeats. Everything happens on your computer: it opens no connections.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed, and no accounts or special permissions are needed.

## The programs

| File | What it does |
| --- | --- |
| `primer_mac.py` | Calculates HMAC-SHA-256 and compares it with the RFC 4231 cases. You add case 2. |
| `avisos.py` | The test keys and the two functions the others share. You don’t need to change it. |
| `cuatro_avisos.py` | Verifies an intact notice, an altered one, a rewritten one and a repeated one. |
| `quien_fue.py` | Shows who can make a notice that passes, depending on who has each key. |
| `receptor.py` | Decides whether to accept a notice. Three steps are missing: you write them. |
| `check.py` and `check.sh` | Send fifteen notices to your `receptor.py` and say which ones to check. |

`probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

`cuatro_avisos.py --hash` uses a hash without a key. It’s **insecure** on purpose, for comparison. Don’t copy it into a program of yours.

## Using it

From this folder. On Windows, `py` instead of `python3`:

```sh
python3 primer_mac.py
python3 cuatro_avisos.py
python3 quien_fue.py
python3 check.py
```

## The keys

They’re written in `avisos.py` so that everyone sees the same output, and published on the internet along with the lab. Don’t use them for anything else. A real key comes from `secrets.token_bytes(32)`, isn’t written in the program and isn’t uploaded anywhere.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“No such file or directory” or “can’t open file”**: you’re not in the lab folder. `pwd` shows where you are, and `cd` changes folder.
- **Case 2 gives `NO COINCIDE`** (it doesn’t match): check the space between `want` and `for`, and that the result has its 64 digits in a row, without spaces. It has to be the HMAC-SHA-256 one, not another.
- **`SyntaxError`**: a quote, a parenthesis or a comma is missing. The message shows the line; sometimes the mistake is on the previous one.
- **`IndentationError`**: in Python, the lines inside a function start with spaces, and they have to be aligned.
- **`NameError`**: a name is misspelled. The ones the function receives are `cuerpo`, `mac`, `ahora` and `aceptados`.
- **`check.py` says `se cortó con…`** (stopped with…): your receiver gave an error with that notice. What follows is Python’s message.
- **Everything comes out as `REVISAR` with `None`**: your function is missing a `return` on some path.
- **You want to start again**: delete what you added to `receptor.py`, or take the file out of the .zip again.
