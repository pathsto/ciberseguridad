---
original: 5c492a2fcbe5
---
# Solution: the guide for the second laptop

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. Opening doesn’t say who made it.** The backup is made with the public key, which anyone can have. **Evidence and smallest test:** `python tercero.py inventar` and then `python abrir.py`. The made-up `visitas.txt` opens, and `tercero.py` reads no private key. **What it took:** asking who can have the key the backup is made with. With a single shared key, the statement would be closer to the truth: you’d have to add the workshop and whoever copied it.

**6. An old backup of the same file opens.** The info for the visits is the same today as a month ago, and the old backup is genuine. **Evidence and smallest test:** `python respaldar.py`, `python tercero.py llevarse`, change the original, `python respaldar.py`, `python tercero.py reponer` and `python abrir.py`. It opens and shows the previous text. **What it took:** looking at what the info says and what it doesn’t. It says the name; it doesn’t say when it’s from.

**8. New keys don’t protect what came before.** The backups that already exist were made for the old key, and whoever copied it still opens them. **Evidence and smallest test:** with the old key saved in `caja`, `python preparar.py --claves-nuevas` and `python abrir.py --con caja`. All three open. **What it took:** separating the backups to come from the ones already there. You do have to create new keys, and also treat the earlier ones as read.

## The correct ones that look like them

- **1** is correct: `python abrir.py --con notebook` opens none. It holds for every backup made with that key, no matter which laptop made it.
- **2** is correct: the backup is always 1136 bytes longer than the original. It’s what you worked out in part 1.
- **4** is correct: each backup uses a new secret. `python primera_copia.py` shows it. To know whether it changed, you compare the originals or their fingerprints.
- **5** is correct and looks like 6: there the info does change, because it’s another file. `python tercero.py intercambiar` shows it.
- **7** is correct: it takes both parts. With someone else’s half in its place, `python abrir.py` gives `InvalidTag` on all three.
- **9** is correct: the message is the same with another key, with another info and with the backups swapped.

Shortcuts don’t work here: the wrong ones include the shortest, not the longest, and two of them have no similar sentence next to them.
