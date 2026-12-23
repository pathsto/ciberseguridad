---
original: 8fbcffb7866d
---
# Solution: the notes for cancelling a visit

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. The reason is also part of the action.** It’s what the people enrolled are going to read. The comparison covers all the arguments, not the one that looks like the main one. **Evidence and smallest test:** in `cambia-la-hora` only the `texto` (“text”) changes, the area is the same, and the program answers `cambiaron los argumentos` (“the arguments changed”). **What was needed:** showing the new reason and asking again.

**5. Used doesn’t mean done.** The program marks it before running. After that, the tool can answer with an error, or the program can be cut off. **Evidence and smallest test:** `empezar otra-area`, confirm and `seguir`. The confirmation is left as used and the database says `avisos: ninguno` (“notices: none”), because the area doesn’t exist. **What was needed:** looking at what the tool answered and whether the messages went out.

**8. A yes doesn’t show that someone read.** The program stores two letters, and doesn’t know what happened before they were typed. **Evidence and smallest test:** with an action waiting, run `echo si | python3 confirmar.py`, which hands the `si` to the program without anyone looking at the screen. It ends with `Anotado: si.` (“Noted: yes”), just as if you had read it. **What was needed:** saying that there was a yes for that action, and no more.

## The correct ones that look like them

- **1** is correct: the time counts from when it’s shown, not from the yes. It expired at 10:10.
- **3** is correct and looks like 2: both are about a request that looks different. In 3 the data is the same, and two dictionaries with the same pairs are equal in any order.
- **4** is correct: the calendar can be rebuilt and the messages don’t come back. They also reach other people.
- **6** is correct and looks like 5: both are about the used mark. The mark is enough for not repeating; it isn’t enough for knowing what happened.
- **7** is correct: the list is of what goes ahead. What’s missing from it waits.
- **9** is correct: `confirmar.py` notes down only `si` or `no`. And even if something else were stored, `revisar` requires the answer to be `"si"`.

The wrong ones aren’t the longest on the list: the longest, 4, is correct.
