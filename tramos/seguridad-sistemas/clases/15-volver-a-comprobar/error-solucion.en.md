---
original: 1f2c246f07e5
---
# Solution: the guide for the monthly review

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. No `DISTINTO` doesn’t mean it’s the same.** Without `sudo`, the script can’t get into anyone else’s folder, and under keys it says `NO PUDE`. **Evidence and smallest test:** before repairing Dardo’s old key, `python3 mirar.py --foto foto/equipo.json --sin-sudo` shows no `DISTINTO` under keys; the same command without `--sin-sudo` shows that key. **What was needed:** reading the unchecked areas too. They’re an answer, not a gap in the report.

**5. The report comes out all the same and `agenda` is still root.** `daemon-reload` makes systemd read the unit file again; it doesn’t touch the process that already started. **Evidence and smallest test:** output D in the practice. `systemctl show agenda.service -p User` says `agenda`, and `ps -o user= -p "$(systemctl show agenda.service -p MainPID --value)"` says `root` until `systemctl restart agenda.service` is run. **What was needed:** telling what’s written from what’s running. The first half of the sentence is true, and that’s why it’s convincing.

**8. It shows that the rows looked at are as decided, at that moment.** It says nothing about what the script doesn’t look at, or about what changed and was undone in between. **Evidence and smallest test:** your part 5. With everything visible repaired, the report gave zero and zero, and the answer showed a change that was still there and broke a decision. To set it up on purpose, in the virtual machine: `sudo chmod 666 /opt/tornavira/agenda.py`, and `sudo python3 mirar.py` comes out all the same. Change it back with `sudo chmod 644` and the same path. **What was needed:** saying what was looked at before saying what didn’t happen.

## The correct ones that look like them

- **1** is correct: if they came from the machine, Dardo’s old key would have ended up as expected.
- **3** is correct: decision 11 leaves the time open between 1:00 and 4:59. The report will say `DISTINTO`, and that isn’t a broken decision.
- **4** is correct: decision 13 asks for the latest version Debian offers and leaves the number open. The row says `al día` (“up to date”), not a number.
- **6** is correct, and it’s a limit of the script: it looks at the workshop’s own `.service` files, which are in `/etc/systemd/system`. The packages’ ones are in another folder, and turning them on leaves a link in a subfolder, which `e.listar` doesn’t count.
- **7** is correct: it’s about the timer, not the file. You check that the backup is any good by opening it.
- **9** is correct. It isn’t enough for everything, because the machine’s commands may have been changed too, but the sentence doesn’t promise that.

The wrong ones aren’t the longest on the list: the longest, 9, is correct.
