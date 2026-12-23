---
original: 6f4596adcc67
---
# Solution: the sheet for reading the logs

The wrong ones are **3**, **6** and **7**.

## The three wrong ones

**3. `success=yes` says it was opened, not that it changed.** **What refutes it:** the `abrio` fact in the practice. It has the same key and `success=yes`, and the last modification is earlier. **Smallest test:** write down `stat -c '%y'` for the sheet, run `sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null` as maia, and look again: there’s a new event and the time is the same. **What it took:** reading what `perm` looks at. A permission change with `chmod` also gives `success=yes` and doesn’t touch the content either.

**6. No auid means no session.** **What refutes it:** the service in the first reading opened the sheet with `auid=unset` and `ppid=1`, and nobody had tampered with anything. **Smallest test:** `cat /proc/1/loginuid` shows 4294967295, which is `unset`, and everything systemd starts on its own begins from there. **What it took:** asking where the process was born before getting suspicious. There may be a deception behind a service, and the place to look for it is its configuration.

**7. The auid names an account.** **What refutes it:** your own practice. You signed in with maia’s password, the logs say `auid=maia`, and you aren’t Maia. **Smallest test:** that session’s `LOGIN`. It shows that someone passed the password check, nothing more. **What it took:** separating the account from the person. To get closer to the person you need other sources: which machine it came from, who was using it, what the person says.

## The correct ones that look like them

- **1** is correct: event 42 carries `auid=maia uid=root`.
- **2** is correct and looks like 6: there’s no auid here either, and it isn’t suspicious either.
- **4** is correct: the journal sets `_COMM` from the process. A program of your own called `sudo` would get through that filter, and the statement is about `logger`.
- **5** is correct and looks like 7: the auid follows the session. For that very reason it speaks about how someone signed in, not about who is sitting there.
- **8** is correct and contradicts 3: if it doesn’t say what was added, it can’t vouch that anything was.
- **9** is correct, with its two conditions: that they arrived before, and that the permission is no use on the other machine. That they still hold doesn’t make them any truer than they were.
