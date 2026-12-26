---
original: a94d61e0ad61
---
# Solution: the installation note

The wrong ones are **2**, **4** and **6**.

## The three wrong ones

**2. The program received the variables when it started.** What you do in a terminal afterwards doesn’t reach it. **Evidence:** `servir.py` calls `leer(os.environ)` once, before `serve`. **Smallest test:** with the server on 8141, in another terminal set `ARREGLOS_PUERTO=8142` and request `/estado` on both ports: 8141 answers and 8142 doesn’t. **What it took:** separating the terminal’s value from the one the program has already read.

**4. The default value is `0.0.0.0`, all the addresses.** **Evidence:** Waitress’s documentation says so under `host`. **Smallest test, without opening anything up:** read that page, or review the code with `laboratorio.py revisar`, which replaces `serve` and looks at what it receives. Deleting the line and starting the server would show it too, but it would leave the application within reach of your network while you test. **What it took:** not taking as a guarantee what you see in your own browser, which is the same in both cases.

**6. In your usual terminal the variables are still set.** A README that doesn’t name them would look complete. **Evidence:** statement 1 of this same note. **Smallest test:** delete the three `export` lines from the README, clone and follow it in the terminal where you’ve already run them: it works. In a new terminal: `Missing: ARREGLOS_DATABASE, …`. **What it took:** counting the terminal too among the things your machine brings.

## The correct ones that look like them

- **1** is correct and explains why 2 and 6 aren’t: the terminal passes its variables to what it starts, at that moment.
- **3** is correct: `leer` ends the program before `serve`.
- **5** is correct: Git ignores `*.db`, so the clone doesn’t bring it. The same happens with `.venv`.
- **7** is correct: `/estado` reads a row. A full disk, or a file that can’t be written to, allows reading and doesn’t allow storing.
- **8** is correct: it’s part 5 of the practice.
- **9** is correct: the name is in the server’s terminal, not on the page.

The shortcuts don’t work: 1 and 2 talk about the same thing and one is correct, 3 and 5 are both correct, and the wrong ones are neither the longest nor the shortest.

> **Source:** `host`, from [Arguments to waitress.serve](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html), by Pylons Project, which is only linked. The case is our own.
