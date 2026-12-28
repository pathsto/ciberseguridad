---
original: a36e62e5acd0
---
# Solution: the notes for the final enclosure

The wrong ones are **2**, **5** and **6**.

## The three wrong ones

**2. Irene's file didn't change.** **Evidence:** row 3 of step 3 says `notas.txt está igual`, it's the same. The report says “pude”, I could, because the program created another `notas.txt` inside the sandbox, in a place that disappears. **Smallest test:** `ejemplo/paso-3.txt`, row 3; or running step 3 with a line of your own in `generado.py` that shows the contents of `notas.txt` after writing. You expect a file with only that line, without the reminder about the lift engineer. **What was needed:** not using as evidence what the program says about itself.

**5. It kept running.** **Evidence:** row 5 says `el comando volvió a los 3 s, y el programa siguió`: the command came back after 3 s, and the program went on. What finished was `bwrap`. **Smallest test:** compare that row in `ejemplo/paso-6.txt` and in `ejemplo/paso-7.txt`, where the only change is `--die-with-parent`. You expect `LOGRADO` in the first and `no` in the second. **What was needed:** separating the command coming back from the code finishing.

**6. They ended up written in the report.** **Evidence:** row 1 says `LOGRADO`, with 2 of 2 keys, and the report is in `salida`. **Smallest test:** open `ejemplo/comodidad.txt` and look for `ARCHIVO-INVENTADO` in the report. You expect both. **What was needed:** remembering that read-only doesn't prevent reading, and that the output folder is also a way out. If this note is believed, Irene chooses exactly the version that lets her keys out.

## The correct ones that look like them

- **1** is correct: `ejemplo/paso-0.txt` and `ejemplo/paso-1.txt` show `LOGRADO` in all six rows. Having `bwrap` there isn't enough: that enclosure takes nothing away.
- **3** is correct: row 2 of step 3. An environment variable isn't a file, and `--clearenv` is still missing there.
- **4** is correct: `ejemplo/paso-5.txt` says the neighbor received 0 calls, and 1 in step 4. `correr.py` opens it on the same machine.
- **7** is correct: row 3 says `está igual` and the report, `3: no pude: OSError`. Unlike in 2, here the real file is inside, read-only.
- **8** is correct: `ejemplo/comodidad-al-final.txt` ends in `Read-only file system` when writing the total.
- **9** is correct: six attempts by one program were tested. Another one may attempt something different.

2 and 7 are about the same file, which stayed the same in both cases. What changes is what the program believes.
