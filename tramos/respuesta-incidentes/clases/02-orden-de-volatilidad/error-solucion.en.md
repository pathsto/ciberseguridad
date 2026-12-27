---
original: 45efa2de87f0
---
# Solution: the report for Marta

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. The connection was of the machine with itself.** **Evidence:** in `antes/conexiones.txt`, both lines have `127.0.0.1` on both sides, and that address is the machine itself. The ports are crossed: 38013 and 45866, 45866 and 38013. **Minimum test:** look at the addresses and not at the ports. If it went to another machine, `Peer Address` would have a different one. **What was needed:** knowing that every connection has a port at each end. Their being different says nothing about the destination.

**5. It was read by whoever was collecting.** **Evidence:** in `antes/recoleccion.csv`, command 4, `cat /tmp/totoral-nota.txt`, is at 03:07:44. In `agregado.txt`, the last read of the note is in that same second. **Minimum test:** put the two times side by side. **What was needed:** separating what the collection added. If someone had read it earlier, that date is already lost, so you can't say that nobody did either.

**8. A different hash says that the contents are different, and nothing else.** **Evidence:** `antes/programa-hash.txt` and the end of `agregado.txt` have two different hashes. None of the saved files shows what the program does. `escena.py` adds a random line at the end of the copy, and that is enough to change the hash. **Minimum test:** make a copy of any file, add a line to it and calculate both hashes. They will be different. **What was needed:** not going from “it is another file” to “it does something else”.

## The ones that hold and look like them

- **1** is right: in `recoleccion.csv` there are six lines and all six have 0 in `salida` (exit), which means no error.
- **3** is right: `agregado.txt` shows the path with `(deleted)`, and command 3 was able to read `/proc/5/exe`.
- **4** looks like 3 and is also right. Even if the whole program were there, it would be the file it started from, not its memory.
- **6** looks like 5, because it is about the same note. Here the file says “No such file or directory”: the command looked and didn't find it.
- **7** looks like 8: both use a hash. 7 compares the contents of a copy at two moments and says only that they are the same. It is checked by calculating the hash again.
- **9** is right: `antes/registro.txt` and `despues/registro.txt` are the same. It doesn't say that the machine really restarted, and that isn't needed for what it states.
