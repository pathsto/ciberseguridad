---
original: 9d2ecb3fda2a
---
# What the profile does not follow (8 min)

A profile in enforce, well tested, is not a mark stuck to the program. It is a rule that says: “when **this path** is executed, apply this list”. Its limits come from there.

## It is decided at execution, by the path

The kernel looks at the path at the moment a program is executed. If it matches the one in a profile, the process is born confined and stays that way until it ends.

- **Another path, another case.** The same program copied somewhere else does not match the rule. It runs without a profile.
- **What was already running.** A process that started before the profile was loaded goes on without it. You have to restart it. On the other hand, one that was already confined gets the new version as soon as it is loaded.
- **An interpreted program.** A script can be executed by its path or handed to another program, as in `bash respaldo.sh`. In the second case, what is executed is `bash`.

In the practice you will predict four ways of starting the same program and check which ones stay inside.

## So what does it protect from?

From what **that program** does, through an error or because someone controls it. From the inside it cannot leave the profile by copying itself: even if it managed to write a copy, it would have to be able to execute it, and no rule in the profile allows that.

It does not protect from someone who is already root **outside**. That person can run a copy, remove the profile or change it. Nor does it replace an account of its own: a program that does not need to be root should not run as root, with or without a profile.

If systemd starts it, the unit can name the profile with `AppArmorProfile=`. That way it does not depend on the path.

## Root with a profile is less root

Root reads someone else’s file with `rw-------` permissions because it has a special power, a **capability**: that of skipping the owner’s permissions. A confined process only uses the capabilities its profile names. Without them, root depends on the owner again:

```text
apparmor="DENIED" operation="capable" class="cap" profile="etiquetas" comm="etiquetas.py"
capability=2  capname="dac_read_search"
```

It is another example written for the class. There is no path here: what was missing is not a file rule. You can add `capability dac_read_search,`, but it holds for every file the profile lets it read. Often it is enough to correct that file’s permissions.

## Who stopped it?

The program shows the same `Permission denied` in both cases. To tell them apart:

1. Look for the `DENIED` line from that moment. If it is there, it was the profile, and it says what was missing.
2. If it is not, look at the owner’s permissions with the account that runs the program. When opening a file that already exists, the kernel checks them first: if the owner denied it, AppArmor never gets to have a say. When creating, deleting or renaming it is the other way round: there can be a `DENIED` line and the owner’s permission on the folder can be missing too. That is why you test again after correcting the profile.
3. Before closing the case, rule out the other reasons for silence: a `deny` rule or a log that was cut off.

## To decide without help

Fictional case. In a theatre, `/opt/teatro/reservas.py` has a profile in enforce and `cron` starts it, as root, with this command: `python3 /opt/teatro/reservas.py`. `aa-status` shows the profile loaded, in enforce. Someone finds out that the program read a file the profile does not name, and that there is no line in the log. They say: “AppArmor failed”. Before the check, write down what happened, what you would change and which two tests would show it.

## To take away

- The owner decides by account; the profile, by program. Both permissions are needed.
- What the profile does not name is denied, for root too.
- Complain shows what the program did. Deciding what it needs is your job.
- The profile applies through the path that is executed. Loaded does not mean applied: you test it.

> **Source:** that the profile applies at execution, that it does not reach what was already running and that it limits root, from [apparmor(7)](https://manpages.debian.org/trixie/apparmor/apparmor.7.en.html); a profile’s capabilities, from [apparmor.d(5)](https://manpages.debian.org/trixie/apparmor/apparmor.d.5.en.html) and [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html); `AppArmorProfile=`, from [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html). Only linked. What is checked first, from [`fs/namei.c`](https://github.com/torvalds/linux/blob/v6.12/fs/namei.c), in the Linux 6.12 code; also only linked. The rest comes from our own tests with the Debian 13 tools. The cases are our own.
