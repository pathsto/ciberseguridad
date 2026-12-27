---
original: 7b0f9ffbfa97
---
# Clean or reinstall? (8 min)

You found what was left behind. Do you remove it and carry on with the same machine, or install it again? Two questions decide it.

## 1. What could the intruder change?

Not what they changed: what they **could** change. It depends on the permissions they had.

- **With an ordinary account,** they can write in a few folders. All of them can be reviewed.
- **With `root` permissions,** the account that can do everything on a Linux machine, they could touch anything: the system programs, the logs and even the commands you are looking at it with.

The Debian handbook is clear: if administrative privileges were obtained, there is almost no other way than reinstalling to be sure that everything was removed. And as a general rule it recommends not bringing a compromised server back on line without reinstalling it.

## 2. What couldn't be reviewed?

Every comparison has an edge. A reference for `/etc` says nothing about `/usr/bin`. If you turned the machine off, what was in its memory is gone. You write that down, by name:

> `/etc` and `/home` were compared. The system programs and the boot files were not looked at.

“I found nothing else” and “there is nothing else” are different sentences. The second can't be said by someone who didn't look at everything.

## How they combine

| What permissions they had | What was left unreviewed | What is best |
| --- | --- | --- |
| `root`, or unknown | Almost always something | Reinstall |
| An ordinary account | Something where that account could write | Review it, or reinstall |
| An ordinary account | Nothing that account could write | Cleaning may be enough. Reinstalling is still the most cautious |

The third row is weaker than it looks: it assumes the intruder didn't get more permissions. Something has to support that, such as a log kept on another machine.

## Reinstalling isn't enough on its own either

**Fictional case.** At a rehearsal studio someone got into `consola` with an old key that opened `root`. Tamara installs Debian again and applies every update. Then Tamara copies over the configuration `consola` had, so as not to write it again.

In that configuration were the old key and a task nobody recognises. **The machine is new, and both ways in came back with the configuration.**

What goes on top of the new machine has to come from a known place:

1. The system and the programs, from the installation media, with the updates applied.
2. The configuration, from the reference, plus the changes the list of jobs explains.
3. Without the entry point: the old key doesn't go in.
4. The data, from a backup from before the damage. That is the next reading.

The handbook asks for the same in another way: ideally only data is restored, and never from a backup taken after the attack.

## To complete

**Fictional case.** Three machines at a neighbourhood centre. What is best for each one, and why?

| Machine | What permissions the intruder had | What was reviewed | What is best and why |
| --- | --- | --- | --- |
| `biblioteca` | `root`, half an hour | `/etc` and `/home`, against the reference | Reinstall: they could touch the programs, and nobody looked at them |
| `cocina` | The `turnos` account, which writes only in its folder. The logs, kept on another machine, show nothing else | That folder, all of it, against the reference | Cleaning may be enough: everything that account could change was looked at |
| `sonido` | The `sonido` account, which can use `sudo` for everything | Its folder, all of it, against the reference | … |

Complete the missing one on your sheet. The answer is at the end of the practice solution.

> **Source:** that with administrator permissions there is almost no other safe way than reinstalling, that the updates must be applied, and that it is best to restore only data and not from later backups, from §14.7.4 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.dealing-with-compromised-machine.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: paraphrase. The table, the case for cleaning and the examples are our own: the handbook always recommends reinstalling.
