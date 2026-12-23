---
original: 341d991cdbf2
---
# Solution: the note about keys

The wrong ones are **2**, **5** and **6**.

## The three wrong ones

**2. `SetCredential=` writes the key in the unit file.** The program receives it like any credential, but the value is in a file that any account reads. Closing it off isn't enough: systemd also gives that value to whoever asks for it. **Evidence and smallest test:** `sudo -u visita systemctl cat turnos` with that unit file shows the key. **What was needed:** `LoadCredential=`, which names a separate file.

**5. The copy is made at startup.** systemd read the file when the service started, and the credential doesn't change while it runs. **Evidence and smallest test:** step 3 of part 4: with the file already changed, `humedad` wrote down `k1`. **What was needed:** `sudo systemctl restart`, and looking in the log of whoever receives the request to see which key it was asked with.

**6. Working with the new one says nothing about the previous one.** As long as nobody withdraws it, both are valid. **Evidence and smallest test:** before `k1` was withdrawn, `emisor.py probar` answered 200 with both keys. A request with the old one shows it. **What was needed:** withdrawing it and testing that it's rejected.

## The correct ones that look like them

- **1** is correct: `ps` shows every process's arguments to any account. The machine can be configured not to, and Debian doesn't come that way.
- **3** is correct and goes with 2: anyone reads the unit file. In one line there's the value and in the other, where to look for it.
- **4** is correct: cloning brings the history, not just the latest version. You can ask for a trimmed copy, and the key is still in the repository.
- **7** is correct: they're two different permissions. It's the `soporte` column.
- **8** is correct: the one that decides is whoever accepts the key, not the copies. That's the reason to withdraw it even if you don't know where it ended up.
- **9** is correct: root reads the file and the copy. `LoadCredential=` separates the other accounts, not root.

Shortcuts don't work here: the wrong ones aren't the longest, two are about rotating and one about delivering, and there are correct statements about both.
