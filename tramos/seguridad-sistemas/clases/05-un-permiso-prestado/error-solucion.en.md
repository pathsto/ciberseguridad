---
original: 039ca8012417
---
# Solution: the nursery's guide to permissions

The wrong ones are **2**, **7** and **8**.

## The three wrong ones

**2. It's the other way round: with no arguments in the rule, any of them gets through.** **Evidence:** `sudoers(5)` says that, if no arguments are specified, the person can run the command with whichever ones they want. **Smallest test:** in `trabajo/turnos-teo`, without installing it, a rule ending in `/usr/bin/systemctl`, and `bash check.sh`: the requests to stop `turnos` and to restart `ssh` show up as allowed. **What was needed:** writing the arguments, or `""` if it takes none.

**7. Rules add up.** The exact rule takes nothing away from someone who can already do everything. **Evidence and smallest test:** `sudo -l -U teo` shows both rules, and a request the exact one doesn't name, such as stopping `turnos`, matches the group's. **What was needed:** taking Teo out of the `sudo` group, as well as giving him his rule.

**8. They're two separate permissions.** A setuid program doesn't look up sudo's rules: the permission is on the file. **Evidence:** the `s` and the final `x` in `ls -l /usr/bin/passwd`. **Smallest test:** an account without any sudo rule changes its own password with `passwd`: it has to work. **What was needed:** deciding on each setuid program separately, with `chmod u-s` if it isn't needed.

## The correct ones that look like them

- **1** is correct with the configuration Debian ships: Teo's rule carries nothing that changes that.
- **3** is correct and is the partner of 2: what closes the arguments is writing `""`, not leaving them out.
- **4** is correct: `visudo` reviews how the rule is written. `teo ALL=(ALL:ALL) ALL` is well written.
- **5** is correct: you saw it in part 3, with the editor open.
- **6** is correct. It's like 5 in that both are about who can change something. If Teo writes in the folder, he chooses what runs as root.
- **9** is correct: the package answers where it came from. What it's for is answered by whoever uses the machine.

Shortcuts don't work here: 5 and 6 are both correct, 7 stands alone, and the wrong ones aren't the longest.
